// onewire.ino: reads a DS18B20 temperature sensor, to make 1-Wire traffic to decode.
//
// Board:      Arduino Uno R3 or Nano, or a compatible board (ATmega328P).
// Libraries:  OneWire, by Paul Stoffregen. Install it with Arduino's Library Manager.
// Wiring:     DS18B20, flat face towards you, legs down: left leg to GND, middle leg (data)
//             to D2, right leg to 5V. 4.7 kΩ from D2 to 5V.
//             If the sensor gets hot, unplug at once: it is the wrong way round.
// Probe:      CH1 on D2, ground clip on GND.
// Upload from a computer, then unplug the board and power it from a USB power bank.
// Some power banks switch themselves off when the load is as small as this board.
//
// The temperature is also printed at MONITOR_BAUD (set below), so you can check the wiring
// with the Serial Monitor before any probe is connected.
//
// TESTED: compiled for the Uno and the Nano with the Arduino tools, and loaded onto an Uno R3.
// What was seen there is in the manual, under "The sketches".

#include <OneWire.h>

OneWire bus(2);  // the sensor's data wire is on D2

const byte CONVERT_COMMAND = 0x44;  // measure the temperature now
const byte READ_COMMAND = 0xBE;     // send me your memory
const long MONITOR_BAUD = 115200;   // the speed to set in the Serial Monitor

void setup() {
  Serial.begin(MONITOR_BAUD);
}

void loop() {
  if (!bus.reset()) {  // a long low pulse; a sensor answers with a short one
    Serial.println("No sensor found. Check the wiring.");
    delay(1000);
    return;
  }
  bus.skip();        // sends CC: "whoever is on the wire" (there is only one sensor)
  bus.write(CONVERT_COMMAND);
  delay(1000);       // the sensor needs up to 0.75 s

  if (!bus.reset()) {  // the sensor has to answer again before it is read
    Serial.println("No sensor found. Check the wiring.");
    delay(1000);
    return;
  }
  bus.skip();        // CC again
  bus.write(READ_COMMAND);
  byte data[9];
  bool allZero = true;
  for (byte i = 0; i < 9; i++) {
    data[i] = bus.read();
    if (data[i] != 0) {
      allZero = false;
    }
  }

  // The ninth byte is a check on the other eight. Nine zeros would pass that check, and a
  // DS18B20 never sends them: they mean the data wire is held low.
  if (allZero || OneWire::crc8(data, 8) != data[8]) {
    Serial.println("Read error");
    return;
  }
  int16_t raw = word(data[1], data[0]);  // the first two bytes are the temperature
  Serial.println(raw / 16.0);            // degrees Celsius
}
