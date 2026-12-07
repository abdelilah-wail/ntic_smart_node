"""REST API routes for NTIC SmartNode."""

from fastapi import APIRouter, HTTPException, Query, Request, status

from app.schemas import (
    AccessLogEntry,
    BoolSimulationRequest,
    CardCreateRequest,
    CardItem,
    CardSimulationRequest,
    CardSimulationResponse,
    DeviceState,
    DoorOpenResponse,
    HealthResponse,
    LightSimulationRequest,
)
from app.services.device_service import DeviceService

router = APIRouter(prefix="/api", tags=["smartnode"])


def _get_device_service(request: Request) -> DeviceService:
    return request.app.state.device_service


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/state", response_model=DeviceState)
async def get_state(request: Request) -> DeviceState:
    return _get_device_service(request).get_state()


@router.post("/simulate/presence", response_model=DeviceState)
async def simulate_presence(
    body: BoolSimulationRequest, request: Request
) -> DeviceState:
    return await _get_device_service(request).simulate_presence(body.value)


@router.post("/simulate/light", response_model=DeviceState)
async def simulate_light(
    body: LightSimulationRequest, request: Request
) -> DeviceState:
    return await _get_device_service(request).simulate_light(body.level)


@router.post("/simulate/card", response_model=CardSimulationResponse)
async def simulate_card(
    body: CardSimulationRequest, request: Request
) -> CardSimulationResponse:
    return await _get_device_service(request).simulate_card(body.card_id)


@router.post("/simulate/tamper", response_model=DeviceState)
async def simulate_tamper(
    body: BoolSimulationRequest, request: Request
) -> DeviceState:
    return await _get_device_service(request).simulate_tamper(body.value)


@router.post("/door/open", response_model=DoorOpenResponse)
async def open_door(request: Request) -> DoorOpenResponse:
    return await _get_device_service(request).open_door_remote()


@router.get("/access-log", response_model=list[AccessLogEntry])
async def get_access_log(
    request: Request,
    limit: int = Query(default=20, ge=1, le=500),
) -> list[AccessLogEntry]:
    records = _get_device_service(request).get_access_log(limit=limit)
    return [
        AccessLogEntry(
            timestamp=r.timestamp,
            card_id=r.card_id,
            granted=r.granted,
        )
        for r in records
    ]


@router.get("/cards", response_model=list[CardItem])
async def list_cards(request: Request) -> list[CardItem]:
    records = _get_device_service(request).list_cards()
    return [CardItem(card_id=r.card_id, created_at=r.created_at) for r in records]


@router.post("/cards", response_model=CardItem, status_code=status.HTTP_201_CREATED)
async def create_card(body: CardCreateRequest, request: Request) -> CardItem:
    record = _get_device_service(request).register_card(body.card_id)
    return CardItem(card_id=record.card_id, created_at=record.created_at)


@router.delete("/cards/{card_id}")
async def delete_card(card_id: str, request: Request) -> dict[str, str | bool]:
    deleted = _get_device_service(request).remove_card(card_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Card '{card_id}' not found",
        )
    return {"deleted": True, "card_id": card_id}
