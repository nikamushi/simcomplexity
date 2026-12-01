from datetime import datetime

from sqlmodel import Session, select

from app.core.database import engine
from app.models.analysis import Analysis


def create_dataset(client, name="Dataset A1", description=None):
    return client.post(
        "/api/datasets",
        json={"name": name, "description": description},
    )


def test_create_dataset_returns_metadata(client):
    response = create_dataset(client, name="UTS A1", description="Kelas A1")

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "UTS A1"
    assert body["description"] == "Kelas A1"
    assert body["file_count"] == 0
    assert body["student_count"] == 0
    assert len(body["id"]) == 36
    assert datetime.fromisoformat(body["created_at"].replace("Z", "+00:00")) is not None


def test_list_datasets_returns_newest_first(client):
    create_dataset(client, name="Pertama")
    create_dataset(client, name="Kedua")

    response = client.get("/api/datasets")

    assert response.status_code == 200
    names = [dataset["name"] for dataset in response.json()]
    assert names == ["Kedua", "Pertama"]


def test_get_dataset_detail(client):
    dataset_id = create_dataset(client, name="Detail").json()["id"]

    response = client.get(f"/api/datasets/{dataset_id}")

    assert response.status_code == 200
    assert response.json()["id"] == dataset_id


def test_unknown_dataset_returns_404(client):
    assert client.get("/api/datasets/missing").status_code == 404
    assert client.delete("/api/datasets/missing").status_code == 404


def test_dataset_name_is_required(client):
    response = client.post("/api/datasets", json={"name": "   "})

    assert response.status_code == 422


def test_delete_dataset_keeps_analysis_history(client):
    dataset_id = create_dataset(client, name="Akan dihapus").json()["id"]

    with Session(engine) as session:
        analysis = Analysis(
            dataset_id=dataset_id,
            dataset_name_snapshot="Akan dihapus",
            status="completed",
            progress=100,
            file_count_snapshot=0,
            student_count_snapshot=0,
            type_distribution_snapshot='{"A1": 0, "A2": 0}',
            tfidf_config_snapshot="{}",
        )
        session.add(analysis)
        session.commit()
        analysis_id = analysis.id

    response = client.delete(f"/api/datasets/{dataset_id}")

    assert response.status_code == 204
    assert client.get(f"/api/datasets/{dataset_id}").status_code == 404

    with Session(engine) as session:
        stored = session.exec(select(Analysis).where(Analysis.id == analysis_id)).one()
        assert stored.dataset_id is None
        assert stored.dataset_name_snapshot == "Akan dihapus"
