#include "StatusLedDriver.h"
void StatusLedDriver::begin() { _px.begin(); setColor(0, 0, 0); }
void StatusLedDriver::setColor(uint8_t r, uint8_t g, uint8_t b) {
  _px.setPixelColor(0, _px.Color(r, g, b));
  _px.show();
}
