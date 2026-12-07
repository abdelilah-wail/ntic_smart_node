"""Application configuration settings."""

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Runtime settings for NTIC SmartNode backend."""

    door_open_duration_s: float = float(os.getenv("SMARTNODE_DOOR_DURATION_S", "3.0"))
    feedback_reset_seconds: float = float(os.getenv("SMARTNODE_FEEDBACK_RESET_S", "3.0"))
    dark_threshold: int = int(os.getenv("SMARTNODE_DARK_THRESHOLD", "2000"))
    dark_is_high: bool = os.getenv("SMARTNODE_DARK_IS_HIGH", "true").lower() == "true"
    db_path: str = os.getenv("SMARTNODE_DB_PATH", str(Path("smartnode.db")))
    default_seed_card: str = os.getenv("SMARTNODE_SEED_CARD", "PROF01")


def get_settings() -> Settings:
    """Return a Settings instance loaded from environment defaults."""
    return Settings()
