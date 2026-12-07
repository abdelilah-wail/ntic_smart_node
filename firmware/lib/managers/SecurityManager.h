#pragma once
#include "ButtonDriver.h"
// Manager de sécurité : surveille le micro-interrupteur anti-arrachement.
class SecurityManager {
public:
  explicit SecurityManager(ButtonDriver& tamper) : _tamper(tamper) {}
  void update() {
    bool now = _tamper.isPressed();
    _changed = (now != _tampered);
    _tampered = now;
  }
  bool tampered() const { return _tampered; }
  bool hasChanged() const { return _changed; }   // vrai un seul tour après un changement
private:
  ButtonDriver& _tamper;
  bool _tampered = false, _changed = false;
};
