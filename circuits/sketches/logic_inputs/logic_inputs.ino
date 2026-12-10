// logic_inputs.ino: pins D6 and D7 driven through the four rows of a two-input table,
// one row at a time.
//
// NOT RUN: compiled by the manual's host check only; we have not loaded it onto a board.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  none.
// Wiring:     D6 to pin 1 (1A) of the 74HC00, D7 to pin 2 (1B), pin 3 (1Y) to the
//             oscilloscope's channel 2; pin 14 (VCC) to 5V, pin 7 (GND) to GND; the inputs of
//             the other three gates (pins 4, 5, 9, 10, 12, 13) tied to GND, never left open.
//             The oscilloscope's channel 1 on pin 2 (1B).
// Upload from a computer, then unplug the board and power it from a USB power bank.
//
// Each row holds D6 (input A) and D7 (input B) for ROW_MS, in turn: low low, low high,
// high low, high high. Nothing is printed. The output of the gate follows the table of the
// sheet: low only when both are high.

const unsigned long ROW_MS = 1000;  // how long each row is held, in milliseconds

void setup() {
  pinMode(6, OUTPUT);
  pinMode(7, OUTPUT);
}

void loop() {
  digitalWrite(6, LOW);  digitalWrite(7, LOW);   delay(ROW_MS);  // row 1: A low, B low
  digitalWrite(6, LOW);  digitalWrite(7, HIGH);  delay(ROW_MS);  // row 2: A low, B high
  digitalWrite(6, HIGH); digitalWrite(7, LOW);   delay(ROW_MS);  // row 3: A high, B low
  digitalWrite(6, HIGH); digitalWrite(7, HIGH);  delay(ROW_MS);  // row 4: A high, B high
}
