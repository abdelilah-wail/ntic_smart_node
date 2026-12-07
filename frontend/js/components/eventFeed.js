import { clearChildren, el } from "/js/utils/dom.js";
import { formatTime, translateEventType } from "/js/utils/format.js";

function summarizeEvent(event) {
  const p = event.payload || {};
  switch (event.type) {
    case "access":
      return `Carte ${p.card_id ?? "?"} : ${p.granted ? "autorisée" : "refusée"}`;
    case "door":
      return p.door_open
        ? `Porte ouverte (${p.source === "remote" ? "à distance" : p.card_id || "carte"})`
        : "Porte refermée automatiquement";
    case "tamper":
      return p.tamper ? "Sabotage déclenché" : "Sabotage rétabli";
    case "state_changed":
      return `Lumière ${p.lighting_on ? "ON" : "OFF"} | Porte ${p.door_open ? "ouverte" : "fermée"}`;
    default:
      return JSON.stringify(p);
  }
}

export function mount(rootElement, store) {
  const listEl = el("ul", {
    className: "feed-list",
    attrs: { "aria-live": "polite" },
  });

  clearChildren(rootElement);
  rootElement.append(
    el("h2", { className: "card-title", attrs: { id: "feed-heading" }, text: "Flux d'événements WebSocket (15 derniers)" }),
    listEl
  );

  store.subscribe((state) => {
    clearChildren(listEl);
    if (!state.events.length) {
      listEl.append(el("li", { className: "status-label", text: "En attente d'événements en direct..." }));
      return;
    }

    for (const event of state.events) {
      listEl.append(
        el(
          "li",
          { className: "feed-item" },
          el("span", { className: "feed-time", text: formatTime(event.timestamp) }),
          el("span", { className: "badge badge--warn", text: translateEventType(event.type) }),
          el("span", { text: summarizeEvent(event) })
        )
      );
    }
  });
}
