
import pytest

from fastapi.testclient import TestClient

from app.main import app
from app.db.dependencies import get_db


class FakeDatabaseSession:
    """Lightweight database session for endpoint testing."""

    def execute(self, query):
        return None

    def close(self):
        pass


def override_get_db():
    db = FakeDatabaseSession()

    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
