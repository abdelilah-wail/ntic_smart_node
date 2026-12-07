import { createStore } from "/js/state/store.js";
import { clearChildren, el } from "/js/utils/dom.js";
import { mount as mountStatusBar } from "/js/components/statusBar.js";
import { mount as mountDoorPanel } from "/js/components/doorPanel.js";
import { mount as mountLightingPanel } from "/js/components/lightingPanel.js";
import { mount as mountSecurityPanel } from "/js/components/securityPanel.js";
import { mount as mountHardwareSimulator } from "/js/components/hardwareSimulator.js";
import { mount as mountCardsManager } from "/js/components/cardsManager.js";
import { mount as mountAccessLog } from "/js/components/accessLog.js";
import { mount as mountEventFeed } from "/js/components/eventFeed.js";

const store = createStore();

mountStatusBar(document.getElementById("status-bar"), store);
mountDoorPanel(document.getElementById("door-panel"), store);
mountLightingPanel(document.getElementById("lighting-panel"), store);
mountSecurityPanel(document.getElementById("security-panel"), store);
mountHardwareSimulator(document.getElementById("hardware-simulator"), store);
mountCardsManager(document.getElementById("cards-manager"), store);
mountAccessLog(document.getElementById("access-log"), store);
mountEventFeed(document.getElementById("event-feed"), store);

const toastRegion = document.getElementById("toast-region");
store.subscribe((state) => {
  clearChildren(toastRegion);
  if (state.toast) {
    toastRegion.append(
      el("div", {
        className: state.toast.variant === "error" ? "toast toast--error" : "toast",
        attrs: { role: "status" },
        text: state.toast.message,
      })
    );
  }
});

store.init();
