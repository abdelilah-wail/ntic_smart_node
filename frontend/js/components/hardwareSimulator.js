import { clearChildren, el } from "/js/utils/dom.js";
import { validateCardId } from "/js/utils/format.js";

export function mount(rootElement, store) {
  const presenceBtn = el("button", {
    className: "btn btn--secondary",
    attrs: { type: "button", id: "sim-presence-btn", "aria-pressed": "false" },
    text: "Présence : Inactive",
    onClick: () => {
      const current = store.getState().device.presence;
      store.simulatePresence(!current).catch(() => {});
    },
  });

  const lightValueLabel = el("span", { className: "status-value", text: "1000" });
  const lightSlider = el("input", {
    attrs: {
      id: "sim-light-slider",
      type: "range",
      min: "0",
      max: "4095",
      step: "50",
      value: "1000",
    },
  });
  lightSlider.addEventListener("change", () => {
    store.simulateLight(Number(lightSlider.value)).catch(() => {});
  });
  lightSlider.addEventListener("input", () => {
    lightValueLabel.textContent = lightSlider.value;
  });

  const cardInput = el("input", {
    className: "input-text",
    attrs: {
      id: "sim-card-input",
      type: "text",
      placeholder: "Ex. PROF01",
      maxlength: "32",
      autocomplete: "off",
    },
  });
  const cardError = el("p", { className: "field-error", attrs: { role: "alert" } });
  const scanBtn = el("button", {
    className: "btn btn--teal",
    text: "Présenter la carte",
    attrs: { type: "submit" },
  });
  const quickProfBtn = el("button", {
    className: "btn btn--secondary",
    text: "PROF01",
    attrs: { type: "button" },
    onClick: () => store.simulateCard("PROF01").catch(() => {}),
  });
  const quickUnknownBtn = el("button", {
    className: "btn btn--secondary",
    text: "INCONNUE",
    attrs: { type: "button" },
    onClick: () => store.simulateCard("INCONNUE").catch(() => {}),
  });

  const cardForm = el(
    "form",
    { className: "form-row" },
    el(
      "div",
      { className: "field" },
      el("label", { attrs: { for: "sim-card-input" }, text: "Lecteur NFC simulé" }),
      cardInput
    ),
    scanBtn
  );
  cardForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const check = validateCardId(cardInput.value);
    if (!check.valid) {
      cardError.textContent = check.error;
      cardInput.setAttribute("aria-invalid", "true");
      return;
    }
    cardError.textContent = "";
    cardInput.removeAttribute("aria-invalid");
    store.simulateCard(check.value).catch(() => {});
  });

  const tamperBtn = el("button", {
    className: "btn btn--secondary",
    attrs: { type: "button", id: "sim-tamper-btn", "aria-pressed": "false" },
    text: "Arrachement : Inactif",
    onClick: () => {
      const current = store.getState().device.tamper;
      store.simulateTamper(!current).catch(() => {});
    },
  });

  clearChildren(rootElement);
  rootElement.append(
    el("h2", { className: "card-title", attrs: { id: "simulator-heading" }, text: "Simulateur matériel" }),
    el(
      "div",
      { className: "sim-grid" },
      el(
        "div",
        { className: "sim-block" },
        el("label", { attrs: { for: "sim-presence-btn" }, text: "Capteur PIR" }),
        presenceBtn
      ),
      el(
        "div",
        { className: "sim-block" },
        el(
          "label",
          { attrs: { for: "sim-light-slider" }, text: "Luminosité LDR (0 = très lumineux, 4095 = très sombre)" },
        ),
        lightSlider,
        el("div", { className: "status-row" }, el("span", { className: "status-label", text: "Valeur ADC" }), lightValueLabel)
      ),
      el(
        "div",
        { className: "sim-block" },
        cardForm,
        cardError,
        el("div", { className: "form-row" }, quickProfBtn, quickUnknownBtn)
      ),
      el(
        "div",
        { className: "sim-block" },
        el("label", { attrs: { for: "sim-tamper-btn" }, text: "Contact anti-arrachement" }),
        tamperBtn
      )
    )
  );

  store.subscribe((state) => {
    const { presence, light_level, tamper } = state.device;
    const disabled = state.pending;

    presenceBtn.disabled = disabled;
    presenceBtn.setAttribute("aria-pressed", String(presence));
    presenceBtn.textContent = presence ? "Présence : Active" : "Présence : Inactive";
    presenceBtn.className = presence ? "btn btn--teal" : "btn btn--secondary";

    lightSlider.disabled = disabled;
    lightSlider.value = String(light_level);
    lightValueLabel.textContent = String(light_level);

    scanBtn.disabled = disabled;
    quickProfBtn.disabled = disabled;
    quickUnknownBtn.disabled = disabled;

    tamperBtn.disabled = disabled;
    tamperBtn.setAttribute("aria-pressed", String(tamper));
    tamperBtn.textContent = tamper ? "Arrachement : ACTIF" : "Arrachement : Inactif";
    tamperBtn.className = tamper ? "btn btn--danger" : "btn btn--secondary";
  });
}
