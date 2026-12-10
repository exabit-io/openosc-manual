{#! sources: circuits/circuits.yml (serial-uart, serial-i2c, serial-spi); tools/circuits.py (serial facts, read from circuits/sketches: serial_uart, serial_i2c, serial_spi); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: scope-decode/what-decoding, scope-decode/uart, scope-decode/i2c-spi, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-first/auto-setup, scope-controls/zoom-pan, practice/building, safety/usb-not-isolated !#}
{% set u = circuits["serial-uart"].facts %}
{% set i = circuits["serial-i2c"].facts %}
{% set s = circuits["serial-spi"].facts %}
{% set b = ex("ds-uno-r3") %}
{% set n = ex("ds-nano") %}
A small computer board talks to other chips over three buses: serial, I2C and SPI. This section
builds and decodes each one, as in
{{ ref("scope-decode/what-decoding", "What decoding does") }}.

**What it teaches.** Telling the buses apart, matching the decoder to the sketch, and keeping the instrument
off the computer.

**One bus at a time.** Measure one bus, then disconnect the power bank and take its leads off.

### What you need

The board with its USB cable, and a USB power bank. The Arduino software and the sketches are
prerequisites: see {{ ref("practice/sketches", "Before you start: what must be on the computer") }}. They must be on the
computer before the day you need them; the manual cannot carry them.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. The instrument's USB port is
not isolated: read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first. Run the instrument on its
battery, with its USB cable out, for every measurement here.
:::

### Load the sketch, then leave the computer behind

Each bus has its own sketch, named serial_uart, serial_i2c or serial_spi. See
{{ ref("practice/sketches", "The sketches") }} for how to load one. Load it from a computer, with no probe on the
board, then unplug the board from the computer. It runs from the USB power bank, which you connect last, when the
wiring and the probes are in place: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

### The serial line

**What it is.** A serial line sends one byte at a time down one wire, with no clock. Both ends must agree on
the speed. The sketch sends the word {{ u.uart_text }}, and two line-ending characters, once every
{{ u.uart_line }}.

{{ circuit("serial-uart", "An Arduino Uno or Nano powered from a USB power bank. Its TX pin goes to channel 1. The ground clips go to the board's ground pin.") }}

{{ bom("serial-uart") }}

**Build it.** With the board unplugged from the computer and from the power bank, plug the channel 1 probe tip onto
the TX pin. The drawing calls it D1, and the board may print it TX1 or TXD. Clip its ground clip to the GND pin.
Check both against the drawing, then connect the USB power bank to the board with its cable.

**Measure it.**

1. Set up the decoder as in {{ ref("scope-decode/uart", "The serial line") }}: protocol
   {{ says("UART (TTL)") }}, line on channel 1, and baud {{ u.uart_baud }}, the speed the sketch sets.
2. Set the trigger to channel 1, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }}: polarity
   {{ says("Positive") }}, because the line idles high, and time {{ says("More than") }} with the lower limit at {{ u.uart_idle_limit }}. No high
   part inside a burst lasts that long (the longest is {{ u.uart_high }}), but the pause between bursts does, so the trigger fires on the first falling edge
   after the long idle: the start of the first byte. Use the {{ says("Normal") }} mode, as in
   {{ ref("scope-trigger/modes", "The trigger modes") }}.
3. Set the volts per division so that the whole swing fills the screen, with the trigger level in the
   middle. Set the time per division to {{ u.uart_division }}. Set the pretrigger to {{ u.uart_pretrigger }}, as in
   {{ ref("scope-trigger/pretrigger", "Move the trigger point") }}: that share of the picture is idle line before the trigger,
   longer than the limit, and the bytes of the word and its line endings, {{ u.uart_burst }} in all, fit in the rest. Do not rely on {{ ref("scope-first/auto-setup", "Auto Setup") }} for a burst this rare.
4. Read the table. The word {{ u.uart_text }} comes out as {{ u.uart_bytes }} in hex, and each line repeats
   once every {{ u.uart_line }}. For the wave view, set {{ says("View") }} to
   {{ says("Wave + annotations") }}: {{ ref("scope-decode/uart", "See each byte on the wave") }}. The wave of one burst is
   in the figure below.
   Check: the decoded word is the word printed in this step.
5. The board really sends at about {{ u.uart_real }} baud, and the decoder copes: its word still reads as in step 4. For nonsense rows, press
   {{ says("Detect baud") }}, as in {{ ref("scope-decode/uart", "Let it find the speed") }}.

**When it goes wrong.**

- **Nothing on channel 1.** The board has no power (the power bank is not connected, or has switched itself off),
  or the sketch is not loaded.

::: {.callout .try}
Disconnect the power bank and take the probe and its clip off the board. Change the words the sketch sends, load it
again, and build as above, the power bank last: the new letters appear in the table.
:::

**Read more.** {{ book("serial-uart") }}.

{{ figure("serial-uart-wave", "Expected: the TX line on channel 1 for one burst of the sketch's word, each byte labelled; below it the first byte zoomed, its start bit, eight data bits and stop bit marked. Drawn from the sketch's message and the baud rate, not measured.") }}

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
   polarity {{ says("Positive") }}, because the clock idles high, and time {{ says("More than") }} with the lower limit at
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
  {{ says("SDA / SCL") }} row.
- **The top line reads {{ says("WAIT") }} and nothing appears.** The board has no power (the power bank is not
  connected, or has switched itself off), or the trigger is not set as in step 1.

**Read more.** {{ book("serial-i2c") }}.

### The SPI bus

**What it is.** SPI has a clock wire and data wires. The sketch sends three bytes, pausing after each.

{{ circuit("serial-spi", "The board, powered from a USB power bank. Its output pin for data goes to channel 1 and its clock pin to channel 2. The ground clips go to the board's ground pin.") }}

{{ bom("serial-spi") }}

**Build it.** No parts. With the board unplugged from the computer and from the power bank, plug the channel 1 probe
tip onto the data pin, {{ b.pin_mosi }} on an Uno and {{ n.pin_d11 }} on a Nano, and the channel 2 probe tip onto the clock pin, {{ b.pin_sck }} on an Uno and {{ n.pin_d13 }} on a Nano. Both are the same rows of the digital header on page {{ b.pin_mosi_page }} of the Arduino sheets: row 12 for the data pin and row 14 for the clock pin, on either board. Clip both ground clips to the GND pin. Check all of them against the drawing, then connect the USB power bank to the board with its cable.

**Measure it.**

1. Set the decoder to SPI, with the clock on channel 2 and the data on channel 1, as in
   {{ ref("scope-decode/i2c-spi", "Worked example 2: an SPI display") }}.
2. Set the trigger to channel 2, the clock, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }},
   but with polarity {{ says("Negative") }}, because this clock idles low: time {{ says("More than") }} with the lower limit at
   {{ s.spi_idle_limit }}. The pause after each byte, {{ s.spi_pause }}, is shorter than that, and the pause between messages,
   {{ s.spi_rest }}, is longer, so the trigger fires on the first rising edge of the clock after the long pause: the first of the
   three bytes. Use the {{ says("Normal") }} mode.
3. Set the volts per division so that the clock swings fully on the screen, with the trigger level in the middle
   of its swing. Set the time per division to {{ s.spi_division }} and the pretrigger to {{ s.spi_pretrigger }}:
   {{ s.spi_history }} of idle clock comes before the trigger, longer than the limit, and the three bytes follow it. The
   clock runs at {{ s.spi_clock }}.
4. Read the table. Each byte is one row, in hex: {{ s.spi_message }}. The rows come apart because the sketch
   pauses {{ s.spi_pause }} after each byte. Check: the three rows match that message, byte for byte. The three bytes are in the figure below.

{{ figure("spi-bytes", "Expected: the data and clock lines for the three bytes, with the pause between them marked. Drawn from the sketch's message and clock, not measured.") }}

**When it goes wrong.**

- **The three bytes merge into one row.** The Pause row, the {{ row_number("panel/scope/decoder/decoder-pause") }} row of the decoder panel (press {{ key("↓") }} until it
  shows), is set longer than the sketch's pause of
  {{ s.spi_pause }}. Set it back to its starting value, as in the worked example.
- **No rows.** The data and clock wires are the other way round for the decoder. Change the {{ says("SCLK / data") }} row.
- **The top line reads {{ says("WAIT") }} and nothing appears.** The board has no power (the power bank is not
  connected, or has switched itself off), or the trigger is not set as in step 2.

**Read more.** {{ book("serial-spi") }}.
