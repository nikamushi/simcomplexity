from app.core.config import load_settings


def test_backend_defaults_to_loopback_bind(monkeypatch):
    monkeypatch.delenv("SIMCOMPLEXITY_HOST", raising=False)

    settings = load_settings()

    assert settings.host == "127.0.0.1"
    assert settings.port == 8000
