from sqlmodel import Session, select

from app.core.database import engine
from app.main import lifespan
from app.models.analysis import Analysis
from app.models.dataset import Dataset


def seed_dataset_with_student(client):
    response = client.post("/api/datasets", json={"name": "Lifecycle"})
    dataset_id = response.json()["id"]

    from app.models.student import DatasetStudent, Student

    with Session(engine) as session:
        student = Student(nim="2511102441008")
        session.add(student)
        session.flush()
        dataset = session.get(Dataset, dataset_id)
        dataset.file_count = 1
        dataset.student_count = 1
        session.add(DatasetStudent(
            dataset_id=dataset_id,
            student_id=student.id,
            nim="2511102441008",
            tipe="A1",
            q1_available=True,
            q2_available=True,
            q3_available=True,
            source_filename="A1_2511102441008.ipynb",
            answers_json='{"Q1":"o(n)","Q2":"db1 db2","Q3":"dynamic programming"}',
        ))
        session.add(dataset)
        session.commit()

    return dataset_id


def test_validate_separates_validation_from_execution(client):
    dataset_id = seed_dataset_with_student(client)

    response = client.post("/api/analyses/validate", params={"dataset_id": dataset_id})

    assert response.status_code == 200
    assert response.json()["ready"] is True
    assert response.json()["student_count"] == 1


def test_create_returns_pending_and_status_endpoint_tracks_lifecycle(client):
    dataset_id = seed_dataset_with_student(client)

    response = client.post("/api/analyses", params={"dataset_id": dataset_id})

    assert response.status_code == 201
    body = response.json()
    assert body["status"] in {"pending", "processing", "completed"}
    assert 0 <= body["progress"] <= 100

    status_response = client.get(f"/api/analyses/{body['id']}/status")
    assert status_response.status_code == 200
    assert status_response.json()["status"] in {"pending", "processing", "completed", "failed"}


def test_pending_and_processing_are_failed_on_startup(client):
    pending = Analysis(
        dataset_name_snapshot="Pending",
        status="pending",
        progress=0,
    )
    processing = Analysis(
        dataset_name_snapshot="Processing",
        status="processing",
        progress=45,
    )
    completed = Analysis(
        dataset_name_snapshot="Completed",
        status="completed",
        progress=100,
    )

    with Session(engine) as session:
        session.add(pending)
        session.add(processing)
        session.add(completed)
        session.commit()

        pending_id = pending.id
        processing_id = processing.id
        completed_id = completed.id

    from app.main import app

    import asyncio

    async def run_lifespan():
        async with lifespan(app):
            pass

    asyncio.run(run_lifespan())

    with Session(engine) as session:
        pending_stored = session.get(Analysis, pending_id)
        processing_stored = session.get(Analysis, processing_id)
        completed_stored = session.get(Analysis, completed_id)

        assert pending_stored.status == "failed"
        assert pending_stored.error_message
        assert processing_stored.status == "failed"
        assert processing_stored.current_stage == "Terputus saat restart"
        assert completed_stored.status == "completed"


def test_failed_analysis_can_be_seen_and_recreated(client):
    dataset_id = seed_dataset_with_student(client)

    first = client.post("/api/analyses", params={"dataset_id": dataset_id})
    second = client.post("/api/analyses", params={"dataset_id": dataset_id})

    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json()["id"] != second.json()["id"]
