// glitch.ino: mostly good pulses, with now and then a faulty one for the trigger to catch.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     1 kΩ from D2 to a joining point, 1 kΩ from D3 to the same point.
// Probe:      CH1 on the joining point, ground clip on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// Both pins high: the joining point is at about 5 V (a full pulse).
// Only one pin high: it is at about half that, 2.5 V (a "runt").
// A pulse starts about every PERIOD_US microseconds. In every PULSES pulses:
//   all but two are normal: full height, NORMAL_US long
//   one is a runt:          half height, NORMAL_US long
//   one is short:           full height, SHORT_US long
// (The names in capitals are set below; the _US ones are in microseconds.)
//
// TESTED: compiled for the Uno and the Nano with the Arduino tools, and loaded onto an Uno R3.
// What was seen there is in the manual, under "The sketches".

const byte D2_ONLY = bit(2);            // D2 is bit 2 of the chip's "port D"
const byte D2_AND_D3 = bit(2) | bit(3);  // D3 is bit 3

const unsigned int NORMAL_US = 100;  // how long a good pulse is high, in microseconds
const unsigned int SHORT_US = 20;    // the short pulse
const unsigned int PERIOD_US = 500;  // a new pulse starts this often
const byte PULSES = 50;              // one runt and one short pulse in every so many
// loop() picks the two faulty pulses by their number: keep PULSES larger than both numbers there.

// Make one pulse on the given pins, "width" microseconds long.
// PORTD changes both pins in the same instant; two digitalWrite() lines would not.
void pulse(byte pins, unsigned int width) {
  PORTD |= pins;                   // high
  delayMicroseconds(width);
  PORTD &= ~D2_AND_D3;             // both low
  delayMicroseconds(PERIOD_US - width);  // wait until the next pulse is due
}

void setup() {
  pinMode(2, OUTPUT);
  pinMode(3, OUTPUT);
  // Stop Arduino's own timekeeping, which would now and then stretch a pulse a little.
  // delay() and millis() no longer work after this line; delayMicroseconds() still does.
  noInterrupts();
}

void loop() {
  for (byte i = 0; i < PULSES; i++) {
    if (i == 20) {
      pulse(D2_ONLY, NORMAL_US);    // the runt
    } else if (i == 40) {
      pulse(D2_AND_D3, SHORT_US);   // the short pulse
    } else {
      pulse(D2_AND_D3, NORMAL_US);  // a normal pulse
    }
  }
}
