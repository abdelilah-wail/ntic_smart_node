#pragma once
#include <Arduino.h>
// Driver du module relais (serrure). Inverser on()/off() si le module est actif à LOW.
class RelayDriver {
public:
  explicit RelayDriver(uint8_t pin) : _pin(pin) {}
  void begin() { pinMode(_pin, OUTPUT); off(); }
  void on()  { digitalWrite(_pin, HIGH); _on = true; }
  void off() { digitalWrite(_pin, LOW);  _on = false; }
  bool isOn() const { return _on; }
private:
  uint8_t _pin;
  bool _on = false;
};
