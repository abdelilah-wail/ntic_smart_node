import { clearChildren, el } from "/js/utils/dom.js";

const LED_LABELS = {
  green: "Vert",
  red: "Rouge",
  blue: "Bleu",
};

export function mount(rootElement, store) {
  store.subscribe((state) => {
    const { door_open, led_color, display_message } = state.device;
    const ledLabel = LED_LABELS[led_color] || led_color;
    const dotClass =
      led_color === "red"
        ? "led-dot led-dot--red"
        : led_color === "blue"
          ? "led-dot led-dot--blue"
          : "led-dot led-dot--green";

    clearChildren(rootElement);
    rootElement.append(
      el("h2", { className: "card-title", attrs: { id: "door-heading" }, text: "Porte et affichage" }),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "État de la porte" }),
        el("span", {
          className: door_open ? "badge badge--ok" : "badge badge--warn",
          text: door_open ? "Ouverte" : "Fermée",
        })
      ),
      el(
        "div",
        { className: "status-row" },
        el("span", { className: "status-label", text: "Voyant LED" }),
        el(
          "span",
          { className: "led-indicator" },
          el("span", { className: dotClass, attrs: { "aria-hidden": "true" } }),
          el("span", { text: ledLabel })
        )
      ),
      el(
        "div",
        {},
        el("span", { className: "status-label", text: "Écran simulé" }),
        el("p", { className: "display-screen", text: display_message })
      ),
      el("button", {
        className: "btn btn--teal",
        text: "Ouvrir à distance",
        attrs: { type: "button", ...(state.pending ? { disabled: "" } : {}) },
        onClick: () => {
          store.openDoorRemote().catch(() => {});
        },
      })
    );
  });
}
