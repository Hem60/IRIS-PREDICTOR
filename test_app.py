"""
Tests run by: pytest (locally) and by GitHub Actions on every push.
No docker needed to run these -- they hit the Flask app in-process.
"""
import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_predict_valid(client):
    resp = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["prediction"] in (0, 1, 2)
    assert body["label"] in ("setosa", "versicolor", "virginica")


def test_predict_missing_features(client):
    resp = client.post("/predict", json={})
    assert resp.status_code == 400


def test_predict_wrong_length(client):
    resp = client.post("/predict", json={"features": [1, 2, 3]})
    assert resp.status_code == 400


def test_predict_non_numeric(client):
    resp = client.post("/predict", json={"features": ["a", "b", "c", "d"]})
    assert resp.status_code == 400
