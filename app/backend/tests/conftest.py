import os
import sys
import tempfile
from pathlib import Path

import pytest

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# Must happen before app.core.config is imported by any test module.
_TEST_DATABASE_DIR = Path(tempfile.mkdtemp(prefix="simcomplexity-tests-"))
os.environ["SIMCOMPLEXITY_DATABASE_URL"] = (
    f"sqlite:///{_TEST_DATABASE_DIR / 'simcomplexity-test.db'}"
)


@pytest.fixture()
def client():
    from fastapi.testclient import TestClient

    from app.main import app

    with TestClient(app) as test_client:
        yield test_client
