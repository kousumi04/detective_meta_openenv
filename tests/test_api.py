from fastapi.testclient import TestClient

from app.server import app

client = TestClient(app)


def test_reset_returns_200() -> None:
    response = client.post("/reset")

    assert response.status_code == 200


def test_step_returns_200() -> None:
    client.post("/reset")
    response = client.post("/step", json={"action_type": "ask_direct"})

    assert response.status_code == 200


def test_state_returns_200() -> None:
    response = client.get("/state")

    assert response.status_code == 200


def test_state_does_not_expose_culprit_identity() -> None:
    response = client.get("/state")
    payload = response.json()

    assert "culprit" not in payload
    assert "suspects" not in payload


def test_state_contains_status_and_time_remaining() -> None:
    response = client.get("/state")
    payload = response.json()

    assert "status" in payload
    assert "time_remaining" in payload
