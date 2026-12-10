// A stand-in for the Arduino EEPROM library, so that tools/sketches.py can compile a sketch on a
// computer (see Arduino.h). It holds the ATmega328P's 1 KiB in memory, and erased bytes read as
// 0xFF, as the chip's do. Nothing is kept between runs.
#pragma once
#include <cstdint>

namespace host {
struct EepromCells {
    uint8_t cell[1024];
    EepromCells() {
        for (auto& c : cell) c = 0xFF;
    }
};
inline EepromCells eepromCells;
}

class EEPROMClass {
public:
    uint8_t read(int address) const { return host::eepromCells.cell[address & 1023]; }
    void write(int address, uint8_t value) { host::eepromCells.cell[address & 1023] = value; }
    void update(int address, uint8_t value) {
        if (read(address) != value) write(address, value);
    }
};
inline EEPROMClass EEPROM;
