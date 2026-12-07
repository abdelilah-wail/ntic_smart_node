/**
 * WebSocket client with exponential backoff reconnection.
 * Never touches the DOM.
 */

export function createSocketClient({ onEvent, onStatusChange }) {
  let ws = null;
  let reconnectTimer = null;
  let closedByUser = false;
  let attempt = 0;

  function buildWsUrl() {
    const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";
    return `${protocol}//${window.location.host}/ws`;
  }

  function scheduleReconnect() {
    if (closedByUser || reconnectTimer !== null) {
      return;
    }
    const delayMs = Math.min(1000 * Math.pow(2, attempt), 10000);
    attempt += 1;
    onStatusChange("reconnecting");
    reconnectTimer = window.setTimeout(() => {
      reconnectTimer = null;
      connect();
    }, delayMs);
  }

  function connect() {
    if (closedByUser) {
      return;
    }
    try {
      ws = new WebSocket(buildWsUrl());
    } catch {
      scheduleReconnect();
      return;
    }

    ws.addEventListener("open", () => {
      attempt = 0;
      onStatusChange("connected");
    });

    ws.addEventListener("message", (event) => {
      try {
        const parsed = JSON.parse(event.data);
        onEvent(parsed);
      } catch {
        // Ignore malformed frames.
      }
    });

    ws.addEventListener("close", () => {
      ws = null;
      if (!closedByUser) {
        scheduleReconnect();
      } else {
        onStatusChange("offline");
      }
    });

    ws.addEventListener("error", () => {
      if (ws && ws.readyState === WebSocket.OPEN) {
        ws.close();
      }
    });
  }

  function disconnect() {
    closedByUser = true;
    if (reconnectTimer !== null) {
      window.clearTimeout(reconnectTimer);
      reconnectTimer = null;
    }
    if (ws) {
      ws.close();
      ws = null;
    }
    onStatusChange("offline");
  }

  return { connect, disconnect };
}
