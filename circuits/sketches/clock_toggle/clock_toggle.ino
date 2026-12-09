// clock_toggle.ino: pin D9 toggled by a hardware timer at a set frequency.
//
// NOT RUN: compiled by the manual's host check only; nobody has loaded it onto a board yet.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     the oscilloscope's probe on D9, its ground clip on GND.
//
// Timer1 runs in CTC mode from the board's clock with no prescaler, and toggles OC1A (pin D9) on each compare
// match, so D9 is a square wave of OUT_HZ if the board's clock is exactly CLOCK_HZ. The ATmega328P's sheet gives the
// pin's frequency as the timer's clock over 2 x (1 + OCR1A) with no prescaler (Timer/Counter1, CTC mode). Whatever the
// counter reads that is not OUT_HZ is how far the board's clock, and the instrument's own, are from their figures.
// loop() does nothing: the timer runs by itself.

const unsigned long CLOCK_HZ = 16000000UL;  // the clock the board's software assumes
const unsigned long OUT_HZ = 100000UL;      // the square wave on D9: 1 Hz of it is 10 parts per million

void setup() {
  pinMode(9, OUTPUT);
  TCCR1A = _BV(COM1A0);                          // toggle OC1A (D9) on each compare match
  TCCR1B = _BV(WGM12) | _BV(CS10);               // CTC mode (WGM13:0 = 4), the clock with no prescaler
  OCR1A = CLOCK_HZ / (2UL * OUT_HZ) - 1;         // 79 at 16 MHz: exactly OUT_HZ
}

void loop() {
}
