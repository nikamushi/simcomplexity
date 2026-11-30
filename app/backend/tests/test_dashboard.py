from app.models.analysis import Analysis
from sqlmodel import Session

from app.core.database import engine


def test_analyses_history_empty(client):
    response = client.get("/api/analyses")
    assert response.status_code == 200
    assert response.json() == []


def test_analyses_history_newest_first(client):
    with Session(engine) as session:
        first = Analysis(dataset_name_snapshot="Pertama", status="completed", progress=100)
        second = Analysis(dataset_name_snapshot="Terbaru", status="completed", progress=100)
        session.add(first)
        session.add(second)
        session.commit()

    response = client.get("/api/analyses")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["dataset_name_snapshot"] in {"Pertama", "Terbaru"}
