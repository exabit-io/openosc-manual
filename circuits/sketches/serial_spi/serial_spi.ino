// serial_spi.ino: an SPI signal to look at and decode.
//
// Board:      Arduino Nano or a compatible board (ATmega328P).
// Libraries:  SPI (comes with Arduino; nothing to install).
// Wiring:     no parts.
// Probe:      CH1 on D11 (MOSI, the data), CH2 on D13 (SCK, the clock), ground clips on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// Three bytes are sent: 12, 34, A5 (in hexadecimal), with a pause after each one.
// Because of the pauses, the decoder lists them as three separate rows.
// The board's own LED shares D13, so it may glow faintly. That is expected.
//
// NOT RUN: this sketch has not been compiled for a board or run on one.

#include <SPI.h>

const byte MESSAGE[] = {0x12, 0x34, 0xA5};

void setup() {
  SPI.begin();  // D11 sends the data, D13 the clock; D10 also becomes an output
}

void loop() {
  // 250 kHz clock, most significant bit first, SPI mode 0
  SPI.beginTransaction(SPISettings(250000, MSBFIRST, SPI_MODE0));
  for (byte i = 0; i < sizeof(MESSAGE); i++) {
    SPI.transfer(MESSAGE[i]);
    delayMicroseconds(100);  // a pause, so that the decoder can tell where each byte ends
  }
  SPI.endTransaction();
  delay(100);  // a long pause before the message is sent again
}
