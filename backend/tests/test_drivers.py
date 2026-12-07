"""Unit tests for simulated hardware drivers."""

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


def test_pir_driver_read_write() -> None:
    pir = SimulatedPirDriver()
    assert pir.read() is False
    pir.write(True)
    assert pir.read() is True


def test_ldr_driver_clamps_range() -> None:
    ldr = SimulatedLdrDriver(initial=1200)
    assert ldr.read() == 1200
    ldr.write(-50)
    assert ldr.read() == 0
    ldr.write(9999)
    assert ldr.read() == 4095


def test_card_reader_driver_read_write() -> None:
    reader = SimulatedCardReaderDriver()
    assert reader.read() is None
    reader.write("PROF01")
    assert reader.read() == "PROF01"


def test_tamper_and_relay_drivers() -> None:
    tamper = SimulatedTamperDriver()
    relay = SimulatedRelayDriver()
    assert tamper.read() is False
    assert relay.read() is False
    tamper.write(True)
    relay.write(True)
    assert tamper.read() is True
    assert relay.read() is True


def test_feedback_actuator_drivers() -> None:
    buzzer = SimulatedBuzzerDriver()
    led = SimulatedStatusLedDriver()
    display = SimulatedDisplayDriver()

    buzzer.write("beep_ok")
    led.write("blue")
    display.write("Hello")

    assert buzzer.read() == "beep_ok"
    assert led.read() == "blue"
    assert display.read() == "Hello"
