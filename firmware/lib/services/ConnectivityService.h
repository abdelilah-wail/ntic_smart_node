#pragma once
#include <Arduino.h>
#include <WiFi.h>
// Service de connectivité Wi-Fi avec reconnexion automatique.
class ConnectivityService {
public:
  void begin(const char* ssid, const char* pass) {
    _ssid = ssid; _pass = pass;
    WiFi.mode(WIFI_STA);
    WiFi.begin(_ssid, _pass);
  }
  void loop() {
    if (WiFi.status() != WL_CONNECTED && millis() - _lastTry > 5000) {
      _lastTry = millis();
      WiFi.begin(_ssid, _pass);
    }
  }
  bool isConnected() const { return WiFi.status() == WL_CONNECTED; }
private:
  const char* _ssid = ""; const char* _pass = "";
  unsigned long _lastTry = 0;
};
