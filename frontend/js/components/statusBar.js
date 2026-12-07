import { clearChildren, el } from "/js/utils/dom.js";

const STATUS_MAP = {
  connected: { label: "WebSocket connecté", className: "badge badge--ok" },
  reconnecting: { label: "Reconnexion (polling 5 s)", className: "badge badge--warn" },
  offline: { label: "Hors ligne (polling 5 s)", className: "badge badge--err" },
};

export function mount(rootElement, store) {
  store.subscribe((state) => {
    const info = STATUS_MAP[state.connectionStatus] || STATUS_MAP.offline;
    clearChildren(rootElement);
    rootElement.append(
      el(
        "div",
        { className: "header-inner" },
        el(
          "div",
          {},
          el("h1", { className: "site-title", text: "NTIC SmartNode" }),
          el("p", {
            className: "site-subtitle",
            text: "Contrôle d'accès et éclairage intelligent",
          })
        ),
        el("span", {
          className: info.className,
          text: info.label,
          attrs: { role: "status", "aria-live": "polite" },
        })
      )
    );
  });
}
