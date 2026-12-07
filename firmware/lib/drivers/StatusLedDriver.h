#pragma once
#include <Adafruit_NeoPixel.h>
// Driver de la LED RGB NeoPixel (voyant d'état)
class StatusLedDriver {
public:
  explicit StatusLedDriver(uint8_t pin) : _px(1, pin, NEO_GRB + NEO_KHZ800) {}
  void begin();
  void setColor(uint8_t r, uint8_t g, uint8_t b);
private:
  Adafruit_NeoPixel _px;
};
