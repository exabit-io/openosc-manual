// serial_i2c.ino: an I2C signal to look at and decode.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  Wire (comes with Arduino; nothing to install).
// Wiring:     4.7 kΩ from A4 (SDA) to 5V, and 4.7 kΩ from A5 (SCL) to 5V. No other part.
// Probe:      CH1 on A4 (SDA), CH2 on A5 (SCL), both ground clips on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// The board calls two addresses in turn. Nothing is fitted at either, so nobody answers:
// the decoder shows each address followed by a NAK (not acknowledged). That is expected.
//
// TESTED: compiled for the Uno and the Nano with the Arduino tools, and loaded onto an Uno R3.
// What was seen there is in the manual, under "The sketches".

#include <Wire.h>

const byte FIRST_ADDRESS = 0x3C;
const byte SECOND_ADDRESS = 0x68;
const long CLOCK_HZ = 100000;  // the speed of the clock wire, in hertz

void setup() {
  Wire.begin();           // this board starts every transfer; SDA is A4, SCL is A5
  Wire.setClock(CLOCK_HZ);
}

void callAddress(byte address) {
  Wire.beginTransmission(address);  // note which address to call, for writing
  Wire.endTransmission();           // now send it; with no answer, the board stops there
}

void loop() {
  callAddress(FIRST_ADDRESS);
  delayMicroseconds(500);  // a short gap, so that both calls fit on one screen
  callAddress(SECOND_ADDRESS);
  delay(100);              // a long pause before the next pair
}
