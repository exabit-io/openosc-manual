// A stand-in for the SPI library: see Arduino.h in this folder.
#pragma once
#include "Arduino.h"

struct SPISettings {
    SPISettings(uint32_t, uint8_t, uint8_t) {}
};
struct HostSPI {
    void begin() {}
    void beginTransaction(SPISettings) {}
    uint8_t transfer(uint8_t) { return 0xFF; }  // nothing is connected to the input
    void endTransaction() {}
};
inline HostSPI SPI;
