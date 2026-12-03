// serial_uart.ino: a serial (UART) signal to look at and decode.
//
// Board:      Arduino Nano or a compatible board (ATmega328P).
// Libraries:  none (Serial is part of Arduino).
// Probe:      CH1 on D1 (marked TX1 or TXD), ground clip on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// A 16 MHz Nano asked for 115200 baud really sends at about 117600, 2 % fast. It still
// decodes, but a measured baud rate may show the higher figure.
//
// NOT RUN: this sketch has not been compiled for a board or run on one.

void setup() {
  Serial.begin(115200);     // 115200 baud, 8 data bits, no parity, 1 stop bit
}

void loop() {
  Serial.println("Hello");  // sends H e l l o, then two line-ending bytes: 0D and 0A
  delay(1000);              // one line a second (the number is in milliseconds)
}
