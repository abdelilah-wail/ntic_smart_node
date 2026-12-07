# NTIC SmartNode – API Reference

Base URL: `http://127.0.0.1:8000`

## REST Endpoints

### `GET /api/health`
Health check.

**Response `200 OK`**
```json
{"status": "ok"}
```

### `GET /api/state`
Returns the current simulated device state snapshot.

**Response `200 OK`**
```json
{
  "presence": false,
  "light_level": 1000,
  "is_dark": false,
  "lighting_on": false,
  "door_open": false,
  "tamper": false,
  "led_color": "green",
  "display_message": "NTIC SmartNode pret"
}
```

### `POST /api/simulate/presence`
Simulate PIR motion/presence sensor.

**Request**
```json
{"value": true}
```

**Response `200 OK`**: Updated `DeviceState` JSON.

### `POST /api/simulate/light`
Simulate LDR ambient light level (`0` = very bright, `4095` = very dark; default dark threshold `2000`).

**Request**
```json
{"level": 3500}
```

**Response `200 OK`**: Updated `DeviceState` JSON.

### `POST /api/simulate/card`
Simulate an NFC/RFID card scan. The display message and status LED automatically return to the idle state (`"NTIC SmartNode pret"`, `"green"`) after `3.0` s (unless a tamper alarm is active).

**Request**
```json
{"card_id": "PROF01"}
```

**Response `200 OK`**
```json
{
  "card_id": "PROF01",
  "granted": true,
  "door_open": true,
  "led_color": "green",
  "display_message": "AUTORISE : PROF01"
}
```

### `POST /api/simulate/tamper`
Simulate tamper switch state.

**Request**
```json
{"value": true}
```

**Response `200 OK`**: Updated `DeviceState` JSON.

### `POST /api/door/open`
Remotely open the door relay for the configured duration (`3.0` s by default, auto-closing via `asyncio` task).

**Response `200 OK`**
```json
{"door_open": true, "duration_s": 3.0}
```

### `GET /api/access-log?limit=20`
List recent access attempts, newest first (`limit` between `1` and `500`, default `20`).

**Response `200 OK`**
```json
[
  {
    "timestamp": "2026-12-07T00:23:29.773200+00:00",
    "card_id": "PROF01",
    "granted": true
  }
]
```

### `GET /api/cards`
List all authorised cards.

**Response `200 OK`**
```json
[
  {
    "card_id": "PROF01",
    "created_at": "2026-12-07T00:23:25.123456+00:00"
  }
]
```

### `POST /api/cards`
Register a new authorised card.

**Request**
```json
{"card_id": "BADGE42"}
```

**Response `201 Created`**
```json
{
  "card_id": "BADGE42",
  "created_at": "2026-12-07T00:24:00.000000+00:00"
}
```

### `DELETE /api/cards/{card_id}`
Remove an authorised card.

**Response `200 OK`**
```json
{"deleted": true, "card_id": "BADGE42"}
```
**Response `404 Not Found`** when `card_id` does not exist.

---

## WebSocket Endpoint

### `WS /ws`
Streams real-time JSON events `{ "type": string, "payload": object, "timestamp": string }` (ISO-8601 UTC).

#### 1. `state_changed`
Emitted after any sensor simulation, card scan, tamper change, remote door open, or automatic door close.
```json
{
  "type": "state_changed",
  "payload": {
    "presence": true,
    "light_level": 3500,
    "is_dark": true,
    "lighting_on": true,
    "door_open": false,
    "tamper": false,
    "led_color": "green",
    "display_message": "NTIC SmartNode pret"
  },
  "timestamp": "2026-12-07T00:23:29.768525+00:00"
}
```

#### 2. `access`
Emitted on `POST /api/simulate/card`.
```json
{
  "type": "access",
  "payload": {
    "card_id": "PROF01",
    "granted": true
  },
  "timestamp": "2026-12-07T00:23:29.773246+00:00"
}
```

#### 3. `door`
Emitted when the door opens (`source`: `"card"` or `"remote"`) or auto-closes (`source`: `"auto_close"`).
```json
{
  "type": "door",
  "payload": {
    "door_open": true,
    "source": "card",
    "card_id": "PROF01"
  },
  "timestamp": "2026-12-07T00:23:29.773195+00:00"
}
```

#### 4. `tamper`
Emitted on `POST /api/simulate/tamper`.
```json
{
  "type": "tamper",
  "payload": {
    "tamper": true
  },
  "timestamp": "2026-12-07T00:23:29.776358+00:00"
}
```
