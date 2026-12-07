#pragma once
#include "TftDisplayDriver.h"
// Interface utilisateur sur écran : choisit quoi afficher, délègue le dessin au driver.
class ScreenUI {
public:
  explicit ScreenUI(TftDisplayDriver& display) : _d(display) {}
  void showIdle(bool presence, bool dark, bool lightOn);
  void showGranted();
  void showDenied();
  void showAlert();
private:
  TftDisplayDriver& _d;
};
