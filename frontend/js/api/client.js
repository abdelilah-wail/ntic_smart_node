/**
 * REST API client for NTIC SmartNode.
 * Never touches the DOM.
 */

async function request(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });

  if (!response.ok) {
    let detail = `Erreur HTTP ${response.status}`;
    try {
      const body = await response.json();
      if (body && body.detail) {
        detail = String(body.detail);
      }
    } catch {
      // Keep generic HTTP error when body is not JSON.
    }
    throw new Error(detail);
  }

  if (response.status === 204) {
    return null;
  }
  return response.json();
}

export function getHealth() {
  return request("/api/health");
}

export function getState() {
  return request("/api/state");
}

export function simulatePresence(value) {
  return request("/api/simulate/presence", {
    method: "POST",
    body: JSON.stringify({ value: Boolean(value) }),
  });
}

export function simulateLight(level) {
  return request("/api/simulate/light", {
    method: "POST",
    body: JSON.stringify({ level: Number(level) }),
  });
}

export function simulateCard(cardId) {
  return request("/api/simulate/card", {
    method: "POST",
    body: JSON.stringify({ card_id: String(cardId) }),
  });
}

export function simulateTamper(value) {
  return request("/api/simulate/tamper", {
    method: "POST",
    body: JSON.stringify({ value: Boolean(value) }),
  });
}

export function openDoorRemote() {
  return request("/api/door/open", { method: "POST" });
}

export function getAccessLog(limit = 20) {
  return request(`/api/access-log?limit=${encodeURIComponent(limit)}`);
}

export function getCards() {
  return request("/api/cards");
}

export function addCard(cardId) {
  return request("/api/cards", {
    method: "POST",
    body: JSON.stringify({ card_id: String(cardId) }),
  });
}

export function deleteCard(cardId) {
  return request(`/api/cards/${encodeURIComponent(cardId)}`, {
    method: "DELETE",
  });
}
