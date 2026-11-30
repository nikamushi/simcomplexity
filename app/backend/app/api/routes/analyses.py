from __future__ import annotations

import csv
import json
from pathlib import Path

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlmodel import Session

from app.core.config import settings
from app.core.database import get_session
from app.core.exceptions import DatasetNotFoundError
from app.models.analysis import Analysis
from app.schemas.analysis import AnalysisRead, GroupSummary, PairRead
from app.services.analysis_service import AnalysisNotFoundError, AnalysisService
from app.services.dataset_service import DatasetService

router = APIRouter(prefix="/analyses", tags=["analyses"])


def get_service(session: Session = Depends(get_session)) -> AnalysisService:
    return AnalysisService(session, settings.storage_dir)


@router.post("/validate")
def validate_analysis(dataset_id: str, session: Session = Depends(get_session)) -> dict:
    try:
        dataset = DatasetService(session).get(dataset_id)
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return {
        "dataset_id": dataset.id,
        "dataset_name": dataset.name,
        "student_count": dataset.student_count,
        "file_count": dataset.file_count,
        "ready": dataset.student_count > 0,
    }


@router.post("", response_model=AnalysisRead, status_code=status.HTTP_201_CREATED)
def create_analysis(
    dataset_id: str,
    background_tasks: BackgroundTasks,
    session: Session = Depends(get_session),
) -> AnalysisRead:
    try:
        dataset = DatasetService(session).get(dataset_id)
        if dataset.student_count == 0:
            raise HTTPException(status_code=409, detail="Dataset belum memiliki mahasiswa untuk dianalisis.")
        service = AnalysisService(session, settings.storage_dir)
        pending = service.create_pending(dataset)
        background_tasks.add_task(service.run, pending)
        return pending
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.delete("/{analysis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_analysis(
    analysis_id: str,
    session: Session = Depends(get_session),
) -> None:
    service = AnalysisService(session, settings.storage_dir)
    try:
        analysis = service.get(analysis_id)
    except AnalysisNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error

    if analysis.result_path:
        import shutil
        from pathlib import Path

        root = settings.storage_dir.resolve()
        target = (root / analysis.result_path).resolve()
        if not target.is_relative_to(root) or root == target:
            raise HTTPException(status_code=400, detail="Path hasil analisis tidak valid.")

    session.delete(analysis)
    session.commit()

    if analysis.result_path:
        if target.exists():
            try:
                shutil.rmtree(target)
            except OSError as error:
                raise HTTPException(
                    status_code=500,
                    detail=f"Record dihapus, tetapi folder hasil gagal dihapus: {error}",
                ) from error


@router.get("/{analysis_id}/status", response_model=AnalysisRead)
def get_status(analysis_id: str, service: AnalysisService = Depends(get_service)) -> AnalysisRead:
    try:
        return service.get(analysis_id)
    except AnalysisNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.get("", response_model=list[AnalysisRead])
def list_analyses(session: Session = Depends(get_session)) -> list[AnalysisRead]:
    from sqlmodel import select
    analyses = list(session.exec(select(Analysis).order_by(Analysis.created_at.desc())).all())
    return [
        AnalysisRead(
            id=item.id,
            dataset_id=item.dataset_id,
            dataset_name_snapshot=item.dataset_name_snapshot,
            status=item.status,
            progress=item.progress,
            current_stage=item.current_stage,
            file_count_snapshot=item.file_count_snapshot,
            student_count_snapshot=item.student_count_snapshot,
            result_path=item.result_path,
            created_at=item.created_at,
            started_at=item.started_at,
            completed_at=item.completed_at,
        )
        for item in analyses
    ]


@router.get("/{analysis_id}", response_model=AnalysisRead)
def get_analysis(analysis_id: str, service: AnalysisService = Depends(get_service)) -> AnalysisRead:
    try:
        return service.get(analysis_id)
    except AnalysisNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.get("/{analysis_id}/charts")
def list_charts(analysis_id: str, service: AnalysisService = Depends(get_service)) -> dict:
    analysis = _get_or_404(service, analysis_id)
    root = _result_root(service, analysis)
    charts = sorted(path.name for path in (root / "charts").glob("*.png"))
    return {"charts": charts}


@router.get("/{analysis_id}/charts/{chart_name}")
def get_chart(
    analysis_id: str,
    chart_name: str,
    service: AnalysisService = Depends(get_service),
) -> FileResponse:
    if chart_name not in {"similarity_distribution.png", "average_similarity.png"}:
        raise HTTPException(status_code=404, detail="Grafik tidak ditemukan.")
    analysis = _get_or_404(service, analysis_id)
    root = _result_root(service, analysis)
    path = root / "charts" / chart_name
    if not path.exists():
        raise HTTPException(status_code=404, detail="Grafik belum tersedia.")
    return FileResponse(path, media_type="image/png", filename=chart_name)


@router.get("/{analysis_id}/exports/{export_name}")
def export_result(
    analysis_id: str,
    export_name: str,
    service: AnalysisService = Depends(get_service),
):
    analysis = _get_or_404(service, analysis_id)
    root = _result_root(service, analysis)

    if export_name == "summary.csv":
        path = root / "summary.csv"
    elif export_name == "pairs.csv":
        path = root / "all_pairs.csv"
        if not path.exists():
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=["group", "pair_id", "nim_left", "nim_right", "similarity", "rank"])
                writer.writeheader()
                for group_dir in (root / "pair_results").glob("*.csv"):
                    group = group_dir.stem
                    with group_dir.open("r", newline="", encoding="utf-8") as source:
                        for row in csv.DictReader(source):
                            writer.writerow({"group": group, **row})
    elif export_name == "answers.csv":
        path = root / "all_answers.csv"
        if not path.exists():
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=["group", "nim", "tipe", "pertanyaan", "jawaban_asli"])
                writer.writeheader()
                for answer_dir in (root / "answers").glob("*.json"):
                    group = answer_dir.stem
                    for row in json.loads(answer_dir.read_text(encoding="utf-8")):
                        writer.writerow({"group": group, **row})
    else:
        raise HTTPException(status_code=404, detail="Ekspor tidak ditemukan.")

    if not path.exists():
        raise HTTPException(status_code=404, detail="Artefak ekspor tidak ditemukan.")
    return FileResponse(path, media_type="text/csv", filename=export_name)


@router.get("/{analysis_id}/summary")
def get_summary(analysis_id: str, service: AnalysisService = Depends(get_service)) -> dict:
    analysis = _get_or_404(service, analysis_id)
    root = _result_root(service, analysis)
    metadata = json.loads((root / "metadata.json").read_text(encoding="utf-8"))
    rows = []
    with (root / "summary.csv").open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    analysis_read = AnalysisRead(
        id=analysis.id,
        dataset_id=analysis.dataset_id,
        dataset_name_snapshot=analysis.dataset_name_snapshot,
        status=analysis.status,
        progress=analysis.progress,
        current_stage=analysis.current_stage,
        file_count_snapshot=analysis.file_count_snapshot,
        student_count_snapshot=analysis.student_count_snapshot,
        result_path=analysis.result_path,
        created_at=analysis.created_at,
        started_at=analysis.started_at,
        completed_at=analysis.completed_at,
    )
    return {"analysis": analysis_read.model_dump(), "metadata": metadata, "summary": rows}


@router.get("/{analysis_id}/groups/{group_id}/pairs", response_model=list[PairRead])
def get_pairs(
    analysis_id: str,
    group_id: str,
    service: AnalysisService = Depends(get_service),
) -> list[PairRead]:
    if group_id not in {
        "A1_Q1", "A1_Q2", "A1_Q3", "A2_Q1", "A2_Q2", "A2_Q3"
    }:
        raise HTTPException(status_code=404, detail="Kelompok tidak valid.")
    analysis = _get_or_404(service, analysis_id)
    path = _result_root(service, analysis) / "pair_results" / f"{group_id}.csv"
    with path.open("r", newline="", encoding="utf-8") as handle:
        return [
            PairRead(
                pair_id=row["pair_id"],
                nim_left=row["nim_left"],
                nim_right=row["nim_right"],
                similarity=float(row["similarity"]),
                rank=int(row["rank"]),
            )
            for row in csv.DictReader(handle)
        ]


@router.get("/{analysis_id}/groups/{group_id}/pairs/{pair_id}")
def get_pair_detail(
    analysis_id: str,
    group_id: str,
    pair_id: str,
    service: AnalysisService = Depends(get_service),
) -> dict:
    pairs = get_pairs(analysis_id, group_id, service)
    for pair in pairs:
        if pair.pair_id == pair_id:
            analysis = _get_or_404(service, analysis_id)
            root = _result_root(service, analysis)
            answer_path = root / "answers" / f"{group_id}.json"
            answers = json.loads(answer_path.read_text(encoding="utf-8"))
            answer_by_nim = {row["nim"]: row["jawaban_asli"] for row in answers}
            return {
                **pair.model_dump(),
                "group_id": group_id,
                "tipe": group_id[:2],
                "question": group_id[-2:],
                "answer_left": answer_by_nim.get(pair.nim_left, ""),
                "answer_right": answer_by_nim.get(pair.nim_right, ""),
            }
    raise HTTPException(status_code=404, detail="Pasangan tidak ditemukan.")


@router.get("/{analysis_id}/groups/{group_id}/answers")
def get_answers(
    analysis_id: str,
    group_id: str,
    service: AnalysisService = Depends(get_service),
) -> list[dict]:
    if group_id not in {"A1_Q1", "A1_Q2", "A1_Q3", "A2_Q1", "A2_Q2", "A2_Q3"}:
        raise HTTPException(status_code=404, detail="Kelompok tidak valid.")
    analysis = _get_or_404(service, analysis_id)
    path = _result_root(service, analysis) / "answers" / f"{group_id}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _get_or_404(service: AnalysisService, analysis_id: str):
    try:
        return service.get(analysis_id)
    except AnalysisNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


def _result_root(service: AnalysisService, analysis) -> Path:
    if not analysis.result_path:
        raise HTTPException(status_code=409, detail="Artefak analisis belum tersedia.")
    root = service.storage_dir / analysis.result_path
    if not root.exists():
        raise HTTPException(status_code=404, detail="Artefak analisis tidak ditemukan.")
    return root
