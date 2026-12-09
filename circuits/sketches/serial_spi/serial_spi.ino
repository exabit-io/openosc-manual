// serial_spi.ino: an SPI signal to look at and decode.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  SPI (comes with Arduino; nothing to install).
// Wiring:     no parts.
// Probe:      CH1 on D11 (MOSI, the data), CH2 on D13 (SCK, the clock), ground clips on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// The bytes in MESSAGE are sent one after another, with a pause of BYTE_PAUSE_US after each.
// BYTE_PAUSE_US is longer than the decoder's Pause row, so it lists each byte on its own row.
// The board's own LED shares D13, so it may glow faintly. That is expected.
//
// TESTED: compiled for the Uno and the Nano with the Arduino tools, and loaded onto an Uno R3.
// What was seen there is in the manual, under "The sketches".

#include <SPI.h>

const byte MESSAGE[] = {0x12, 0x34, 0xA5};
const long CLOCK_HZ = 250000;           // the speed of the clock wire, D13
const unsigned int BYTE_PAUSE_US = 100;  // quiet time after each byte, in microseconds

void setup() {
  SPI.begin();  // D11 sends the data, D13 the clock; D10 also becomes an output
}

void loop() {
  // the speed, the order of the bits and the SPI mode
  SPI.beginTransaction(SPISettings(CLOCK_HZ, MSBFIRST, SPI_MODE0));
  for (byte i = 0; i < sizeof(MESSAGE); i++) {
    SPI.transfer(MESSAGE[i]);
    delayMicroseconds(BYTE_PAUSE_US);  // a pause, so that the decoder can tell where each byte ends
  }
  SPI.endTransaction();
  delay(100);  // a long pause before the message is sent again
}
