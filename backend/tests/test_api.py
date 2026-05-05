from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app, base_url="http://localhost")


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"


def test_list_scenarios_endpoint() -> None:
    response = client.get("/scenarios")
    assert response.status_code == 200
    payload = response.json()
    assert payload["count"] >= 4


def test_run_endpoint_with_valid_scenario() -> None:
    response = client.post(
        "/run",
        json={"scenario_id": "tool-timeout", "policy_mode": "balanced", "seed": 42},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["scenario_id"] == "tool-timeout"
    assert payload["policy_mode"] == "balanced"
    assert len(payload["events"]) == 4


def test_run_endpoint_with_unknown_scenario() -> None:
    response = client.post("/run", json={"scenario_id": "unknown", "policy_mode": "balanced"})
    assert response.status_code == 404


def test_scorecard_endpoint_returns_entries() -> None:
    response = client.get("/scorecard?policy_mode=strict")
    assert response.status_code == 200
    payload = response.json()
    assert payload["policy_mode"] == "strict"
    assert len(payload["scenarios"]) >= 4


def test_invalid_content_length_header_returns_400() -> None:
    response = client.get("/health", headers={"content-length": "invalid"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid content-length header"


def test_health_response_includes_security_headers() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["referrer-policy"] == "no-referrer"
