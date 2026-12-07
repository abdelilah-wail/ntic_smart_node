"""Security manager: monitors tamper switch and alarm state."""

from app.drivers.base import TamperDriver


class SecurityManager:
    """Manages tamper detection and alarm state."""

    def __init__(self, tamper: TamperDriver) -> None:
        self._tamper = tamper

    def set_tamper(self, active: bool) -> bool:
        """Update tamper sensor state and return the resulting alarm status."""
        self._tamper.write(active)
        return self.is_alarm_active()

    def is_alarm_active(self) -> bool:
        """Return True when a tamper condition is active."""
        return self._tamper.read()
