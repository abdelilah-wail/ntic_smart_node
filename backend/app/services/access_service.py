"""Access service: manages authorised cards and access logs."""

from app.repositories.sqlite_repo import AccessLogRecord, CardRecord, SqliteRepository


class AccessService:
    """Handles card authorization registry and access log persistence."""

    def __init__(self, repository: SqliteRepository) -> None:
        self._repo = repository

    def seed_if_empty(self, default_card_id: str) -> None:
        """Seed the initial authorised card when the registry is empty."""
        if not self._repo.list_cards():
            self._repo.add_card(default_card_id)

    def is_authorized(self, card_id: str) -> bool:
        return self._repo.is_card_authorized(card_id)

    def register_card(self, card_id: str) -> CardRecord:
        return self._repo.add_card(card_id)

    def remove_card(self, card_id: str) -> bool:
        return self._repo.remove_card(card_id)

    def list_cards(self) -> list[CardRecord]:
        return self._repo.list_cards()

    def record_access(self, card_id: str, granted: bool) -> AccessLogRecord:
        return self._repo.log_access(card_id=card_id, granted=granted)

    def get_access_log(self, limit: int = 20) -> list[AccessLogRecord]:
        return self._repo.list_access_logs(limit=limit)
