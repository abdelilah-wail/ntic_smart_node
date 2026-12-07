#include "ScreenUI.h"
static const uint16_t BLACK = 0x0000, WHITE = 0xFFFF, GREEN = 0x07E0, RED = 0xF800,
                      ORANGE = 0xFD20, CYAN = 0x07FF, YELLOW = 0xFFE0, GREY = 0x7BEF;
void ScreenUI::showIdle(bool presence, bool dark, bool lightOn) {
  _d.clear(BLACK);
  _d.drawText(20, 20, "NTIC SmartNode", CYAN, 3);
  _d.drawText(20, 80, "Passez la carte...", WHITE, 2);
  _d.drawText(20, 130, presence ? "Presence : OUI" : "Presence : NON", WHITE, 2);
  _d.drawText(20, 160, dark ? "Lumiere  : SOMBRE" : "Lumiere  : CLAIRE", WHITE, 2);
  _d.drawText(20, 190, lightOn ? "Eclairage: ON" : "Eclairage: OFF", lightOn ? YELLOW : GREY, 2);
}
void ScreenUI::showGranted() {
  _d.clear(BLACK);
  _d.drawText(20, 80, "AUTORISE", GREEN, 4);
  _d.drawText(20, 150, "Porte deverrouillee", WHITE, 2);
}
void ScreenUI::showDenied() {
  _d.clear(BLACK);
  _d.drawText(20, 80, "REFUSE", RED, 4);
  _d.drawText(20, 150, "Acces non autorise", WHITE, 2);
}
void ScreenUI::showAlert() {
  _d.clear(BLACK);
  _d.drawText(20, 80, "ALERTE", ORANGE, 4);
  _d.drawText(20, 150, "Boitier force !", WHITE, 2);
}
