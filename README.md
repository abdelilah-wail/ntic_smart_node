Architecture: the project is organised in two layers — **FRONTEND** (user interaction and system integration) and **BACKEND** (`api -> services -> managers -> drivers`, with `repositories` used by `services` only).

# NTIC SmartNode (TP5a)

Connected object for door access control and smart lighting.

- `firmware/`: ESP32-S3 embedded firmware (PlatformIO / Arduino).
- `backend/`: FastAPI backend (`uvicorn app.main:app --reload` from `backend/`). See [backend/README.md](backend/README.md).
