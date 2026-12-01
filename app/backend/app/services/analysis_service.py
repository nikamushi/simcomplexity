from __future__ import annotations

import csv
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from sqlmodel import Session, select

from app.analysis.tfidf import GROUPS, analyze_group
from app.models.analysis import Analysis
from app.models.dataset import Dataset
from app.models.student import DatasetStudent


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class AnalysisNotFoundError(Exception):
    pass


class AnalysisService:
    def __init__(self, session: Session, storage_dir: Path) -> None:
        self.session = session
        self.storage_dir = storage_dir

    def create_pending(self, dataset: Dataset) -> Analysis:
        analysis = Analysis(
            dataset_id=dataset.id,
            dataset_name_snapshot=dataset.name,
            status="pending",
            progress=0,
            current_stage="Menunggu eksekusi",
            file_count_snapshot=dataset.file_count,
            student_count_snapshot=dataset.student_count,
            type_distribution_snapshot=json.dumps({"A1": 0, "A2": 0}),
            tfidf_config_snapshot=json.dumps(
                {
                    "tokenizer": "o\\s*\\([^)]*\\)|[a-z]+\\d*|\\d+",
                    "token_pattern": None,
                    "lowercase": False,
                    "ngram_range": [1, 2],
                    "use_idf": True,
                    "smooth_idf": True,
                    "sublinear_tf": False,
                    "norm": "l2",
                    "min_df": 1,
                }
            ),
        )
        self.session.add(analysis)
        self.session.commit()
        self.session.refresh(analysis)
        return analysis

    def run(self, analysis: Analysis) -> Analysis:
        dataset = self.session.get(Dataset, analysis.dataset_id) if analysis.dataset_id else None
        if dataset is None:
            raise AnalysisNotFoundError("Dataset sumber tidak lagi tersedia.")

        analysis.status = "processing"
        analysis.progress = 10
        analysis.current_stage = "Menyiapkan dokumen"
        analysis.started_at = utc_now()
        analysis.updated_at = utc_now()
        analysis.error_message = None
        self.session.add(analysis)
        self.session.commit()
        self.session.refresh(analysis)

        try:
            completed = self.create(dataset)
            completed_root = self.storage_dir / "analyses" / completed.id
            pending_root = self.storage_dir / "analyses" / analysis.id
            if pending_root.exists():
                shutil.rmtree(pending_root)
            shutil.copytree(completed_root, pending_root)

            metadata_path = pending_root / "metadata.json"
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            metadata["analysis_id"] = analysis.id
            metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

            analysis.status = completed.status
            analysis.progress = completed.progress
            analysis.current_stage = completed.current_stage
            analysis.completed_at = completed.completed_at
            analysis.result_path = f"analyses/{analysis.id}"
            analysis.type_distribution_snapshot = completed.type_distribution_snapshot
            analysis.updated_at = utc_now()
            self.session.delete(completed)
            self.session.add(analysis)
            self.session.commit()
            self.session.refresh(analysis)
            return analysis
        except Exception as error:
            analysis.status = "failed"
            analysis.progress = 0
            analysis.current_stage = "Gagal"
            analysis.error_message = str(error)
            analysis.updated_at = utc_now()
            self.session.add(analysis)
            self.session.commit()
            self.session.refresh(analysis)
            return analysis

    def create(self, dataset: Dataset) -> Analysis:
        analysis = Analysis(
            dataset_id=dataset.id,
            dataset_name_snapshot=dataset.name,
            status="processing",
            progress=10,
            current_stage="Menyiapkan dokumen",
            file_count_snapshot=dataset.file_count,
            student_count_snapshot=dataset.student_count,
            type_distribution_snapshot=json.dumps({"A1": 0, "A2": 0}),
            tfidf_config_snapshot=json.dumps(
                {
                    "tokenizer": "o\\s*\\([^)]*\\)|[a-z]+\\d*|\\d+",
                    "token_pattern": None,
                    "lowercase": False,
                    "ngram_range": [1, 2],
                    "use_idf": True,
                    "smooth_idf": True,
                    "sublinear_tf": False,
                    "norm": "l2",
                    "min_df": 1,
                }
            ),
        )
        self.session.add(analysis)
        self.session.commit()
        self.session.refresh(analysis)

        root = self.storage_dir / "analyses" / analysis.id
        root.mkdir(parents=True, exist_ok=True)
        (root / "pair_results").mkdir(parents=True, exist_ok=True)
        (root / "answers").mkdir(parents=True, exist_ok=True)

        memberships = list(
            self.session.exec(
                select(DatasetStudent).where(DatasetStudent.dataset_id == dataset.id)
            ).all()
        )

        distribution = {"A1": 0, "A2": 0}
        for membership in memberships:
            distribution[membership.tipe] += 1

        groups_output = {}
        answer_documents = {}
        total_pairs = 0

        for tipe, question in GROUPS:
            key = f"{tipe}_{question}"
            answer_field = f"q{question[-1]}_available"
            docs = [
                row for row in memberships
                if row.tipe == tipe and getattr(row, answer_field)
            ]
            nims = [row.nim for row in docs]
            documents = [self._answer(row, question) for row in docs]

            result = analyze_group(documents, nims)
            groups_output[key] = result
            total_pairs += len(result["pairs"])

            answer_rows = [
                {
                    "nim": row.nim,
                    "tipe": row.tipe,
                    "pertanyaan": question,
                    "jawaban_asli": self._answer(row, question),
                }
                for row in docs
            ]
            answer_documents[key] = answer_rows

            with (root / "pair_results" / f"{key}.csv").open(
                "w", newline="", encoding="utf-8"
            ) as handle:
                writer = csv.DictWriter(
                    handle,
                    fieldnames=["pair_id", "nim_left", "nim_right", "similarity", "rank"],
                )
                writer.writeheader()
                for rank, pair in enumerate(result["pairs"], start=1):
                    writer.writerow({**pair, "rank": rank})

            with (root / "answers" / f"{key}.json").open(
                "w", encoding="utf-8"
            ) as handle:
                json.dump(answer_rows, handle, ensure_ascii=False, indent=2)

        summary_rows = []
        for key, result in groups_output.items():
            summary_rows.append({"group": key, "documents": result["documents"], **result["statistics"]})

        with (root / "summary.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["group", "documents", "count", "minimum", "maximum", "average", "median", "standard_deviation"])
            writer.writeheader()
            writer.writerows(summary_rows)

        charts_dir = root / "charts"
        charts_dir.mkdir(parents=True, exist_ok=True)
        self._write_charts(root, charts_dir, groups_output)

        metadata = {
            "analysis_id": analysis.id,
            "dataset_id": dataset.id,
            "dataset_name_snapshot": dataset.name,
            "status": "completed",
            "documents": sum(item["documents"] for item in groups_output.values()),
            "pair_count": total_pairs,
            "groups": groups_output,
            "type_distribution_snapshot": distribution,
            "tfidf_config": json.loads(analysis.tfidf_config_snapshot),
        }
        (root / "metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        analysis.status = "completed"
        analysis.progress = 100
        analysis.current_stage = "Selesai"
        analysis.type_distribution_snapshot = json.dumps(distribution)
        analysis.result_path = f"analyses/{analysis.id}"
        analysis.completed_at = analysis.updated_at
        analysis.updated_at = analysis.updated_at
        self.session.add(analysis)
        self.session.commit()
        self.session.refresh(analysis)

        return analysis

    def get(self, analysis_id: str) -> Analysis:
        analysis = self.session.get(Analysis, analysis_id)
        if analysis is None:
            raise AnalysisNotFoundError("Analisis tidak ditemukan.")
        return analysis

    @staticmethod
    def _write_charts(root: Path, charts_dir: Path, groups: dict) -> None:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        all_scores = []
        averages = []
        labels = []
        for group, result in groups.items():
            scores = [pair["similarity"] for pair in result["pairs"]]
            all_scores.extend(scores)
            averages.append(result["statistics"]["average"] or 0.0)
            labels.append(group)

        def style_chart(ax) -> None:
            ax.figure.patch.set_facecolor("#ffffff")
            ax.set_facecolor("#ffffff")
            ax.grid(axis="y", color="#777777", alpha=0.3, linewidth=0.8)
            ax.set_axisbelow(True)
            ax.tick_params(colors="#111111")
            for spine in ax.spines.values():
                spine.set_color("#111111")
                spine.set_linewidth(1.5)
            ax.title.set_color("#111111")
            ax.xaxis.label.set_color("#111111")
            ax.yaxis.label.set_color("#111111")

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(all_scores, bins=20, color="#fe02fc", edgecolor="#111111")
        ax.set_title("Distribusi Cosine Similarity")
        ax.set_xlabel("Nilai similarity")
        ax.set_ylabel("Jumlah pasangan")
        style_chart(ax)
        fig.tight_layout()
        fig.savefig(charts_dir / "similarity_distribution.png", dpi=150)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(9, 5))
        ax.bar(labels, averages, color="#0001fb", edgecolor="#111111")
        ax.set_title("Rata-rata Similarity per Kelompok")
        ax.set_xlabel("Kelompok")
        ax.set_ylabel("Rata-rata")
        ax.tick_params(axis="x", rotation=45)
        style_chart(ax)
        fig.tight_layout()
        fig.savefig(charts_dir / "average_similarity.png", dpi=150)
        plt.close(fig)

    @staticmethod
    def _answer(row: DatasetStudent, question: str) -> str:
        answers = json.loads(row.answers_json or "{}")
        return answers.get(question, "")
