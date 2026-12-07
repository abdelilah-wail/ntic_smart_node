"""Hardware abstraction drivers (interfaces and simulated implementations)."""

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
from app.drivers.simulated import (
    SimulatedBuzzerDriver,
    SimulatedCardReaderDriver,
    SimulatedDisplayDriver,
    SimulatedLdrDriver,
    SimulatedPirDriver,
    SimulatedRelayDriver,
    SimulatedStatusLedDriver,
    SimulatedTamperDriver,
)

__all__ = [
    "PirDriver",
    "LdrDriver",
    "CardReaderDriver",
    "TamperDriver",
    "RelayDriver",
    "BuzzerDriver",
    "StatusLedDriver",
    "DisplayDriver",
    "SimulatedPirDriver",
    "SimulatedLdrDriver",
    "SimulatedCardReaderDriver",
    "SimulatedTamperDriver",
    "SimulatedRelayDriver",
    "SimulatedBuzzerDriver",
    "SimulatedStatusLedDriver",
    "SimulatedDisplayDriver",
]
