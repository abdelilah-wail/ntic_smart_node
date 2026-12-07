#pragma once
#include <Arduino.h>
#include "ButtonDriver.h"
#include "RelayDriver.h"
// Manager du contrôle d'accès : lecture de carte et commande de la serrure.
class AccessManager {
public:
  AccessManager(ButtonDriver& card, RelayDriver& relay) : _card(card), _relay(relay) {}
  // Retourne true quand une carte vient d'être présentée (appui court = PROF01, long = INCONNUE).
  bool pollCardRead(String& cardId);
  void grant();     // ouvre la serrure RELAY_OPEN_MS
  void update();    // à appeler à chaque tour de loop() : referme la serrure
private:
  ButtonDriver& _card;
  RelayDriver&  _relay;
  bool _pressed = false;
  unsigned long _pressStart = 0, _closeAt = 0;
};
