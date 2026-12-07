"""Device service: single entry point coordinating managers, repositories, and events."""

import asyncio

from app.managers.access_manager import AccessManager
from app.managers.feedback_manager import FeedbackManager
from app.managers.lighting_manager import LightingManager
from app.managers.security_manager import SecurityManager
from app.repositories.sqlite_repo import AccessLogRecord, CardRecord
from app.schemas import CardSimulationResponse, DeviceState, DoorOpenResponse
from app.services.access_service import AccessService
from app.services.event_bus import EventBus
from app.services.telemetry_service import TelemetryService


class DeviceService:
    """Orchestrates SmartNode operations, timers, and event publishing."""

    def __init__(
        self,
        access_manager: AccessManager,
        lighting_manager: LightingManager,
        security_manager: SecurityManager,
        feedback_manager: FeedbackManager,
        access_service: AccessService,
        telemetry_service: TelemetryService,
        event_bus: EventBus,
        door_open_duration_s: float = 3.0,
        feedback_reset_seconds: float = 3.0,
    ) -> None:
        self._access = access_manager
        self._lighting = lighting_manager
        self._security = security_manager
        self._feedback = feedback_manager
        self._access_service = access_service
        self._telemetry = telemetry_service
        self._event_bus = event_bus
        self._door_open_duration_s = door_open_duration_s
        self._feedback_reset_seconds = feedback_reset_seconds
        self._door_close_task: asyncio.Task[None] | None = None
        self._feedback_reset_task: asyncio.Task[None] | None = None

    def get_state(self) -> DeviceState:
        return self._telemetry.get_state()

    async def simulate_presence(self, value: bool) -> DeviceState:
        self._lighting.set_presence(value)
        state = self._telemetry.get_state()
        await self._event_bus.publish("state_changed", state.model_dump())
        return state

    async def simulate_light(self, level: int) -> DeviceState:
        self._lighting.set_light_level(level)
        state = self._telemetry.get_state()
        await self._event_bus.publish("state_changed", state.model_dump())
        return state

    async def simulate_tamper(self, value: bool) -> DeviceState:
        active = self._security.set_tamper(value)
        self._feedback.on_tamper(active)
        if active:
            self._cancel_feedback_reset()
        else:
            self._schedule_feedback_reset()
        state = self._telemetry.get_state()
        await self._event_bus.publish("tamper", {"tamper": active})
        await self._event_bus.publish("state_changed", state.model_dump())
        return state

    async def simulate_card(self, card_id: str) -> CardSimulationResponse:
        normalized = card_id.strip()
        authorized = self._access_service.is_authorized(normalized)
        granted = self._access.process_card(normalized, authorized)
        self._access_service.record_access(normalized, granted)

        if granted:
            self._feedback.on_access_granted(normalized)
            self._schedule_door_close()
            await self._event_bus.publish(
                "door",
                {"door_open": True, "source": "card", "card_id": normalized},
            )
        else:
            self._feedback.on_access_denied(normalized)
        self._schedule_feedback_reset()

        state = self._telemetry.get_state()
        await self._event_bus.publish(
            "access",
            {"card_id": normalized, "granted": granted},
        )
        await self._event_bus.publish("state_changed", state.model_dump())
        return CardSimulationResponse(
            card_id=normalized,
            granted=granted,
            door_open=state.door_open,
            led_color=state.led_color,
            display_message=state.display_message,
        )

    async def open_door_remote(self) -> DoorOpenResponse:
        self._access.open_door()
        self._feedback.on_door_opened_remotely()
        self._schedule_door_close()
        self._schedule_feedback_reset()
        state = self._telemetry.get_state()
        await self._event_bus.publish("door", {"door_open": True, "source": "remote"})
        await self._event_bus.publish("state_changed", state.model_dump())
        return DoorOpenResponse(door_open=True, duration_s=self._door_open_duration_s)

    def list_cards(self) -> list[CardRecord]:
        return self._access_service.list_cards()

    def register_card(self, card_id: str) -> CardRecord:
        return self._access_service.register_card(card_id.strip())

    def remove_card(self, card_id: str) -> bool:
        return self._access_service.remove_card(card_id.strip())

    def get_access_log(self, limit: int = 20) -> list[AccessLogRecord]:
        return self._access_service.get_access_log(limit=limit)

    def _schedule_door_close(self) -> None:
        if self._door_close_task is not None and not self._door_close_task.done():
            self._door_close_task.cancel()
        self._door_close_task = asyncio.create_task(self._auto_close_door())

    async def _auto_close_door(self) -> None:
        try:
            await asyncio.sleep(self._door_open_duration_s)
            self._access.close_door()
            state = self._telemetry.get_state()
            await self._event_bus.publish(
                "door",
                {"door_open": False, "source": "auto_close"},
            )
            await self._event_bus.publish("state_changed", state.model_dump())
        except asyncio.CancelledError:
            # Cancelled when a newer door-open request extends the timer or on shutdown.
            pass

    def _cancel_feedback_reset(self) -> None:
        if self._feedback_reset_task is not None and not self._feedback_reset_task.done():
            self._feedback_reset_task.cancel()

    def _schedule_feedback_reset(self) -> None:
        self._cancel_feedback_reset()
        self._feedback_reset_task = asyncio.create_task(self._auto_reset_feedback())

    async def _auto_reset_feedback(self) -> None:
        try:
            await asyncio.sleep(self._feedback_reset_seconds)
            if self._security.is_alarm_active():
                return
            self._feedback.on_idle()
            state = self._telemetry.get_state()
            await self._event_bus.publish("state_changed", state.model_dump())
        except asyncio.CancelledError:
            # Cancelled when a newer feedback event restarts the timer or on shutdown.
            pass

    async def shutdown(self) -> None:
        """Cancel any active background timers."""
        for task in (self._door_close_task, self._feedback_reset_task):
            if task is not None and not task.done():
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)
