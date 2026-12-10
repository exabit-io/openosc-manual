// pin_pullup.ino: pin D2 as a plain input, then as an input with the chip's own pull-up, by turns.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     nothing on D2; the meter's red lead on D2 and its black lead on GND, on DC volts.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// Every STATE_MS milliseconds (set below) the pin changes between two states:
//   a plain input, which nothing inside the chip holds: the built-in LED (D13) is off;
//   an input with the chip's pull-up resistor switched on: the built-in LED is on.
// No serial output, and no pin but D2 and the LED's is touched.
//
// NOT RUN: compiled on a computer against stand-ins only; not yet loaded onto a board.

const unsigned long STATE_MS = 4000;  // how long each state lasts, in milliseconds

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  pinMode(2, INPUT);                // nothing holds the pin: it floats
  digitalWrite(LED_BUILTIN, LOW);
  delay(STATE_MS);
  pinMode(2, INPUT_PULLUP);         // the chip's own resistor holds it up to the supply
  digitalWrite(LED_BUILTIN, HIGH);
  delay(STATE_MS);
}
