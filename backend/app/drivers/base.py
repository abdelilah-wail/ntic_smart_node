"""Abstract hardware driver interfaces.

Drivers expose pure read()/write() hardware primitives without business logic.
"""

from abc import ABC, abstractmethod


class PirDriver(ABC):
    @abstractmethod
    def read(self) -> bool:
        """Return True when motion/presence is detected."""

    @abstractmethod
    def write(self, value: bool) -> None:
        """Set simulated presence sensor state."""


class LdrDriver(ABC):
    @abstractmethod
    def read(self) -> int:
        """Return raw light ADC level in [0, 4095]."""

    @abstractmethod
    def write(self, level: int) -> None:
        """Set simulated light ADC level."""


class CardReaderDriver(ABC):
    @abstractmethod
    def read(self) -> str | None:
        """Return the last scanned card ID, or None if no card is present."""

    @abstractmethod
    def write(self, card_id: str | None) -> None:
        """Set or clear the scanned card ID."""


class TamperDriver(ABC):
    @abstractmethod
    def read(self) -> bool:
        """Return True when the tamper switch is triggered."""

    @abstractmethod
    def write(self, value: bool) -> None:
        """Set simulated tamper switch state."""


class RelayDriver(ABC):
    @abstractmethod
    def read(self) -> bool:
        """Return True when the relay is energized (open)."""

    @abstractmethod
    def write(self, active: bool) -> None:
        """Energize (True) or de-energize (False) the relay."""


class BuzzerDriver(ABC):
    @abstractmethod
    def read(self) -> str:
        """Return the last buzzer pattern/tone played."""

    @abstractmethod
    def write(self, pattern: str) -> None:
        """Trigger a buzzer pattern/tone."""


class StatusLedDriver(ABC):
    @abstractmethod
    def read(self) -> str:
        """Return the current LED color."""

    @abstractmethod
    def write(self, color: str) -> None:
        """Set the LED color."""


class DisplayDriver(ABC):
    @abstractmethod
    def read(self) -> str:
        """Return the current display message."""

    @abstractmethod
    def write(self, message: str) -> None:
        """Update the display message."""
