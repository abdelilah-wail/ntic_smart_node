"""Unit tests for AccessService with in-memory SQLite."""

from app.repositories.sqlite_repo import SqliteRepository
from app.services.access_service import AccessService


def test_access_service_with_in_memory_sqlite() -> None:
    repo = SqliteRepository(db_path=":memory:")
    try:
        service = AccessService(repository=repo)
        service.seed_if_empty("PROF01")

        assert service.is_authorized("PROF01") is True
        assert service.is_authorized("UNKNOWN") is False

        service.register_card("STU01")
        assert service.is_authorized("STU01") is True
        assert [c.card_id for c in service.list_cards()] == ["PROF01", "STU01"]

        assert service.remove_card("STU01") is True
        assert service.remove_card("STU01") is False
        assert service.is_authorized("STU01") is False

        service.record_access("PROF01", granted=True)
        service.record_access("BAD99", granted=False)
        logs = service.get_access_log(limit=10)
        assert len(logs) == 2
        assert logs[0].card_id == "BAD99"
        assert logs[0].granted is False
        assert logs[1].card_id == "PROF01"
        assert logs[1].granted is True
    finally:
        repo.close()
