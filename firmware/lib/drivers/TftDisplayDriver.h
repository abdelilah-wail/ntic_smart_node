#pragma once
#include <SPI.h>
#include <Adafruit_GFX.h>
#include <Adafruit_ILI9341.h>
// Driver de l'écran TFT ILI9341 (bus SPI). Aucune logique métier ici.
class TftDisplayDriver {
public:
  TftDisplayDriver(uint8_t cs, uint8_t dc, uint8_t rst, uint8_t sck, uint8_t miso, uint8_t mosi)
    : _tft(cs, dc, rst), _cs(cs), _sck(sck), _miso(miso), _mosi(mosi) {}
  void begin();
  void clear(uint16_t color = 0x0000);
  void drawText(int x, int y, const char* text, uint16_t color, uint8_t size);
private:
  Adafruit_ILI9341 _tft;
  uint8_t _cs, _sck, _miso, _mosi;
};
