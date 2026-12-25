{#! sources: circuits/circuits.yml (serial-uart); tools/circuits.py (serial_uart_facts, read from circuits/sketches/serial_uart); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: scope-decode/what-decoding, scope-decode/uart, scope-trigger/advanced, scope-trigger/modes, scope-trigger/pretrigger, scope-first/auto-setup, practice/sketches, practice/serial-i2c, practice/serial-spi, safety/usb-not-isolated !#}
{% set u = circuits["serial-uart"].facts %}
A small computer board talks to other chips over three buses: serial, I2C and SPI. This section
builds and decodes the serial line, as in {{ ref("scope-decode/what-decoding", "What decoding does") }}. The other two buses have
their own sections: {{ ref("practice/serial-i2c", "The I2C bus from a small computer board") }} and
{{ ref("practice/serial-spi", "The SPI bus from a small computer board") }}.

**What it teaches.** Reading one serial line: its speed, its idle level, and keeping the instrument off the computer.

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
the TX pin. The drawing calls it D1, and the board may print it TX1. Clip its ground clip to the GND pin.
Check both against the drawing, then connect the USB power bank to the board with its cable.

**Measure it.**

1. Set up the decoder as in {{ ref("scope-decode/uart", "The serial line") }}: protocol
   {{ says("UART (TTL)") }}, line on channel 1, and baud {{ u.uart_baud }}, the speed the sketch sets.
2. Set the trigger to channel 1, the pulse-width type, as in {{ ref("scope-trigger/advanced#idle-high-bus", "Pulse width") }}: polarity
   {{ says("Positive") }}, because the line idles high, and, on the {{ says("Timing") }} page, time {{ says("More than") }} with the lower limit at {{ u.uart_idle_limit }}. No high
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
5. {{ u.uart_baud }} is the rate the sketch asks for. Worked from the board's clock, which it divides by a whole number, the board sends at about
   {{ u.uart_real }} baud. We expect the word to read as in step 4 all the same: that is worked out, not seen, because nobody probed the pins when
   the sketch was tried ({{ ref("practice/sketches", "The sketches") }}). If the rows are nonsense, choose
   {{ says("Detect baud") }} on the decoder's {{ says("Protocol settings") }} page, as in {{ ref("scope-decode/uart", "Let it find the speed") }}.

{{ figure("serial-uart-wave", "Expected: the TX line on channel 1 for one burst of the sketch's word, each byte labelled; below it the first byte zoomed, its start bit, eight data bits and stop bit marked. Drawn from the sketch's message and the baud rate, not measured.") }}


**When it goes wrong.**

- **Nothing on channel 1.** The board has no power (the power bank is not connected, or has switched itself off),
  or the sketch is not loaded.

::: {.callout .try}
Disconnect the power bank and take the probe and its clip off the board. Change the words the sketch sends, load it
again, and build as above, the power bank last: the new letters appear in the table.
:::

**Read more.** {{ book("serial-uart") }}.
