"""Telemetry service: builds a snapshot of current device state."""

from app.managers.access_manager import AccessManager
from app.managers.feedback_manager import FeedbackManager
from app.managers.lighting_manager import LightingManager
from app.managers.security_manager import SecurityManager
from app.schemas import DeviceState


class TelemetryService:
    """Aggregates manager states into a DeviceState snapshot."""

    def __init__(
        self,
        access_manager: AccessManager,
        lighting_manager: LightingManager,
        security_manager: SecurityManager,
        feedback_manager: FeedbackManager,
    ) -> None:
        self._access = access_manager
        self._lighting = lighting_manager
        self._security = security_manager
        self._feedback = feedback_manager

    def get_state(self) -> DeviceState:
        """Return the current device state snapshot."""
        lighting = self._lighting.evaluate()
        return DeviceState(
            presence=lighting.presence,
            light_level=lighting.light_level,
            is_dark=lighting.is_dark,
            lighting_on=lighting.lighting_on,
            door_open=self._access.is_door_open(),
            tamper=self._security.is_alarm_active(),
            led_color=self._feedback.read_led_color(),
            display_message=self._feedback.read_display_message(),
        )
