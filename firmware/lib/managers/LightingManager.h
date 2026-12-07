#pragma once
#include "PirDriver.h"
#include "LdrDriver.h"
// Manager de l'éclairage intelligent : éclairage ON si présence ET obscurité.
class LightingManager {
public:
  LightingManager(PirDriver& pir, LdrDriver& ldr) : _pir(pir), _ldr(ldr) {}
  void update();
  bool presence() const { return _presence; }
  bool dark() const { return _dark; }
  int  lightLevel() const { return _level; }
  bool lightShouldBeOn() const { return _presence && _dark; }
private:
  PirDriver& _pir;
  LdrDriver& _ldr;
  bool _presence = false, _dark = false;
  int _level = 0;
};
