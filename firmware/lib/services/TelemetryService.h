#pragma once
#include "MqttService.h"
#include "LightingManager.h"
#include "config.h"
// Service de télémétrie : publie présence et luminosité périodiquement.
class TelemetryService {
public:
  TelemetryService(MqttService& mqtt, const LightingManager& lighting) : _mqtt(mqtt), _lighting(lighting) {}
  void update() {
    if (millis() - _last < TELEMETRY_PERIOD_MS) return;
    _last = millis();
    JsonDocument doc;
    doc["presence"] = _lighting.presence();
    doc["lumiere"]  = _lighting.lightLevel();
    doc["eclairage"] = _lighting.lightShouldBeOn();
    _mqtt.publishJson("telemetrie", doc);
  }
private:
  MqttService& _mqtt;
  const LightingManager& _lighting;
  unsigned long _last = 0;
};
