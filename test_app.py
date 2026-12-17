import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_list_services(client):
    res = client.get("/services")
    assert res.status_code == 200
    body = res.get_json()
    assert "services" in body
    assert body["count"] >= 1


def test_add_service_valid(client):
    res = client.post("/services", json={"name": "auth-service", "status": "degraded"})
    assert res.status_code == 201
    assert res.get_json()["name"] == "auth-service"


def test_add_service_missing_name(client):
    res = client.post("/services", json={})
    assert res.status_code == 400
