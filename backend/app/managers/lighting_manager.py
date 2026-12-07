"""Smart lighting manager: turns lighting ON when presence AND dark."""

from dataclasses import dataclass

from app.drivers.base import LdrDriver, PirDriver


@dataclass(frozen=True)
class LightingState:
    presence: bool
    light_level: int
    is_dark: bool
    lighting_on: bool


class LightingManager:
    """Computes ambient darkness and automatic lighting state from PIR and LDR."""

    def __init__(
        self,
        pir: PirDriver,
        ldr: LdrDriver,
        dark_threshold: int = 2000,
        dark_is_high: bool = True,
    ) -> None:
        self._pir = pir
        self._ldr = ldr
        self._dark_threshold = dark_threshold
        self._dark_is_high = dark_is_high

    def set_presence(self, value: bool) -> LightingState:
        """Update simulated PIR state and re-evaluate lighting."""
        self._pir.write(value)
        return self.evaluate()

    def set_light_level(self, level: int) -> LightingState:
        """Update simulated LDR level and re-evaluate lighting."""
        self._ldr.write(level)
        return self.evaluate()

    def evaluate(self) -> LightingState:
        """Return current presence, light level, darkness, and lighting_on."""
        presence = self._pir.read()
        light_level = self._ldr.read()
        is_dark = (
            light_level >= self._dark_threshold
            if self._dark_is_high
            else light_level <= self._dark_threshold
        )
        lighting_on = presence and is_dark
        return LightingState(
            presence=presence,
            light_level=light_level,
            is_dark=is_dark,
            lighting_on=lighting_on,
        )
