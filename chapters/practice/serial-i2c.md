{#! sources: circuits/circuits.yml (serial-i2c); tools/circuits.py (serial_i2c_facts, read from circuits/sketches/serial_i2c); course/examples.yml and course/datasheets.yml (the pin labels of the Arduino Uno R3 sheet, page 10); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: practice/building, bench/safe, practice/sketches, practice/serial, practice/serial-spi, scope-decode/i2c-spi, scope-trigger/advanced, scope-trigger/modes, scope-trigger/pretrigger, scope-controls/zoom-pan, safety/usb-not-isolated !#}
{% set i = circuits["serial-i2c"].facts %}
{% set b = ex("ds-uno-r3") %}
A small computer board can also talk I2C: two wires, a clock and a data line, which every chip on the bus shares. This
section builds and decodes that bus. The serial line and the SPI bus have their own sections: {{ ref("practice/serial", "A serial line from a small computer board") }} and
{{ ref("practice/serial-spi", "The SPI bus from a small computer board") }}.

**What it teaches.** Reading two shared wires: the calls, the answers, and why both lines need a pull-up resistor.

### What you need

The board with its USB cable, a USB power bank, and the parts listed below. The Arduino software must be on the computer
first: see {{ ref("practice/sketches", "Before you start: what must be on the computer") }}. Load the serial_i2c sketch as in
{{ ref("practice/serial", "Load the sketch, then leave the computer behind") }}, and keep to the rule for every bus,
{{ ref("practice/serial", "One bus at a time") }}.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. Run the instrument on its battery,
with its USB cable out, for every measurement here. See {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### The I2C bus

**What it is.** I2C uses two wires: a clock, and a data line that both ends share. The sketch calls two
addresses, and no device is fitted at either. Its clock runs at {{ i.i2c_clock }}.

{{ circuit("serial-i2c", "The board, powered from a USB power bank. Its data pin goes to channel 1 and its clock pin to channel 2. Two resistors hold both lines at the board's 5V pin. The ground clips go to the board's ground pin.") }}

{{ bom("serial-i2c") }}

**Build it.** Place the board as in {{ ref("practice/building#board", "How to build a circuit") }}, and join its data pin ({{ b.pin_sda }}) and clock pin ({{ b.pin_scl }}) to rows of their own.

Before you fit a part, follow {{ ref("bench/safe", "Stay safe while you build") }}: the board unplugged from
the computer and from the power bank.

1. Put **R1** between the row of the 5V pin and the row of the data pin, {{ b.pin_sda }}.
2. Put **R2** between the row of the 5V pin and the row of the clock pin, {{ b.pin_scl }}.
3. Clip the channel 1 probe to the data row, and the channel 2 probe to the clock row.
4. Clip **both** ground clips to the row of the GND pin.
5. Check the wiring against the drawing. Then connect the USB power bank to the board with its cable.

The devices on an I2C line can only pull it low. The two resistors raise it again, so both lines need one.

**Measure it.**

1. Set the trigger to channel 2, the clock, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }}:
   polarity {{ says("Positive") }}, because the clock idles high, and, on the {{ says("Timing") }} page, time {{ says("More than") }} with the lower limit at
   {{ i.i2c_idle_limit }}. The gap between the two calls, {{ i.i2c_gap }}, is shorter than that, and the pause between pairs,
   {{ i.i2c_rest }}, is longer, so the trigger fires on the first falling edge of the clock after the long pause: the first
   call. Use the {{ says("Normal") }} mode, as in {{ ref("scope-trigger/modes", "The trigger modes") }}.
2. Set the volts per division so that the clock swings fully on the screen, and the trigger level in the middle
   of its swing. Set the time per division to {{ i.i2c_division }} and the pretrigger to {{ i.i2c_pretrigger }}, as in
   {{ ref("scope-trigger/pretrigger", "Move the trigger point") }}: {{ i.i2c_history }} of idle clock comes before the trigger,
   longer than the limit, and both calls follow it. Their clock pulses are too close to tell apart at this setting: to see
   them, zoom in, as in {{ ref("scope-controls/zoom-pan", "Open Zoom & Pan") }}.
3. Set the decoder to I2C, with the data on channel 1 and the clock on channel 2, as in
   {{ ref("scope-decode/i2c-spi", "Worked example 1: an I2C sensor") }}.
4. Read the table. Each row is one call: the address in hex, then W for a write. The first row reads
   {{ i.i2c_first }}W, and the second {{ i.i2c_second }}W. Each shows {{ says("NAK") }}: no device answered. A NAK after a read's last byte is normal; the decoder flags one only when
another byte follows. Check: both rows show NAK, as nothing is fitted at either address. One call is in the figure below.

{{ figure("i2c-calls", "Expected: the data and clock lines for one call, the address bits and the acknowledge bit marked, with a NAK in place of the acknowledge. Drawn from the sketch's calls, not measured.") }}

**When it goes wrong.**

- **No rows at all.** The data and clock wires are the wrong way round in the decoder. Change the
  {{ says("SDA / SCL") }} row, on the decoder's {{ says("Protocol settings") }} page.
- **The top line reads {{ says("WAIT") }} and nothing appears.** The board has no power (the power bank is not
  connected, or has switched itself off), or the trigger is not set as in step 1.

**Read more.** {{ book("serial-i2c") }}.
