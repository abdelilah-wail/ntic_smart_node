"""WebSocket endpoint for real-time SmartNode events."""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.event_bus import EventBus

router = APIRouter(tags=["websocket"])


@router.websocket("/ws")
async def websocket_events(websocket: WebSocket) -> None:
    await websocket.accept()
    event_bus: EventBus = websocket.app.state.event_bus
    queue = event_bus.subscribe()
    try:
        while True:
            event = await queue.get()
            await websocket.send_json(event)
    except WebSocketDisconnect:
        pass
    finally:
        event_bus.unsubscribe(queue)
