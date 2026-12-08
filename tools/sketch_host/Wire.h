// A stand-in for the Wire library: see Arduino.h in this folder. Nobody answers, as on the bare board.
#pragma once
#include "Arduino.h"

struct HostWire {
    void begin() {}
    void setClock(uint32_t) {}
    void beginTransmission(uint8_t) {}
    uint8_t endTransmission() { return 2; }  // 2: the address was not acknowledged
};
inline HostWire Wire;
