// A stand-in for the Arduino core, so that tools/sketches.py can compile a sketch on a computer and run it.
// It declares only what the sketches of this manual use. It is not the Arduino core: an `int` here has 32
// bits where the board's has 16, nothing is timed, and no pin exists. What it can show is that a sketch is
// valid C++ against these declarations, and what the sketch prints when its bus behaves in a given way.
#pragma once
#include <cstdint>
#include <cstdio>

typedef uint8_t byte;
#define OUTPUT 1
#define INPUT 0
#define INPUT_PULLUP 2
#define LED_BUILTIN 13
#define HIGH 1
#define LOW 0
#define MSBFIRST 1
#define LSBFIRST 0
#define SPI_MODE0 0x00
#define bit(b) (1UL << (b))

namespace host {
inline unsigned long long microseconds = 0;  // the time the sketch has asked to wait, in total
}

inline uint16_t word(uint8_t high, uint8_t low) { return static_cast<uint16_t>((high << 8) | low); }
inline void delay(unsigned long ms) { host::microseconds += 1000ULL * ms; }
inline void delayMicroseconds(unsigned int us) { host::microseconds += us; }
inline unsigned long millis() { return static_cast<unsigned long>(host::microseconds / 1000); }
inline void pinMode(uint8_t, uint8_t) {}
inline void digitalWrite(uint8_t, uint8_t) {}
inline void noInterrupts() {}
inline uint8_t PORTD = 0;

// Timer1's registers and bit names, for sketches that set the timer directly (clock_toggle): plain variables here,
// written and never read back by the host check.
#ifndef _BV
#define _BV(bit) (1 << (bit))
#endif
inline uint8_t TCCR1A = 0;
inline uint8_t TCCR1B = 0;
inline uint16_t OCR1A = 0;
#define COM1A0 6
#define WGM12 3
#define CS10 0

struct HostSerial {
    void begin(long) {}
    void println(const char *text) { std::printf("%s\n", text); }
    void println(double value) { std::printf("%.2f\n", value); }  // the core prints two decimals
    void println(int value) { std::printf("%d\n", value); }
    void println(long value) { std::printf("%ld\n", value); }
};
inline HostSerial Serial;
