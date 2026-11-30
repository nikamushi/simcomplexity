from sqlmodel import Session

from app.core.database import engine
from app.core.config import settings
from app.models.analysis import Analysis


def test_delete_analysis_record_and_result_folder(client):
    with Session(engine) as session:
        analysis = Analysis(
            dataset_name_snapshot="UTS",
            status="completed",
            progress=100,
            result_path="analyses/test-delete",
        )
        session.add(analysis)
        session.commit()
        analysis_id = analysis.id

    root = settings.storage_dir / "analyses" / "test-delete"
    root.mkdir(parents=True, exist_ok=True)
    (root / "metadata.json").write_text("{}", encoding="utf-8")

    response = client.delete(f"/api/analyses/{analysis_id}")

    assert response.status_code == 204
    assert not root.exists()
    assert client.get(f"/api/analyses/{analysis_id}").status_code == 404


def test_delete_unknown_analysis_returns_404(client):
    assert client.delete("/api/analyses/missing").status_code == 404


def test_delete_rejects_traversal_result_path(client):
    with Session(engine) as session:
        analysis = Analysis(
            dataset_name_snapshot="Unsafe",
            status="completed",
            progress=100,
            result_path="../outside",
        )
        session.add(analysis)
        session.commit()
        analysis_id = analysis.id

    response = client.delete(f"/api/analyses/{analysis_id}")

    assert response.status_code == 400
    assert client.get(f"/api/analyses/{analysis_id}").status_code == 200


def test_history_keeps_snapshot_after_dataset_is_deleted(client):
    dataset = client.post("/api/datasets", json={"name":"Snapshot Dataset"}).json()
    analysis = client.post("/api/analyses", params={"dataset_id":dataset["id"]})

    # The no-student case rejects run creation; seed snapshot directly for delete-rule coverage.
    with Session(engine) as session:
        history = Analysis(
            dataset_id=dataset["id"],
            dataset_name_snapshot="Snapshot Dataset",
            status="completed",
            progress=100,
            student_count_snapshot=29,
        )
        session.add(history)
        session.commit()
        history_id = history.id

    assert client.delete(f"/api/datasets/{dataset['id']}").status_code == 204

    history_response = client.get(f"/api/analyses/{history_id}")
    assert history_response.status_code == 200
    assert history_response.json()["dataset_id"] is None
    assert history_response.json()["dataset_name_snapshot"] == "Snapshot Dataset"
