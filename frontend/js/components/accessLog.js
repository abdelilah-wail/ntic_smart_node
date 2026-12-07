import { clearChildren, el } from "/js/utils/dom.js";
import { formatTime } from "/js/utils/format.js";

export function mount(rootElement, store) {
  store.subscribe((state) => {
    clearChildren(rootElement);
    rootElement.append(
      el("h2", { className: "card-title", attrs: { id: "log-heading" }, text: "Journal d'accès (20 derniers)" })
    );

    if (!state.accessLog.length) {
      rootElement.append(el("p", { className: "status-label", text: "Aucun passage enregistré." }));
      return;
    }

    const tbody = el("tbody");
    for (const entry of state.accessLog) {
      tbody.append(
        el(
          "tr",
          {},
          el("td", { text: formatTime(entry.timestamp) }),
          el("td", { text: entry.card_id }),
          el(
            "td",
            {},
            el("span", {
              className: entry.granted ? "badge badge--ok" : "badge badge--err",
              text: entry.granted ? "Autorisé" : "Refusé",
            })
          )
        )
      );
    }

    rootElement.append(
      el(
        "div",
        { className: "table-wrap" },
        el(
          "table",
          { className: "data-table" },
          el(
            "thead",
            {},
            el(
              "tr",
              {},
              el("th", { text: "Heure" }),
              el("th", { text: "Carte" }),
              el("th", { text: "Résultat" })
            )
          ),
          tbody
        )
      )
    );
  });
}
