// NTIC SmartNode - TP5a : point d'entrée. Assemble drivers -> managers -> services -> UI.
#include <Arduino.h>
#include "config.h"
// Drivers
#include "PirDriver.h"
#include "LdrDriver.h"
#include "ButtonDriver.h"
#include "RelayDriver.h"
#include "BuzzerDriver.h"
#include "StatusLedDriver.h"
#include "TftDisplayDriver.h"
// Managers
#include "AccessManager.h"
#include "LightingManager.h"
#include "SecurityManager.h"
#include "FeedbackManager.h"
// Services
#include "ConnectivityService.h"
#include "MqttService.h"
#include "TelemetryService.h"
// UI
#include "ScreenUI.h"

// --- Drivers ---
PirDriver pir(PIN_PIR);
LdrDriver ldr(PIN_LDR);
ButtonDriver cardButton(PIN_CARD), tamperButton(PIN_TAMPER);
RelayDriver relay(PIN_RELAY);
BuzzerDriver buzzer(PIN_BUZZER);
StatusLedDriver led(PIN_NEOPIXEL);
TftDisplayDriver tft(PIN_TFT_CS, PIN_TFT_DC, PIN_TFT_RST, PIN_TFT_SCK, PIN_TFT_MISO, PIN_TFT_MOSI);
// --- Managers ---
AccessManager access(cardButton, relay);
LightingManager lighting(pir, ldr);
SecurityManager security(tamperButton);
FeedbackManager feedback(led, buzzer);
// --- Services ---
ConnectivityService wifi;
MqttService mqtt;
TelemetryService telemetry(mqtt, lighting);
// --- UI ---
ScreenUI ui(tft);

unsigned long overlayUntil = 0;
bool lastPresence = false, lastDark = false, redraw = true;

void onCommand(const String& cmd) {            // ordre reçu du serveur
  if (cmd == "OPEN") { access.grant(); feedback.granted(); ui.showGranted(); }
  else               { feedback.denied(); ui.showDenied(); }
  overlayUntil = millis() + SCREEN_OVERLAY_MS;
}

void setup() {
  Serial.begin(115200);
  pir.begin(); ldr.begin(); cardButton.begin(); tamperButton.begin();
  relay.begin(); buzzer.begin(); led.begin(); tft.begin();
  feedback.idle();
  wifi.begin(WIFI_SSID, WIFI_PASS);
  mqtt.begin(MQTT_HOST, MQTT_PORT, MQTT_BASE);
  mqtt.onCommand(onCommand);
}

void loop() {
  wifi.loop();
  mqtt.loop();
  lighting.update();
  security.update();
  access.update();

  String cardId;
  if (access.pollCardRead(cardId)) {           // carte présentée -> demande au serveur
    JsonDocument doc;
    doc["carte"] = cardId;
    mqtt.publishJson("carte", doc);
  }

  if (security.hasChanged()) {                 // alerte anti-arrachement
    JsonDocument doc;
    doc["alerte"] = security.tampered();
    mqtt.publishJson("tamper", doc);
    if (security.tampered()) { feedback.alarm(); ui.showAlert(); overlayUntil = millis() + SCREEN_OVERLAY_MS; }
  }

  telemetry.update();

  if (overlayUntil && millis() > overlayUntil) { overlayUntil = 0; feedback.idle(); redraw = true; }
  if (!overlayUntil && (redraw || lighting.presence() != lastPresence || lighting.dark() != lastDark)) {
    ui.showIdle(lighting.presence(), lighting.dark(), lighting.lightShouldBeOn());
    lastPresence = lighting.presence(); lastDark = lighting.dark(); redraw = false;
  }
}
