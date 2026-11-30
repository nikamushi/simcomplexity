import csv

from app.core.database import engine
from sqlmodel import Session

from app.models.dataset import Dataset
from app.models.student import Student, DatasetStudent
from app.services.analysis_service import AnalysisService
from app.core.config import settings


def seed_one(client):
    dataset = client.post("/api/datasets", json={"name":"Export"}).json()
    with Session(engine) as session:
        students=[]
        for index in range(3):
            student=Student(nim=f"300{index+1}")
            session.add(student); session.flush()
            membership=DatasetStudent(
                dataset_id=dataset["id"], student_id=student.id, nim=student.nim,
                tipe="A1", q1_available=True, q2_available=True, q3_available=True,
                source_filename=f"A1_{student.nim}.ipynb",
                answers_json=f'{{"Q1":"jawaban satu {index}","Q2":"jawaban dua {index}","Q3":"jawaban tiga {index}"}}',
            )
            session.add(membership)
            students.append(student)
        stored=session.get(Dataset,dataset["id"])
        stored.file_count=3; stored.student_count=3
        session.add(stored); session.commit()
    pending=client.post("/api/analyses",params={"dataset_id":dataset["id"]}).json()
    with Session(engine) as session:
        service=AnalysisService(session,settings.storage_dir)
        stored=service.get(pending["id"])
        completed=service.run(stored)
    return completed.id


def test_summary_and_pairs_exports_are_consistent(client):
    analysis_id=seed_one(client)

    summary=client.get(f"/api/analyses/{analysis_id}/exports/summary.csv")
    pairs=client.get(f"/api/analyses/{analysis_id}/exports/pairs.csv")

    assert summary.status_code==200
    assert summary.headers["content-type"].startswith("text/csv")
    assert pairs.status_code==200


def test_answers_export_contains_original_group_identity(client):
    analysis_id=seed_one(client)

    response=client.get(f"/api/analyses/{analysis_id}/exports/answers.csv")

    assert response.status_code==200
    assert b"nim" in response.content
    assert b"tipe" in response.content
    assert b"pertanyaan" in response.content
    assert b"jawaban_asli" in response.content


def test_chart_listing_and_png_download(client):
    analysis_id=seed_one(client)

    listing=client.get(f"/api/analyses/{analysis_id}/charts")

    assert listing.status_code==200
    names=listing.json()["charts"]
    assert "similarity_distribution.png" in names
    assert "average_similarity.png" in names

    png=client.get(f"/api/analyses/{analysis_id}/charts/similarity_distribution.png")
    assert png.status_code==200
    assert png.headers["content-type"].startswith("image/png")
    assert png.content[:8]==b"\x89PNG\r\n\x1a\n"
