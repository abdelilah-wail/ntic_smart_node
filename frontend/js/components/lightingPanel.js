import { clearChildren, el } from "/js/utils/dom.js";

export function mount(rootElement, store) {
  store.subscribe((state) => {
    const { presence, light_level, is_dark, lighting_on } = state.device;

    clearChildren(rootElement);
    rootElement.append(
      el("h2", { className: "card-title", attrs: { id: "lighting-heading" }, text: "Éclairage intelligent" }),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Présence (PIR)" }),
        el("span", {
          className: presence ? "badge badge--ok" : "badge badge--warn",
          text: presence ? "Détectée" : "Aucune",
        })
      ),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Niveau lumineux (LDR)" }),
        el("span", { className: "status-value", text: `${light_level} / 4095` })
      ),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Obscurité" }),
        el("span", { className: "status-value", text: is_dark ? "Oui" : "Non" })
      ),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Lampe" }),
        el("span", {
          className: lighting_on ? "badge badge--ok" : "badge badge--warn",
          text: lighting_on ? "ALLUMÉE" : "ÉTEINTE",
        })
      )
    );
  });
}
