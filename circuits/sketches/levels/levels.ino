// levels.ino: pin D7 held high, then low, then toggled slowly, so that the two levels can be read.
//
// NOT RUN: compiled by the manual's host check only; nobody has loaded it onto a board yet.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     the oscilloscope's probe on D7, its ground clip on GND; or the meter's red lead on D7 and its
//             black lead on GND, on DC volts.
// Upload from a computer, then unplug the board and power it from a USB power bank.
//
// The pin is an output, so the chip drives it: high for HOLD_MS, then low for HOLD_MS, then it changes
// every TOGGLE_MS for as long as the board has power. Nothing else is touched, and nothing is printed.

const unsigned long HOLD_MS = 3000;     // how long the pin is held high, then low, at the start, in milliseconds
const unsigned long TOGGLE_MS = 1000;   // the time at each level of the slow toggling that follows, in milliseconds

void setup() {
  pinMode(7, OUTPUT);
  digitalWrite(7, HIGH);
  delay(HOLD_MS);
  digitalWrite(7, LOW);
  delay(HOLD_MS);
}

void loop() {
  digitalWrite(7, HIGH);
  delay(TOGGLE_MS);
  digitalWrite(7, LOW);
  delay(TOGGLE_MS);
}
