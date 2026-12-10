// program_loop.ino: a loop that sets D9 high, waits, sets it low and waits again:
// a square wave on D9.
//
// NOT RUN: compiled by the manual's host check only; nobody has loaded it onto a board yet.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     the oscilloscope's probe on D9, its ground clip on GND.
//
// The processor runs loop() again and again, one pass a period of the square wave. Each pass
// has two waits, one at each level, so the period is twice HALF_US plus the time the pass's own
// instructions take. The sketch does not print anything: the period is read on the oscilloscope.

const unsigned int HALF_US = 1000;   // the wait at each level, in microseconds

void setup() {
  pinMode(9, OUTPUT);
}

void loop() {
  digitalWrite(9, HIGH);
  delayMicroseconds(HALF_US);
  digitalWrite(9, LOW);
  delayMicroseconds(HALF_US);
}
