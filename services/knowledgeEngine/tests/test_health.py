from fastapi.testclient import TestClient

from knowledge_engine.main import app


def test_health_endpoints() -> None:
    client = TestClient(app)
    assert client.get("/health/live").status_code == 200
    assert client.get("/health/ready").status_code == 200
