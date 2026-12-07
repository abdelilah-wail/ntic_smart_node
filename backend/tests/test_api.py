"""API integration tests using FastAPI TestClient."""

import time

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app


def _make_client(door_open_duration_s: float = 0.1) -> TestClient:
    settings = Settings(
        door_open_duration_s=door_open_duration_s,
        dark_threshold=2000,
        dark_is_high=True,
        db_path=":memory:",
        default_seed_card="PROF01",
    )
    return TestClient(create_app(settings))


def test_health_and_initial_state() -> None:
    with _make_client() as client:
        health = client.get("/api/health")
        assert health.status_code == 200
        assert health.json() == {"status": "ok"}

        state = client.get("/api/state")
        assert state.status_code == 200
        data = state.json()
        assert data["presence"] is False
        assert data["door_open"] is False
        assert data["tamper"] is False
        assert data["led_color"] == "green"


def test_simulate_card_known_and_unknown_and_auto_close() -> None:
    with _make_client(door_open_duration_s=0.1) as client:
        denied = client.post("/api/simulate/card", json={"card_id": "UNKNOWN"})
        assert denied.status_code == 200
        assert denied.json()["granted"] is False
        assert denied.json()["door_open"] is False

        granted = client.post("/api/simulate/card", json={"card_id": "PROF01"})
        assert granted.status_code == 200
        assert granted.json()["granted"] is True
        assert granted.json()["door_open"] is True

        # Wait for the asyncio auto-close task to close the relay.
        time.sleep(0.2)
        state = client.get("/api/state")
        assert state.status_code == 200
        assert state.json()["door_open"] is False

        logs = client.get("/api/access-log?limit=20")
        assert logs.status_code == 200
        entries = logs.json()
        assert len(entries) == 2
        assert entries[0]["card_id"] == "PROF01"
        assert entries[0]["granted"] is True
        assert entries[1]["card_id"] == "UNKNOWN"
        assert entries[1]["granted"] is False


def test_cards_crud() -> None:
    with _make_client() as client:
        listed = client.get("/api/cards")
        assert listed.status_code == 200
        assert [c["card_id"] for c in listed.json()] == ["PROF01"]

        created = client.post("/api/cards", json={"card_id": "BADGE42"})
        assert created.status_code == 201
        assert created.json()["card_id"] == "BADGE42"

        listed_after = client.get("/api/cards")
        assert [c["card_id"] for c in listed_after.json()] == ["PROF01", "BADGE42"]

        deleted = client.delete("/api/cards/BADGE42")
        assert deleted.status_code == 200
        assert deleted.json()["deleted"] is True

        missing = client.delete("/api/cards/BADGE42")
        assert missing.status_code == 404


def test_websocket_receives_events() -> None:
    with _make_client() as client:
        with client.websocket_connect("/ws") as ws:
            res = client.post("/api/simulate/presence", json={"value": True})
            assert res.status_code == 200
            event = ws.receive_json()
            assert event["type"] == "state_changed"
            assert event["payload"]["presence"] is True
            assert "timestamp" in event
