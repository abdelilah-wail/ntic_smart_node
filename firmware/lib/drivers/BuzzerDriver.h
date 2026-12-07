#pragma once
#include <Arduino.h>
// Driver du buzzer piézo (non bloquant)
class BuzzerDriver {
public:
  explicit BuzzerDriver(uint8_t pin) : _pin(pin) {}
  void begin() { pinMode(_pin, OUTPUT); }
  void beep(unsigned int freq, unsigned long ms) { tone(_pin, freq, ms); }
private:
  uint8_t _pin;
};
