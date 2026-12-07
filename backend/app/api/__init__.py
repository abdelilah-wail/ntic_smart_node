"""REST and WebSocket API routers."""

from app.api.routes import router as rest_router
from app.api.ws import router as ws_router

__all__ = ["rest_router", "ws_router"]
