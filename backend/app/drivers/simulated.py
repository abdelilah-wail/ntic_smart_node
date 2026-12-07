"""In-memory simulated implementations of hardware drivers."""

from app.drivers.base import (
    BuzzerDriver,
    CardReaderDriver,
    DisplayDriver,
    LdrDriver,
    PirDriver,
    RelayDriver,
    StatusLedDriver,
    TamperDriver,
)


class SimulatedPirDriver(PirDriver):
    def __init__(self, initial: bool = False) -> None:
        self._value = initial

    def read(self) -> bool:
        return self._value

    def write(self, value: bool) -> None:
        self._value = bool(value)


class SimulatedLdrDriver(LdrDriver):
    def __init__(self, initial: int = 1000) -> None:
        self._level = self._clamp(initial)

    @staticmethod
    def _clamp(level: int) -> int:
        return max(0, min(4095, int(level)))

    def read(self) -> int:
        return self._level

    def write(self, level: int) -> None:
        self._level = self._clamp(level)


class SimulatedCardReaderDriver(CardReaderDriver):
    def __init__(self) -> None:
        self._card_id: str | None = None

    def read(self) -> str | None:
        return self._card_id

    def write(self, card_id: str | None) -> None:
        self._card_id = card_id


class SimulatedTamperDriver(TamperDriver):
    def __init__(self, initial: bool = False) -> None:
        self._value = initial

    def read(self) -> bool:
        return self._value

    def write(self, value: bool) -> None:
        self._value = bool(value)


class SimulatedRelayDriver(RelayDriver):
    def __init__(self, initial: bool = False) -> None:
        self._active = initial

    def read(self) -> bool:
        return self._active

    def write(self, active: bool) -> None:
        self._active = bool(active)


class SimulatedBuzzerDriver(BuzzerDriver):
    def __init__(self) -> None:
        self._pattern = "off"

    def read(self) -> str:
        return self._pattern

    def write(self, pattern: str) -> None:
        self._pattern = pattern


class SimulatedStatusLedDriver(StatusLedDriver):
    def __init__(self, initial: str = "green") -> None:
        self._color = initial

    def read(self) -> str:
        return self._color

    def write(self, color: str) -> None:
        self._color = color


class SimulatedDisplayDriver(DisplayDriver):
    def __init__(self, initial: str = "NTIC SmartNode Ready") -> None:
        self._message = initial

    def read(self) -> str:
        return self._message

    def write(self, message: str) -> None:
        self._message = message
