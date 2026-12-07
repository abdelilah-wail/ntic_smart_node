"""Feedback manager: coordinates LED color, buzzer pattern, and display message."""

from app.drivers.base import BuzzerDriver, DisplayDriver, StatusLedDriver


class FeedbackManager:
    """Translates system events into LED, buzzer, and display outputs."""

    def __init__(
        self,
        led: StatusLedDriver,
        buzzer: BuzzerDriver,
        display: DisplayDriver,
    ) -> None:
        self._led = led
        self._buzzer = buzzer
        self._display = display

    def on_idle(self) -> None:
        self._led.write("green")
        self._buzzer.write("off")
        self._display.write("NTIC SmartNode pret")

    def on_access_granted(self, card_id: str) -> None:
        self._led.write("green")
        self._buzzer.write("beep_ok")
        self._display.write(f"AUTORISE : {card_id}")

    def on_access_denied(self, card_id: str) -> None:
        self._led.write("red")
        self._buzzer.write("beep_error")
        self._display.write(f"REFUSE : {card_id}")

    def on_door_opened_remotely(self) -> None:
        self._led.write("blue")
        self._buzzer.write("beep_ok")
        self._display.write("Porte ouverte (distance)")

    def on_door_closed(self, alarm_active: bool = False) -> None:
        if alarm_active:
            self.on_tamper(True)
        else:
            self.on_idle()

    def on_tamper(self, active: bool) -> None:
        if active:
            self._led.write("red")
            self._buzzer.write("alarm")
            self._display.write("ALERTE : boitier force")
        else:
            self.on_idle()

    def read_led_color(self) -> str:
        return self._led.read()

    def read_display_message(self) -> str:
        return self._display.read()

    def read_buzzer_pattern(self) -> str:
        return self._buzzer.read()
