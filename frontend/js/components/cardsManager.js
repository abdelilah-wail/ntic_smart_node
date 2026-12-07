import { clearChildren, el } from "/js/utils/dom.js";
import { validateCardId } from "/js/utils/format.js";

export function mount(rootElement, store) {
  let confirmingCardId = null;

  const input = el("input", {
    className: "input-text",
    attrs: {
      id: "new-card-input",
      type: "text",
      placeholder: "Ex. BADGE-01",
      maxlength: "32",
      autocomplete: "off",
    },
  });
  const errorText = el("p", { className: "field-error", attrs: { role: "alert" } });
  const submitBtn = el("button", {
    className: "btn btn--teal",
    text: "Ajouter",
    attrs: { type: "submit" },
  });

  const form = el(
    "form",
    { className: "form-row" },
    el(
      "div",
      { className: "field" },
      el("label", { attrs: { for: "new-card-input" }, text: "Identifiant de carte" }),
      input
    ),
    submitBtn
  );

  const listEl = el("ul", { className: "cards-list" });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const check = validateCardId(input.value);
    if (!check.valid) {
      errorText.textContent = check.error;
      input.setAttribute("aria-invalid", "true");
      return;
    }
    errorText.textContent = "";
    input.removeAttribute("aria-invalid");
    try {
      await store.addCard(check.value);
      input.value = "";
    } catch {
      // Handled by store toast.
    }
  });

  clearChildren(rootElement);
  rootElement.append(
    el("h2", { className: "card-title", attrs: { id: "cards-heading" }, text: "Cartes autorisées" }),
    form,
    errorText,
    listEl
  );

  function renderList(state) {
    submitBtn.disabled = state.pending;
    clearChildren(listEl);

    if (!state.cards.length) {
      listEl.append(el("li", { className: "status-label", text: "Aucune carte enregistrée." }));
      return;
    }

    for (const card of state.cards) {
      const isConfirming = confirmingCardId === card.card_id;
      const actions = isConfirming
        ? el(
            "div",
            { className: "form-row" },
            el("button", {
              className: "btn btn--danger",
              text: "Confirmer",
              attrs: { type: "button", ...(state.pending ? { disabled: "" } : {}) },
              onClick: async () => {
                confirmingCardId = null;
                await store.deleteCard(card.card_id).catch(() => {});
              },
            }),
            el("button", {
              className: "btn btn--secondary",
              text: "Annuler",
              attrs: { type: "button" },
              onClick: () => {
                confirmingCardId = null;
                renderList(store.getState());
              },
            })
          )
        : el("button", {
            className: "btn btn--secondary",
            text: "Supprimer",
            attrs: {
              type: "button",
              "aria-label": `Supprimer la carte ${card.card_id}`,
              ...(state.pending ? { disabled: "" } : {}),
            },
            onClick: () => {
              confirmingCardId = card.card_id;
              renderList(store.getState());
            },
          });

      listEl.append(
        el(
          "li",
          { className: "cards-list__item" },
          el("span", { className: "status-value", text: card.card_id }),
          actions
        )
      );
    }
  }

  store.subscribe(renderList);
}
