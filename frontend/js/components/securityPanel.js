import { clearChildren, el } from "/js/utils/dom.js";

export function mount(rootElement, store) {
  store.subscribe((state) => {
    const { tamper } = state.device;

    clearChildren(rootElement);
    rootElement.append(
      el("h2", { className: "card-title", attrs: { id: "security-heading" }, text: "Sécurité anti-arrachement" }),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Capteur anti-arrachement" }),
        el("span", {
          className: tamper ? "badge badge--err" : "badge badge--ok",
          text: tamper ? "ALERTE" : "Normal",
        })
      ),
      tamper
        ? el("p", {
            className: "alarm-banner",
            attrs: { role: "alert" },
            text: "Alarme active : tentative d'arrachement détectée.",
          })
        : el("p", {
            className: "status-label",
            text: "Boîtier intact, aucune alarme active.",
          })
    );
  });
}
