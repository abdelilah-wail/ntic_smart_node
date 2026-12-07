"""FastAPI application factory and dependency wiring."""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router as rest_router
from app.api.ws import router as ws_router
from app.config import Settings, get_settings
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
from app.repositories.sqlite_repo import SqliteRepository
from app.services.access_service import AccessService
from app.services.device_service import DeviceService
from app.services.event_bus import EventBus
from app.services.telemetry_service import TelemetryService


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and wire the NTIC SmartNode FastAPI application."""
    cfg = settings or get_settings()

    # Layer 1: Drivers
    pir_driver = SimulatedPirDriver()
    ldr_driver = SimulatedLdrDriver()
    card_driver = SimulatedCardReaderDriver()
    tamper_driver = SimulatedTamperDriver()
    relay_driver = SimulatedRelayDriver()
    buzzer_driver = SimulatedBuzzerDriver()
    led_driver = SimulatedStatusLedDriver()
    display_driver = SimulatedDisplayDriver()

    # Layer 2: Managers
    access_manager = AccessManager(card_reader=card_driver, relay=relay_driver)
    lighting_manager = LightingManager(
        pir=pir_driver,
        ldr=ldr_driver,
        dark_threshold=cfg.dark_threshold,
        dark_is_high=cfg.dark_is_high,
    )
    security_manager = SecurityManager(tamper=tamper_driver)
    feedback_manager = FeedbackManager(
        led=led_driver,
        buzzer=buzzer_driver,
        display=display_driver,
    )

    # Layer 3: Repositories & Services
    repository = SqliteRepository(db_path=cfg.db_path)
    access_service = AccessService(repository=repository)
    access_service.seed_if_empty(cfg.default_seed_card)

    telemetry_service = TelemetryService(
        access_manager=access_manager,
        lighting_manager=lighting_manager,
        security_manager=security_manager,
        feedback_manager=feedback_manager,
    )
    event_bus = EventBus()
    device_service = DeviceService(
        access_manager=access_manager,
        lighting_manager=lighting_manager,
        security_manager=security_manager,
        feedback_manager=feedback_manager,
        access_service=access_service,
        telemetry_service=telemetry_service,
        event_bus=event_bus,
        door_open_duration_s=cfg.door_open_duration_s,
        feedback_reset_seconds=cfg.feedback_reset_seconds,
    )

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        try:
            yield
        finally:
            await device_service.shutdown()
            repository.close()

    # Layer 4: FastAPI app & routes
    application = FastAPI(title="NTIC SmartNode API", lifespan=lifespan)
    application.state.device_service = device_service
    application.state.event_bus = event_bus
    application.include_router(rest_router)
    application.include_router(ws_router)

    frontend_dir = Path(__file__).resolve().parents[2] / "frontend"
    if frontend_dir.is_dir():
        application.mount(
            "/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend"
        )

    return application


app = create_app()
