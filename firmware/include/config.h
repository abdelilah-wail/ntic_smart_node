#pragma once
#include <stdint.h>
// ===== Configuration centrale du firmware NTIC SmartNode =====

// --- Broches (câblage du TP3b) ---
constexpr uint8_t PIN_CARD     = 8;   // bouton : simule le lecteur NFC
constexpr uint8_t PIN_TAMPER   = 7;   // micro-interrupteur anti-arrachement
constexpr uint8_t PIN_PIR      = 4;
constexpr uint8_t PIN_LDR      = 5;
constexpr uint8_t PIN_RELAY    = 6;
constexpr uint8_t PIN_NEOPIXEL = 15;
constexpr uint8_t PIN_BUZZER   = 16;
constexpr uint8_t PIN_TFT_CS   = 10;
constexpr uint8_t PIN_TFT_DC   = 13;
constexpr uint8_t PIN_TFT_RST  = 14;
constexpr uint8_t PIN_TFT_MOSI = 11;
constexpr uint8_t PIN_TFT_SCK  = 12;
constexpr uint8_t PIN_TFT_MISO = 9;

// --- Paramètres métier ---
constexpr int  DARK_THRESHOLD = 2000;   // ADC 0..4095
constexpr bool DARK_IS_HIGH   = true;
constexpr unsigned long LONG_PRESS_MS        = 1500;  // appui long = carte inconnue
constexpr unsigned long RELAY_OPEN_MS        = 3000;  // durée d'ouverture de la serrure
constexpr unsigned long TELEMETRY_PERIOD_MS  = 5000;
constexpr unsigned long SCREEN_OVERLAY_MS    = 3000;

// --- Réseau ---
#define WIFI_SSID   "Wokwi-GUEST"
#define WIFI_PASS   ""
#define MQTT_HOST   "broker.hivemq.com"
#define MQTT_PORT   1883
#define MQTT_BASE   "ntic-constantine2/smartnode/porte1"
