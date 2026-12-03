import pytest

from app import APP_VERSION, app


@pytest.fixture
def client():
    return app.test_client()


def test_home(client):
    assert client.get("/").json["version"] == APP_VERSION


def test_prediction(client):
    response = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert response.status_code == 200
    assert response.json == {"species": "setosa", "version": APP_VERSION}


@pytest.mark.parametrize("payload", [
    {"features": [5.1]}, {"features": [True, 3.5, 1.4, 0.2]},
    {"features": [5.1, 3.5, "1.4", 0.2]}, {"features": [0, 3.5, 1.4, 0.2]},
    [5.1, 3.5, 1.4, 0.2],
])
def test_invalid_prediction(client, payload):
    assert client.post("/predict", json=payload).status_code == 400
