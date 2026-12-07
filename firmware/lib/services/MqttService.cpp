#include "MqttService.h"
void MqttService::begin(const char* host, int port, const char* baseTopic) {
  _base = baseTopic;
  _mqtt.setServer(host, port);
  _mqtt.setCallback([this](char* t, byte* p, unsigned int l) { handleMessage(t, p, l); });
}
void MqttService::reconnect() {
  if (millis() - _lastTry < 2000) return;       // non bloquant : une tentative toutes les 2 s
  _lastTry = millis();
  String id = "smartnode-" + String((uint32_t)ESP.getEfuseMac(), HEX);
  String status = _base + "/status";
  // Last Will : le broker publie "offline" si l'objet disparaît
  if (_mqtt.connect(id.c_str(), nullptr, nullptr, status.c_str(), 1, true, "offline")) {
    _mqtt.publish(status.c_str(), "online", true);
    _mqtt.subscribe((_base + "/cmd").c_str());
  }
}
void MqttService::loop() {
  if (WiFi.status() != WL_CONNECTED) return;
  if (!_mqtt.connected()) reconnect();
  _mqtt.loop();
}
void MqttService::publishJson(const char* subTopic, JsonDocument& doc) {
  if (!_mqtt.connected()) return;
  char buf[160];
  serializeJson(doc, buf, sizeof(buf));
  _mqtt.publish((_base + "/" + subTopic).c_str(), buf);
}
void MqttService::handleMessage(char*, byte* payload, unsigned int len) {
  String msg;
  for (unsigned int i = 0; i < len; i++) msg += (char)payload[i];
  if (_handler) _handler(msg);
}
