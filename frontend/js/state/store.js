/**
 * Observable application store connecting API/WebSocket to UI components.
 */

import * as api from "/js/api/client.js";
import { createSocketClient } from "/js/api/socket.js";

const INITIAL_DEVICE_STATE = {
  presence: false,
  light_level: 1000,
  is_dark: false,
  lighting_on: false,
  door_open: false,
  tamper: false,
  led_color: "green",
  display_message: "NTIC SmartNode pret",
};

export function createStore() {
  let state = {
    device: { ...INITIAL_DEVICE_STATE },
    cards: [],
    accessLog: [],
    events: [],
    connectionStatus: "reconnecting",
    pending: false,
    toast: null,
  };

  const listeners = new Set();
  let pollTimer = null;
  let toastTimer = null;

  function notify() {
    for (const listener of listeners) {
      listener(state);
    }
  }

  function setState(patch) {
    state = { ...state, ...patch };
    notify();
  }

  function showToast(message, variant = "error") {
    if (toastTimer !== null) {
      window.clearTimeout(toastTimer);
    }
    setState({ toast: { message, variant, id: Date.now() } });
    toastTimer = window.setTimeout(() => {
      setState({ toast: null });
      toastTimer = null;
    }, 4500);
  }

  async function refreshAll() {
    const [device, cards, accessLog] = await Promise.all([
      api.getState(),
      api.getCards(),
      api.getAccessLog(20),
    ]);
    setState({ device, cards, accessLog });
  }

  async function refreshAccessLog() {
    try {
      const accessLog = await api.getAccessLog(20);
      setState({ accessLog });
    } catch (err) {
      showToast(err.message);
    }
  }

  function startFallbackPolling() {
    if (pollTimer !== null) {
      return;
    }
    pollTimer = window.setInterval(async () => {
      try {
        const device = await api.getState();
        setState({ device });
      } catch {
        setState({ connectionStatus: "offline" });
      }
    }, 5000);
  }

  function stopFallbackPolling() {
    if (pollTimer !== null) {
      window.clearInterval(pollTimer);
      pollTimer = null;
    }
  }

  function describeStateDiff(prev, next) {
    const changes = [];
    if (next.presence !== prev.presence) {
      changes.push(next.presence ? "Présence détectée" : "Présence terminée");
    }
    if (next.light_level !== prev.light_level) {
      changes.push(`Luminosité ${next.light_level} (${next.is_dark ? "obscurité" : "clair"})`);
    }
    if (next.lighting_on !== prev.lighting_on) {
      changes.push(next.lighting_on ? "Lampe allumée" : "Lampe éteinte");
    }
    return changes.join(" · ");
  }

  function handleWsEvent(event) {
    const patch = {};
    let eventToStore = event;

    if (event.type === "state_changed" && event.payload) {
      const nextDevice = { ...state.device, ...event.payload };
      const summary = describeStateDiff(state.device, nextDevice);
      patch.device = nextDevice;
      eventToStore = summary ? { ...event, summary } : null;
    }

    if (eventToStore) {
      patch.events = [eventToStore, ...state.events].slice(0, 15);
    }
    if (Object.keys(patch).length > 0) {
      setState(patch);
    }

    if (event.type === "access") {
      refreshAccessLog();
    }
  }

  const socket = createSocketClient({
    onEvent: handleWsEvent,
    onStatusChange: (status) => {
      setState({ connectionStatus: status });
      if (status === "connected") {
        stopFallbackPolling();
        refreshAll().catch(() => {});
      } else {
        startFallbackPolling();
      }
    },
  });

  async function runAction(fn) {
    setState({ pending: true });
    try {
      return await fn();
    } catch (err) {
      showToast(err.message || "Erreur réseau");
      throw err;
    } finally {
      setState({ pending: false });
    }
  }

  return {
    getState: () => state,
    subscribe(listener) {
      listeners.add(listener);
      listener(state);
      return () => listeners.delete(listener);
    },
    async init() {
      try {
        await refreshAll();
      } catch (err) {
        showToast(err.message || "Impossible de joindre le serveur.");
      }
      socket.connect();
    },
    simulatePresence(value) {
      return runAction(async () => {
        const device = await api.simulatePresence(value);
        setState({ device });
      });
    },
    simulateLight(level) {
      return runAction(async () => {
        const device = await api.simulateLight(level);
        setState({ device });
      });
    },
    simulateCard(cardId) {
      return runAction(async () => {
        const result = await api.simulateCard(cardId);
        await refreshAccessLog();
        return result;
      });
    },
    simulateTamper(value) {
      return runAction(async () => {
        const device = await api.simulateTamper(value);
        setState({ device });
      });
    },
    openDoorRemote() {
      return runAction(() => api.openDoorRemote());
    },
    addCard(cardId) {
      return runAction(async () => {
        await api.addCard(cardId);
        const cards = await api.getCards();
        setState({ cards });
      });
    },
    deleteCard(cardId) {
      return runAction(async () => {
        await api.deleteCard(cardId);
        const cards = await api.getCards();
        setState({ cards });
      });
    },
    showToast,
  };
}
