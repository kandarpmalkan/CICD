
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "My CI/CD Application"
    }


def test_health():

    response = client.get("/Health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_addition():

    response = client.get("/add/10/20")

    assert response.status_code == 200

    assert response.json() == {
        "result": 30
    }
