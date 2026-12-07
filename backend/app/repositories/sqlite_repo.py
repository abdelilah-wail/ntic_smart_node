"""SQLite repository for authorised cards and access logs."""

from dataclasses import dataclass
from datetime import datetime, timezone
import sqlite3
import threading


@dataclass(frozen=True)
class CardRecord:
    card_id: str
    created_at: str


@dataclass(frozen=True)
class AccessLogRecord:
    timestamp: str
    card_id: str
    granted: bool


class SqliteRepository:
    """Manages SQLite persistence for authorised cards and access logs."""

    def __init__(self, db_path: str = "smartnode.db") -> None:
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._lock = threading.Lock()
        self._init_schema()

    def _init_schema(self) -> None:
        with self._lock:
            cur = self._conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS cards (
                    card_id TEXT PRIMARY KEY,
                    created_at TEXT NOT NULL
                )
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS access_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    card_id TEXT NOT NULL,
                    granted INTEGER NOT NULL
                )
                """
            )
            self._conn.commit()

    @staticmethod
    def _utc_now_iso() -> str:
        return datetime.now(timezone.utc).isoformat()

    def add_card(self, card_id: str) -> CardRecord:
        created_at = self._utc_now_iso()
        with self._lock:
            self._conn.execute(
                "INSERT OR IGNORE INTO cards (card_id, created_at) VALUES (?, ?)",
                (card_id, created_at),
            )
            self._conn.commit()
            row = self._conn.execute(
                "SELECT card_id, created_at FROM cards WHERE card_id = ?",
                (card_id,),
            ).fetchone()
        return CardRecord(card_id=row["card_id"], created_at=row["created_at"])

    def remove_card(self, card_id: str) -> bool:
        with self._lock:
            cur = self._conn.execute(
                "DELETE FROM cards WHERE card_id = ?",
                (card_id,),
            )
            self._conn.commit()
            return cur.rowcount > 0

    def is_card_authorized(self, card_id: str) -> bool:
        with self._lock:
            row = self._conn.execute(
                "SELECT 1 FROM cards WHERE card_id = ?",
                (card_id,),
            ).fetchone()
        return row is not None

    def list_cards(self) -> list[CardRecord]:
        with self._lock:
            rows = self._conn.execute(
                "SELECT card_id, created_at FROM cards ORDER BY created_at ASC, card_id ASC"
            ).fetchall()
        return [CardRecord(card_id=r["card_id"], created_at=r["created_at"]) for r in rows]

    def log_access(
        self, card_id: str, granted: bool, timestamp: str | None = None
    ) -> AccessLogRecord:
        ts = timestamp or self._utc_now_iso()
        with self._lock:
            self._conn.execute(
                "INSERT INTO access_log (timestamp, card_id, granted) VALUES (?, ?, ?)",
                (ts, card_id, 1 if granted else 0),
            )
            self._conn.commit()
        return AccessLogRecord(timestamp=ts, card_id=card_id, granted=granted)

    def list_access_logs(self, limit: int = 20) -> list[AccessLogRecord]:
        safe_limit = max(1, min(limit, 500))
        with self._lock:
            rows = self._conn.execute(
                """
                SELECT timestamp, card_id, granted
                FROM access_log
                ORDER BY id DESC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return [
            AccessLogRecord(
                timestamp=r["timestamp"],
                card_id=r["card_id"],
                granted=bool(r["granted"]),
            )
            for r in rows
        ]

    def close(self) -> None:
        with self._lock:
            self._conn.close()
