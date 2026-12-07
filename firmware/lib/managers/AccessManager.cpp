#include "AccessManager.h"
#include "config.h"
bool AccessManager::pollCardRead(String& cardId) {
  bool pressed = _card.isPressed();
  if (pressed && !_pressed) { _pressed = true; _pressStart = millis(); }
  else if (!pressed && _pressed) {
    _pressed = false;
    cardId = (millis() - _pressStart < LONG_PRESS_MS) ? "PROF01" : "INCONNUE";
    return true;
  }
  return false;
}
void AccessManager::grant() { _relay.on(); _closeAt = millis() + RELAY_OPEN_MS; }
void AccessManager::update() {
  if (_closeAt && millis() > _closeAt) { _relay.off(); _closeAt = 0; }
}
