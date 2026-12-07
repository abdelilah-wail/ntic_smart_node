#pragma once
#include "StatusLedDriver.h"
#include "BuzzerDriver.h"
// Manager du retour utilisateur : LED d'état + buzzer.
class FeedbackManager {
public:
  FeedbackManager(StatusLedDriver& led, BuzzerDriver& buzzer) : _led(led), _buzzer(buzzer) {}
  void idle()    { _led.setColor(0, 120, 120); }                         // turquoise
  void granted() { _led.setColor(0, 255, 0);   _buzzer.beep(2000, 150); } // vert
  void denied()  { _led.setColor(255, 0, 0);   _buzzer.beep(300, 700); }  // rouge
  void alarm()   { _led.setColor(255, 140, 0); _buzzer.beep(2500, 300); } // ambre
private:
  StatusLedDriver& _led;
  BuzzerDriver& _buzzer;
};
