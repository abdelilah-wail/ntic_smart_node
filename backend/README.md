# NTIC SmartNode – Backend

FastAPI backend for the NTIC SmartNode connected object (door access control + smart lighting).

## Setup & Run (from `backend/`)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run Tests (from `backend/`)

```bash
pytest -q
```

## Architecture & Dependency Rule

Dependency rule: **`api -> services -> managers -> drivers`**; **`repositories`** are used by **`services`** only. A lower layer never imports a higher one.

- **Drivers (`app/drivers/`)**: Abstract hardware interfaces (`base.py`) and in-memory simulated implementations (`simulated.py`) exposing only `read()` / `write()` primitives with zero business logic.
- **Managers (`app/managers/`)**: Pure business rules (`AccessManager`, `LightingManager`, `SecurityManager`, `FeedbackManager`) depending exclusively on drivers.
- **Repositories (`app/repositories/`)**: SQLite persistence (`SqliteRepository`) for authorised cards and access logs.
- **Services (`app/services/`)**: Orchestration (`DeviceService`), card/log registry (`AccessService`), state snapshots (`TelemetryService`), and in-process WebSocket pub/sub (`EventBus`).
- **API (`app/api/`)**: FastAPI REST endpoints (`routes.py`) and WebSocket stream (`ws.py`), wired together in `app/main.py`.
