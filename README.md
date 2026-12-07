# NTIC SmartNode (TP5a)

Objet connecté simulé combinant le contrôle d'accès par badge (serrure motorisée et journalisation) et l'éclairage intelligent (détection de présence PIR et seuil d'obscurité LDR), accompagné d'une interface web temps réel.

## Architecture

Le projet est organisé en deux couches strictes : **Frontend** (`components -> store -> api`, interaction utilisateur et intégration des composants) et **Backend** (`api -> services -> managers -> drivers`, les `repositories` étant utilisés uniquement par `services`). Une couche inférieure n'importe jamais une couche supérieure.

Voir les schémas détaillés dans [docs/architecture/TP5a_NTIC_SmartNode_Architecture.pdf](docs/architecture/TP5a_NTIC_SmartNode_Architecture.pdf).

## Arborescence

```text
ntic_smart_node/
├── README.md
├── backend/
│   ├── app/
│   │   ├── api/                 # Routes REST (/api/*) et WebSocket (/ws)
│   │   ├── drivers/             # Interfaces matérielles (base.py) et simulateurs (simulated.py)
│   │   ├── managers/            # Règles métier (accès, éclairage, sécurité, retour utilisateur)
│   │   ├── repositories/        # Persistance SQLite (cartes autorisées et journal d'accès)
│   │   ├── services/            # Orchestration, télémétrie et bus d'événements
│   │   ├── config.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── tests/                   # Tests unitaires et d'intégration (pytest)
│   ├── requirements.txt
│   └── README.md
├── docs/
│   ├── API.md                   # Contrat REST et WebSocket vérifié
│   ├── architecture/            # Diagrammes PDF A4 (3 pages) et PNG associés
│   └── screenshots/             # Captures d'écran desktop et mobile (360 px)
├── firmware/                    # Code embarqué ESP32-S3 (PlatformIO / Arduino)
└── frontend/
    ├── css/                     # Variables de thème clair/sombre, grille et composants
    ├── js/
    │   ├── api/                 # Client REST fetch et client WebSocket auto-reconnect
    │   ├── components/          # 8 composants UI autonomes
    │   ├── state/               # Store observable (WebSocket + polling 5 s)
    │   └── utils/               # Utilitaires DOM sécurisés et formatage
    ├── index.html
    └── README.md
```

## Lancer le projet

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload
```

Ouvrir ensuite `http://127.0.0.1:8000/` dans un navigateur.

## Relation avec le firmware

Dans cette version, le backend fonctionne avec des **drivers simulés en mémoire** (implémentation logicielle des interfaces matérielles définies dans `backend/app/drivers/base.py`). Le dossier `firmware/` contient l'implémentation matérielle de la même architecture en couches pour l'ESP32-S3 (`drivers`, `managers`, `services`, `ui`) et publie ses messages via MQTT. La connexion entre les deux (ajout d'un driver ou d'une passerelle MQTT côté backend) constitue une évolution future planifiée et **n'est pas implémentée dans cette version**.

| Couche Firmware (`firmware/`) | Équivalent Backend / Frontend | Rôle |
| --- | --- | --- |
| `lib/drivers/` | `backend/app/drivers/` | Accès matériel brut (réel sur ESP32-S3, simulé en mémoire côté backend) |
| `lib/managers/` | `backend/app/managers/` | Règles métier locales (accès, éclairage, sécurité, retour utilisateur) |
| `lib/services/` | `backend/app/services/` | Orchestration, télémétrie et communication (MQTT vs REST/WebSocket) |
| `lib/ui/` (`ScreenUI`) | `frontend/` | Interface utilisateur et intégration des composants |

## Captures d'écran

![État initial au repos](docs/screenshots/01_dashboard_idle.png)
*Tableau de bord au repos : WebSocket connecté, porte fermée et voyant vert.*

![Accès autorisé PROF01](docs/screenshots/02_access_granted.png)
*Badge `PROF01` accepté : porte ouverte pendant 3 s, message `AUTORISE : PROF01`, journal et flux mis à jour en direct.*

![Accès refusé INCONNUE](docs/screenshots/03_access_denied.png)
*Badge `INCONNUE` refusé : porte fermée, voyant rouge et message `REFUSE : INCONNUE`.*

![Éclairage intelligent allumé](docs/screenshots/04_lighting_on.png)
*Éclairage automatique actif : présence détectée et luminosité à `3500` (obscurité).*

![Alarme anti-arrachement](docs/screenshots/05_tamper_alarm.png)
*Déclenchement du contact anti-arrachement : bannière d'alerte et message `ALERTE : boitier force`.*

![Vue mobile 360 px](docs/screenshots/06_mobile_view.png)
*Affichage responsive sur mobile (`360 px` de large) sans débordement horizontal.*

## Tests

Depuis le dossier `backend/` (avec l'environnement virtuel activé) :

```bash
pytest -q
```

La suite exécute **17 tests** couvrant les drivers simulés, les managers (`AccessManager`, `LightingManager`, `SecurityManager`, `FeedbackManager`), `AccessService` avec SQLite en mémoire, ainsi que les routes REST et le flux WebSocket `/ws` via `TestClient`.
