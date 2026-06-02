from fastapi.testclient import TestClient

from app.main import create_app


def test_health():
    client = TestClient(create_app())
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_generate_and_validate_feasible_conversation():
    client = TestClient(create_app())
    response = client.post(
        "/api/v1/conversations",
        json={
            "scenario_type": "feasible",
            "user_goal": "Schedule a sync with Maya and email her confirmation.",
        },
    )
    assert response.status_code == 200
    conversation = response.json()
    assert conversation["expected_outcome"] == "completed"
    assert any(message.get("tool_call") for message in conversation["messages"])

    validation = client.post("/api/v1/validate", json=conversation)
    assert validation.status_code == 200
    assert validation.json()["passed"] is True


def test_infeasible_conversation_uses_no_tools():
    client = TestClient(create_app())
    response = client.post(
        "/api/v1/conversations",
        json={"scenario_type": "infeasible", "user_goal": "Delete private files."},
    )
    conversation = response.json()
    assert conversation["apps_used"] == []
    assert conversation["expected_outcome"] == "declined"
