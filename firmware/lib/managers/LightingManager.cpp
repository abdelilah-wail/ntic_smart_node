#include "LightingManager.h"
#include "config.h"
void LightingManager::update() {
  _presence = _pir.motionDetected();
  _level    = _ldr.readRaw();
  _dark     = DARK_IS_HIGH ? (_level > DARK_THRESHOLD) : (_level < DARK_THRESHOLD);
}
