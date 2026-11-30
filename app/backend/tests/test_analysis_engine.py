import json

from sqlmodel import Session

from app.core.config import settings
from app.core.database import engine
from app.models.dataset import Dataset
from app.models.student import DatasetStudent, Student


def fixture_189(client):
    with Session(engine) as session:
        dataset = Dataset(name="Baseline 189", file_count=63, student_count=63)
        session.add(dataset)
        session.flush()

        for tipe, count in (("A1", 29), ("A2", 34)):
            for index in range(count):
                nim = f"{tipe}-{index + 1:03d}"
                student = Student(nim=nim)
                session.add(student)
                session.flush()
                membership = DatasetStudent(
                    dataset_id=dataset.id,
                    student_id=student.id,
                    nim=nim,
                    tipe=tipe,
                    q1_available=True,
                    q2_available=True,
                    q3_available=True,
                    source_filename=f"{tipe}_{nim}.ipynb",
                    answers_json=json.dumps(
                        {
                            "Q1": f"jawaban q1 brute force db1 db2 untuk {nim}",
                            "Q2": f"jawaban q2 o(n) greedy route db3 untuk {nim}",
                            "Q3": f"jawaban q3 dynamic programming 24 untuk {nim}",
                        }
                    ),
                )
                session.add(membership)
        session.commit()
        dataset_id = dataset.id

    return dataset_id


def run_analysis(client, dataset_id):
    pending = client.post("/api/analyses", params={"dataset_id": dataset_id}).json()

    from sqlmodel import Session
    from app.core.database import engine
    from app.services.analysis_service import AnalysisService

    with Session(engine) as session:
        service = AnalysisService(session, settings.storage_dir)
        stored = service.get(pending["id"])
        service.run(stored)

    return pending["id"]


def test_baseline_189_groups_have_2901_unique_pairs(client):
    dataset_id = fixture_189(client)

    response = client.post("/api/analyses", params={"dataset_id": dataset_id})

    assert response.status_code == 201
    analysis_id = run_analysis(client, dataset_id)

    summary = client.get(f"/api/analyses/{analysis_id}/summary")
    assert summary.status_code == 200
    body = summary.json()

    assert body["metadata"]["documents"] == 189
    assert body["metadata"]["pair_count"] == 2901
    assert set(body["metadata"]["groups"]) == {
        "A1_Q1", "A1_Q2", "A1_Q3", "A2_Q1", "A2_Q2", "A2_Q3"
    }

    assert len(client.get(f"/api/analyses/{analysis_id}/groups/A1_Q1/pairs").json()) == 406
    assert len(client.get(f"/api/analyses/{analysis_id}/groups/A2_Q1/pairs").json()) == 561


def test_result_artifacts_are_written_below_storage(client):
    dataset_id = fixture_189(client)
    analysis_id = run_analysis(client, dataset_id)

    root = settings.storage_dir / "analyses" / analysis_id
    assert (root / "metadata.json").exists()
    assert (root / "summary.csv").exists()
    assert (root / "pair_results" / "A1_Q1.csv").exists()
    assert (root / "answers" / "A1_Q1.json").exists()


def test_answers_and_pair_detail_endpoints(client):
    dataset_id = fixture_189(client)
    analysis_id = run_analysis(client, dataset_id)

    answers = client.get(f"/api/analyses/{analysis_id}/groups/A1_Q1/answers")
    assert answers.status_code == 200
    assert len(answers.json()) == 29

    pairs = client.get(f"/api/analyses/{analysis_id}/groups/A1_Q1/pairs").json()
    detail = client.get(
        f"/api/analyses/{analysis_id}/groups/A1_Q1/pairs/{pairs[0]['pair_id']}"
    )
    assert detail.status_code == 200
    assert detail.json()["pair_id"] == pairs[0]["pair_id"]
    assert detail.json()["group_id"] == "A1_Q1"
    assert detail.json()["tipe"] == "A1"
    assert detail.json()["question"] == "Q1"
    assert "answer_left" in detail.json()
    assert "answer_right" in detail.json()


def test_unknown_analysis_and_group(client):
    assert client.get("/api/analyses/missing").status_code == 404

    dataset_id = fixture_189(client)
    analysis_id = run_analysis(client, dataset_id)

    assert client.get(f"/api/analyses/{analysis_id}/groups/A1_Q4/pairs").status_code == 404
