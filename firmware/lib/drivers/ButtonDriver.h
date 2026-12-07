#pragma once
#include <Arduino.h>
// Driver d'un bouton / micro-interrupteur (résistance de rappel interne)
class ButtonDriver {
public:
  explicit ButtonDriver(uint8_t pin) : _pin(pin) {}
  void begin() { pinMode(_pin, INPUT_PULLUP); }
  bool isPressed() const { return digitalRead(_pin) == LOW; }
private:
  uint8_t _pin;
};
