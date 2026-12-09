// serial_uart.ino: a serial (UART) signal to look at and decode.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none (Serial is part of Arduino).
// Probe:      CH1 on D1 (the pin marked TX), ground clip on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// A 16 MHz board cannot make BAUD exactly: it really sends at about 117600 for BAUD = 115200,
// 2 % fast. It still decodes, but a measured baud rate may read higher than BAUD.
//
// TESTED: compiled for the Uno and the Nano with the Arduino tools, and loaded onto an Uno R3.
// What was seen there is in the manual, under "The sketches".

const long BAUD = 115200;            // bits a second
const char MESSAGE[] = "Hello";      // what is sent
const unsigned int LINE_MS = 1000;   // one line this often, in milliseconds

void setup() {
  Serial.begin(BAUD);      // 8 data bits, no parity, 1 stop bit
}

void loop() {
  Serial.println(MESSAGE);  // sends MESSAGE, then two line-ending bytes: 0D and 0A
  delay(LINE_MS);           // wait before the next line
}
