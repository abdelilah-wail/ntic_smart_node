Architecture: the project is organised in two layers — **FRONTEND** (`components -> store -> api`, user interaction and system integration) and **BACKEND** (`api -> services -> managers -> drivers`, with `repositories` used by `services` only).

# NTIC SmartNode (TP5a)

Connected object for door access control and smart lighting.

## Two-Layer Architecture

- **Backend (`backend/`)**: FastAPI + SQLite + simulated hardware drivers.
  - `app/drivers/`: abstract hardware interfaces and in-memory simulators (`read`/`write` only).
  - `app/managers/`: pure business rules (`AccessManager`, `LightingManager`, `SecurityManager`, `FeedbackManager`).
  - `app/repositories/`: SQLite persistence (`cards`, `access_log`).
  - `app/services/`: orchestration (`DeviceService`, `AccessService`, `TelemetryService`, `EventBus`).
  - `app/api/`: REST endpoints (`/api/*`) and WebSocket stream (`/ws`).
- **Frontend (`frontend/`)**: Vanilla HTML/CSS/ES modules served at `/` by the backend.
  - `js/api/`: REST `fetch` client and auto-reconnecting WebSocket client.
  - `js/state/`: observable `store.js` with WebSocket sync and 5 s polling fallback.
  - `js/components/`: modular UI panels (`statusBar`, `doorPanel`, `lightingPanel`, `securityPanel`, `hardwareSimulator`, `cardsManager`, `accessLog`, `eventFeed`).
- **Firmware (`firmware/`)**: ESP32-S3 embedded firmware (PlatformIO / Arduino).

## Repository Tree

```text
ntic_smart_node/
├── README.md
├── docs/
│   ├── API.md
│   └── screenshots/
├── backend/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── README.md
└── firmware/
```

## Run Everything

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/` in your browser.

## Relation avec le firmware

Dans cette version, le backend fonctionne avec des **drivers simulés en mémoire** (implémentation logicielle des interfaces matérielles définies dans `backend/app/drivers/base.py`). Le dossier `firmware/` contient l'implémentation matérielle de la même architecture en couches pour l'ESP32-S3 (`drivers`, `managers`, `services`, `ui`) et publie ses messages via MQTT. La connexion entre les deux (ajout d'un driver ou d'une passerelle MQTT côté backend) constitue une évolution future planifiée et **n'est pas implémentée dans cette version**.

| Couche Firmware (`firmware/`) | Équivalent Backend / Frontend | Rôle |
| --- | --- | --- |
| `lib/drivers/` | `backend/app/drivers/` | Accès matériel brut (réel sur ESP32-S3, simulé en mémoire côté backend) |
| `lib/managers/` | `backend/app/managers/` | Règles métier locales (accès, éclairage, sécurité, retour utilisateur) |
| `lib/services/` | `backend/app/services/` | Orchestration, télémétrie et communication (MQTT vs REST/WebSocket) |
| `lib/ui/` (`ScreenUI`) | `frontend/` | Interface utilisateur et intégration des composants |

