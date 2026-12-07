# NTIC SmartNode — Backend

Backend FastAPI de l'objet connecté NTIC SmartNode (contrôle d'accès et éclairage intelligent).

## Installation et exécution (depuis `backend/`)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Exécuter les tests (depuis `backend/`)

```bash
pytest -q
```

## Architecture et règle de dépendance

Règle de dépendance : **`api -> services -> managers -> drivers`** ; **`repositories`** est utilisé uniquement par **`services`**. Une couche inférieure n'importe jamais une couche supérieure.

- **Drivers (`app/drivers/`)** : interfaces matérielles abstraites (`base.py`) et implémentations simulées en mémoire (`simulated.py`) exposant uniquement `read()` et `write()`, sans logique métier.
- **Managers (`app/managers/`)** : règles métier pures (`AccessManager`, `LightingManager`, `SecurityManager`, `FeedbackManager`) dépendant exclusivement des drivers.
- **Repositories (`app/repositories/`)** : persistance SQLite (`SqliteRepository`) pour les cartes autorisées et le journal d'accès.
- **Services (`app/services/`)** : orchestration (`DeviceService`, incluant la fermeture auto de la porte et le retour à l'état de repos après 3 s), registre des cartes et logs (`AccessService`), instantané d'état (`TelemetryService`) et bus pub/sub WebSocket (`EventBus`).
- **API (`app/api/`)** : endpoints REST (`routes.py`) et flux WebSocket (`ws.py`), assemblés dans `app/main.py`.
