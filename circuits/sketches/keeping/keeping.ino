// keeping.ino: a count of the board's starts, kept in the EEPROM, which holds its bytes
// with the power off.
//
// NOT RUN: compiled by the manual's host check only; we have not loaded it onto a board.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  EEPROM (part of the Arduino core).
// Wiring:     none; the sketch blinks the board's own LED, on pin 13.
// Upload from a computer, then unplug the board and power it from a USB power bank.
//
// At each start (power on or the reset button) the sketch reads the count from EEPROM address 0,
// adds one, and writes it back. A fresh EEPROM reads 0xFF, which counts as zero. Then it blinks the
// LED once for each count and stops. Nothing is printed.

#include <EEPROM.h>

const int COUNT_ADDRESS = 0;          // the byte in the EEPROM that holds the count
const unsigned long BLINK_MS = 300;   // half a blink, in milliseconds

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
  byte count = EEPROM.read(COUNT_ADDRESS);
  if (count == 0xFF) count = 0;       // a fresh EEPROM reads 0xFF
  count = count + 1;                  // a stored 255 is 0xFF too: the start after it counts as 1
  EEPROM.write(COUNT_ADDRESS, count);
  for (byte i = 0; i < count; i++) {
    digitalWrite(LED_BUILTIN, HIGH);
    delay(BLINK_MS);
    digitalWrite(LED_BUILTIN, LOW);
    delay(BLINK_MS);
  }
}

void loop() {
}
