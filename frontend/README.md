# NTIC SmartNode — Frontend

Tableau de bord web (HTML / CSS / JavaScript ES modules) sans framework ni outil de build, servi directement par le backend FastAPI sur `http://127.0.0.1:8000/`.

## Architecture des couches

Règle de dépendance : **`components -> store -> api`**. Les composants n'appellent jamais `fetch` directement ; la couche `api` ne manipule jamais le DOM.

- **`js/api/`** :
  - `client.js` : wrapper `fetch` (une fonction par endpoint REST).
  - `socket.js` : client WebSocket (`/ws`) avec reconnexion automatique (backoff exponentiel).
- **`js/state/store.js`** : store observable centralisant l'état, les actions API, la synchronisation WebSocket et le polling de secours toutes les 5 s.
- **`js/components/`** : composants UI autonomes exposant `mount(rootElement, store)` (`statusBar`, `doorPanel`, `lightingPanel`, `securityPanel`, `accessLog`, `cardsManager`, `hardwareSimulator`, `eventFeed`).
- **`js/utils/`** : construction DOM sécurisée (`dom.js`, sans `innerHTML`) et formatage/validation (`format.js`).
- **`css/`** : variables de thème clair/sombre (`variables.css`), grille responsive (`layout.css`), styles des composants (`components.css`).

## Lancer

Démarrer le backend depuis `backend/` (qui sert automatiquement `../frontend` sur `/`) :

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

Ouvrir ensuite `http://127.0.0.1:8000/` dans un navigateur.
