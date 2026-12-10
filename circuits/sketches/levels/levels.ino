// levels.ino: pin D7 held high, then low, in turn, for as long as the board has power,
// so that the two levels can be read.
//
// NOT RUN: compiled by the manual's host check only; we have not loaded it onto a board.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     the oscilloscope's probe on D7, its ground clip on GND; and the meter's red
//             lead on D7 and its black lead on GND, on DC volts, read at the same time as the
//             probe.
// Upload from a computer, then unplug the board and power it from a USB power bank.
//
// The pin is an output, so the chip drives it: high for HOLD_MS, then low for HOLD_MS, and so on.
// Nothing else is touched, and nothing is printed.

const unsigned long HOLD_MS = 3000;     // how long the pin is held at each level, in milliseconds

void setup() {
  pinMode(7, OUTPUT);
}

void loop() {
  digitalWrite(7, HIGH);
  delay(HOLD_MS);
  digitalWrite(7, LOW);
  delay(HOLD_MS);
}
