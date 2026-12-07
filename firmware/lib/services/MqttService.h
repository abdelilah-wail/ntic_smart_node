#pragma once
#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <functional>
// Service de messagerie MQTT : publication JSON et réception des commandes.
class MqttService {
public:
  using CommandHandler = std::function<void(const String&)>;
  MqttService() : _mqtt(_net) {}
  void begin(const char* host, int port, const char* baseTopic);
  void loop();
  bool connected() { return _mqtt.connected(); }
  void publishJson(const char* subTopic, JsonDocument& doc);
  void onCommand(CommandHandler h) { _handler = h; }
private:
  void reconnect();
  void handleMessage(char* topic, byte* payload, unsigned int len);
  WiFiClient _net;
  PubSubClient _mqtt;
  String _base;
  CommandHandler _handler;
  unsigned long _lastTry = 0;
};
