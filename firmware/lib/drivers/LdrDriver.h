#pragma once
#include <Arduino.h>
// Driver du module photorésistance (sortie analogique AO)
class LdrDriver {
public:
  explicit LdrDriver(uint8_t pin) : _pin(pin) {}
  void begin() { pinMode(_pin, INPUT); }
  int readRaw() const { return analogRead(_pin); }          // 0..4095
  bool isDark(int threshold, bool darkIsHigh) const {
    int v = readRaw();
    return darkIsHigh ? (v > threshold) : (v < threshold);
  }
private:
  uint8_t _pin;
};
