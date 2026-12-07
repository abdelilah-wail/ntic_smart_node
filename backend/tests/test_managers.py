"""Unit tests for managers layer."""

import pytest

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
from app.managers.access_manager import AccessManager
from app.managers.feedback_manager import FeedbackManager
from app.managers.lighting_manager import LightingManager
from app.managers.security_manager import SecurityManager


def test_access_manager_granted_and_denied() -> None:
    reader = SimulatedCardReaderDriver()
    relay = SimulatedRelayDriver()
    manager = AccessManager(card_reader=reader, relay=relay)

    assert manager.process_card("UNKNOWN", is_authorized=False) is False
    assert reader.read() == "UNKNOWN"
    assert manager.is_door_open() is False

    assert manager.process_card("PROF01", is_authorized=True) is True
    assert reader.read() == "PROF01"
    assert manager.is_door_open() is True

    manager.close_door()
    assert manager.is_door_open() is False


@pytest.mark.parametrize(
    ("presence", "light_level", "expected_is_dark", "expected_lighting"),
    [
        (False, 500, False, False),
        (False, 3000, True, False),
        (True, 500, False, False),
        (True, 3000, True, True),
    ],
)
def test_lighting_manager_truth_table(
    presence: bool,
    light_level: int,
    expected_is_dark: bool,
    expected_lighting: bool,
) -> None:
    pir = SimulatedPirDriver()
    ldr = SimulatedLdrDriver()
    manager = LightingManager(pir=pir, ldr=ldr, dark_threshold=2000, dark_is_high=True)

    manager.set_presence(presence)
    state = manager.set_light_level(light_level)

    assert state.presence is presence
    assert state.light_level == light_level
    assert state.is_dark is expected_is_dark
    assert state.lighting_on is expected_lighting


def test_security_manager() -> None:
    tamper = SimulatedTamperDriver()
    manager = SecurityManager(tamper=tamper)

    assert manager.is_alarm_active() is False
    assert manager.set_tamper(True) is True
    assert manager.is_alarm_active() is True
    assert manager.set_tamper(False) is False


def test_feedback_manager() -> None:
    led = SimulatedStatusLedDriver()
    buzzer = SimulatedBuzzerDriver()
    display = SimulatedDisplayDriver()
    feedback = FeedbackManager(led=led, buzzer=buzzer, display=display)

    feedback.on_access_denied("BAD01")
    assert led.read() == "red"
    assert buzzer.read() == "beep_error"
    assert display.read() == "REFUSE : BAD01"

    feedback.on_access_granted("PROF01")
    assert led.read() == "green"
    assert buzzer.read() == "beep_ok"
    assert display.read() == "AUTORISE : PROF01"

    feedback.on_door_opened_remotely()
    assert led.read() == "blue"
    assert display.read() == "Porte ouverte (distance)"

    feedback.on_tamper(True)
    assert led.read() == "red"
    assert buzzer.read() == "alarm"
    assert display.read() == "ALERTE : boitier force"

    feedback.on_tamper(False)
    assert led.read() == "green"
    assert buzzer.read() == "off"
    assert display.read() == "NTIC SmartNode pret"
