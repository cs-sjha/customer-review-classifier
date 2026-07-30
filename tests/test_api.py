from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_predict_endpoint():
    response = client.post("/predict", json={"review": "Amazing phone"})
    assert response.status_code == 422

    response = client.post("/predict?review=Amazing+phone")
    assert response.status_code == 200
    payload = response.json()
    assert payload["review"] == "Amazing phone"
    assert payload["sentiment"] in {"Positive", "Negative", "Neutral"}
    assert isinstance(payload["spam"], bool)
