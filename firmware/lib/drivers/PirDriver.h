#pragma once
#include <Arduino.h>
// Driver du capteur de mouvement PIR (HC-SR501)
class PirDriver {
public:
  explicit PirDriver(uint8_t pin) : _pin(pin) {}
  void begin() { pinMode(_pin, INPUT); }
  bool motionDetected() const { return digitalRead(_pin) == HIGH; }
private:
  uint8_t _pin;
};
