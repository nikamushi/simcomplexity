import json

from sqlmodel import Session, select

from app.core.database import engine
from app.models.dataset import Dataset
from app.models.student import DatasetStudent, Student


def notebook(nim: str, tipe: str, *, q2: str = "Jawaban dua") -> bytes:
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": (
                f"Nama: Mahasiswa {nim}\nNIM: {nim}\nKelas: {tipe}\n\n"
                f"TIPE SOAL: {tipe}\n\n"
                "(1A) Jawaban: Jawaban satu\n\n"
                f"(2A) Jawaban: {q2}\n\n"
                "(3A) Jawaban: Jawaban tiga"
            ),
        }
    ]
    return json.dumps(
        {"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}
    ).encode("utf-8")


def create_dataset(client, name="UTS A1"):
    return client.post("/api/datasets", json={"name": name}).json()


def upload(client, dataset_id, files):
    return client.post(
        f"/api/datasets/{dataset_id}/upload",
        files=[("files", (name, data, "application/x-ipynb+json")) for name, data in files],
    )


def test_upload_extracts_students_and_summary(client):
    dataset = create_dataset(client)

    response = upload(
        client,
        dataset["id"],
        [
            ("A1_2511102441008_Ani.IPYNB", notebook("2511102441008", "A1")),
            ("A2_2511102441176_Budi.ipynb", notebook("2511102441176", "A2")),
        ],
    )

    assert response.status_code == 200
    summary = response.json()
    assert summary["files_received"] == 2
    assert summary["files_accepted"] == 2
    assert summary["students_created"] == 2
    assert summary["type_distribution"] == {"A1": 1, "A2": 1}
    assert summary["completeness"] == {"Q1": 2, "Q2": 2, "Q3": 2}
    assert summary["issues"] == []
    assert summary["dataset"]["file_count"] == 2
    assert summary["dataset"]["student_count"] == 2

    with Session(engine) as session:
        memberships = session.exec(select(DatasetStudent)).all()
        assert {(row.nim, row.tipe) for row in memberships} == {
            ("2511102441008", "A1"),
            ("2511102441176", "A2"),
        }
        answers = json.loads(memberships[0].answers_json)
        assert answers["Q1"] == "Jawaban satu"
        assert session.exec(select(Student)).all()


def test_upload_keeps_first_valid_duplicate(client):
    dataset = create_dataset(client)

    response = upload(
        client,
        dataset["id"],
        [
            ("pertama.ipynb", notebook("2511102441008", "A1", q2="Jawaban asli")),
            ("kedua.ipynb", notebook("2511102441008", "A1", q2="Jawaban timpa")),
        ],
    )

    summary = response.json()
    assert summary["files_accepted"] == 1
    assert summary["duplicates"] == 1
    assert any("Duplikat" in issue["message"] for issue in summary["issues"])

    with Session(engine) as session:
        stored = session.exec(select(DatasetStudent)).one()
        assert json.loads(stored.answers_json)["Q2"] == "Jawaban asli"


def test_upload_skips_invalid_files_without_stopping_batch(client):
    dataset = create_dataset(client)

    response = upload(
        client,
        dataset["id"],
        [
            ("rusak.ipynb", b"bukan notebook"),
            ("catatan.txt", b"teks biasa"),
            ("A1_2511102441008_Ani.ipynb", notebook("2511102441008", "A1")),
        ],
    )

    summary = response.json()
    assert summary["files_received"] == 3
    assert summary["files_accepted"] == 1
    assert summary["invalid_files"] == 2
    assert len(summary["issues"]) >= 2


def test_upload_reports_empty_answers(client):
    dataset = create_dataset(client)

    response = upload(
        client,
        dataset["id"],
        [("A1_2511102441008_Ani.ipynb", notebook("2511102441008", "A1", q2=""))],
    )

    summary = response.json()
    assert summary["completeness"]["Q2"] == 0
    assert any("Jawaban Q2 kosong" in issue["message"] for issue in summary["issues"])

    with Session(engine) as session:
        stored = session.exec(select(DatasetStudent)).one()
        assert stored.q2_available is False


def test_upload_cleans_temporary_directory(client):
    from app.core.config import settings

    dataset = create_dataset(client)
    upload(
        client,
        dataset["id"],
        [("A1_2511102441008_Ani.ipynb", notebook("2511102441008", "A1"))],
    )

    leftovers = list((settings.storage_dir / "temp").glob("upload-*"))
    assert leftovers == []


def test_upload_unknown_dataset_returns_404(client):
    response = upload(
        client,
        "missing",
        [("A1_2511102441008_Ani.ipynb", notebook("2511102441008", "A1"))],
    )

    assert response.status_code == 404


def test_deleting_dataset_removes_memberships_but_keeps_students(client):
    dataset = create_dataset(client)
    upload(
        client,
        dataset["id"],
        [("A1_2511102441008_Ani.ipynb", notebook("2511102441008", "A1"))],
    )

    assert client.delete(f"/api/datasets/{dataset['id']}").status_code == 204

    with Session(engine) as session:
        assert session.exec(select(DatasetStudent)).all() == []
        assert len(session.exec(select(Student)).all()) == 1
        assert session.get(Dataset, dataset["id"]) is None
