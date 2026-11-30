import json

from sqlmodel import Session

from app.core.database import engine
from app.models.dataset import Dataset
from app.models.student import DatasetStudent, Student


def seed_students():
    with Session(engine) as session:
        dataset = Dataset(name="UTS", description="Kelas A")
        session.add(dataset)
        session.flush()

        first = Student(nim="2511102441008")
        second = Student(nim="2511102441176")
        session.add(first)
        session.add(second)
        session.flush()

        one = DatasetStudent(
            dataset_id=dataset.id,
            student_id=first.id,
            nim="2511102441008",
            tipe="A1",
            q1_available=True,
            q2_available=False,
            q3_available=True,
            source_filename="A1_2511102441008.ipynb",
            answers_json=json.dumps({"Q1": "Jawaban satu", "Q2": "", "Q3": "Jawaban tiga"}),
        )
        two = DatasetStudent(
            dataset_id=dataset.id,
            student_id=second.id,
            nim="2511102441176",
            tipe="A2",
            q1_available=True,
            q2_available=True,
            q3_available=True,
            source_filename="A2_2511102441176.ipynb",
            answers_json=json.dumps({"Q1": "A", "Q2": "B", "Q3": "C"}),
        )
        session.add(one)
        session.add(two)
        session.commit()
        dataset_id = dataset.id
        one_id = one.id

    return dataset_id, one_id


def test_student_list_supports_search_filter_sort_and_pagination(client):
    dataset_id, _ = seed_students()

    response = client.get(
        f"/api/datasets/{dataset_id}/students",
        params={"search": "1008", "tipe": "A1", "completeness": "incomplete", "sort": "nim", "page": 1, "page_size": 10},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["nim"] == "2511102441008"
    assert body["items"][0]["source_filename"] == "A1_2511102441008.ipynb"


def test_student_complete_filter(client):
    dataset_id, _ = seed_students()

    response = client.get(
        f"/api/datasets/{dataset_id}/students",
        params={"completeness": "complete"},
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["items"][0]["nim"] == "2511102441176"


def test_student_detail_returns_original_answers(client):
    dataset_id, student_id = seed_students()

    response = client.get(f"/api/datasets/{dataset_id}/students/{student_id}")

    assert response.status_code == 200
    body = response.json()
    assert body["nim"] == "2511102441008"
    assert body["q1_answer"] == "Jawaban satu"
    assert body["q2_answer"] == ""
    assert body["q3_answer"] == "Jawaban tiga"


def test_student_detail_unknown_returns_404(client):
    dataset_id, _ = seed_students()

    assert client.get(f"/api/datasets/{dataset_id}/students/missing").status_code == 404


def test_student_pagination_is_validated(client):
    dataset_id, _ = seed_students()

    assert client.get(f"/api/datasets/{dataset_id}/students?page=0").status_code == 422
    assert client.get(f"/api/datasets/{dataset_id}/students?page_size=101").status_code == 422
