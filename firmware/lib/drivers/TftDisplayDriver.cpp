#include "TftDisplayDriver.h"
void TftDisplayDriver::begin() {
  SPI.begin(_sck, _miso, _mosi, _cs);
  _tft.begin();
  _tft.setRotation(1);
  clear();
}
void TftDisplayDriver::clear(uint16_t color) { _tft.fillScreen(color); }
void TftDisplayDriver::drawText(int x, int y, const char* text, uint16_t color, uint8_t size) {
  _tft.setTextColor(color);
  _tft.setTextSize(size);
  _tft.setCursor(x, y);
  _tft.print(text);
}
