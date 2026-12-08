// A stand-in for the OneWire library: see Arduino.h in this folder. It plays a DS18B20, or a faulty wire,
// as the trial named on the command line says (tools/sketches.py lists the trials):
//
//   sensor <low byte> <high byte>   a sensor that answers, with this temperature in its memory
//   absent                          nothing answers a reset; the wire is pulled high
//   low-after-first-reset           the wire is held low after the first reset: the second reset fails
//   low-before-read                 both resets are answered, then the wire is held low: every byte reads 00
//   gone-before-read                both resets are answered, then the sensor is gone: every byte reads FF
#pragma once
#include <cstdlib>
#include <cstring>
#include "Arduino.h"

namespace host {
inline const char *trial = "absent";
inline uint8_t temperature[2] = {0, 0};
}

class OneWire {
public:
    explicit OneWire(uint8_t) {}
    uint8_t reset() {
        resets++;
        reading = -1;
        if (!std::strcmp(host::trial, "absent")) return 0;
        if (!std::strcmp(host::trial, "low-after-first-reset")) return resets == 1;
        return 1;
    }
    void skip() {}
    void write(uint8_t command, uint8_t = 0) { if (command == 0xBE) reading = 0; }
    uint8_t read() {
        if (!std::strcmp(host::trial, "low-before-read")) return 0x00;
        if (!std::strcmp(host::trial, "low-after-first-reset")) return 0x00;
        if (!std::strcmp(host::trial, "gone-before-read") || reading < 0 || reading > 8) return 0xFF;
        // The sensor's memory as its data sheet lays it out: temperature, two alarm bytes, the configuration
        // (12 bits), three reserved bytes, and the check byte.
        uint8_t memory[9] = {host::temperature[0], host::temperature[1], 0x4B, 0x46, 0x7F, 0xFF, 0x0C, 0x10, 0};
        memory[8] = crc8(memory, 8);
        return memory[reading++];
    }
    // The check of the Dallas 1-Wire devices: x^8 + x^5 + x^4 + 1, least significant bit first.
    static uint8_t crc8(const uint8_t *data, uint8_t length) {
        uint8_t crc = 0;
        while (length--) {
            uint8_t in = *data++;
            for (uint8_t i = 8; i; i--) {
                const uint8_t mix = (crc ^ in) & 0x01;
                crc >>= 1;
                if (mix) crc ^= 0x8C;
                in >>= 1;
            }
        }
        return crc;
    }

private:
    int resets = 0;
    int reading = -1;
};
