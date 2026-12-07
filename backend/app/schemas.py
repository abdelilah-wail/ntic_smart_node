"""Pydantic schemas for REST API and WebSocket payloads."""

from typing import Any, Literal
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "ok"


class DeviceState(BaseModel):
    presence: bool
    light_level: int = Field(ge=0, le=4095)
    is_dark: bool
    lighting_on: bool
    door_open: bool
    tamper: bool
    led_color: str
    display_message: str


class BoolSimulationRequest(BaseModel):
    value: bool


class LightSimulationRequest(BaseModel):
    level: int = Field(ge=0, le=4095)


class CardSimulationRequest(BaseModel):
    card_id: str = Field(min_length=1, max_length=64)


class CardSimulationResponse(BaseModel):
    card_id: str
    granted: bool
    door_open: bool
    led_color: str
    display_message: str


class CardCreateRequest(BaseModel):
    card_id: str = Field(min_length=1, max_length=64)


class CardItem(BaseModel):
    card_id: str
    created_at: str


class AccessLogEntry(BaseModel):
    timestamp: str
    card_id: str
    granted: bool


class DoorOpenResponse(BaseModel):
    door_open: bool
    duration_s: float


class WsEvent(BaseModel):
    type: Literal["state_changed", "access", "tamper", "door"]
    payload: dict[str, Any]
    timestamp: str
