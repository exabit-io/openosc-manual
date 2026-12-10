{#! sources: circuits/sketches (serial_uart, serial_i2c, serial_spi, glitch, onewire); tools/circuits.py (facts read from the sketches); this manual: practice/serial, practice/glitch, practice/onewire, safety/usb-not-isolated; the Arduino IDE steps are general knowledge of that program, not tried by us; the library and tool versions are from circuits/sketches/tested.yml (sketch_test) !#}
{% set uart = circuits["serial-uart"].facts %}
{% set i2c = circuits["serial-i2c"].facts %}
{% set spi = circuits["serial-spi"].facts %}
{% set glitch = circuits["glitch"].facts %}
{% set onewire = circuits["onewire"].facts %}
{% set d = sketch_test.library_details %}
Some practice circuits use an Arduino Uno or Nano, a small computer board, to make signals. A **sketch** is
Arduino's name for a program that runs on such a board. Here are the sketches those circuits name, and how to load them.
The same files come with this manual as `{{ sketch_archive }}`{% if downloads %}, one of the files published with each
edition at {{ downloads }}{% endif %}, one folder per sketch, so you do not have to copy them from these pages.
[The PDF of this manual carries the same files inside it. A PDF program lists them as attachments, often under a paper-clip symbol, and saves them from there: {{ attached_sketches | join(", ") }}.]{.print-only}

{% set test = sketch_test %}
On {{ test.date }} we compiled these sketches for the {{ test.compiled_for | join(" and the ") }} with
{{ test.tool }}, {{ test.core }} and {{ test.library }}, and loaded each one onto an {{ test.run_on }} with nothing on
its pins. All five sketches compiled and uploaded. We observed USB output from two:

- `serial_uart`: {{ test.sketches.serial_uart.seen }}
- `onewire`: {{ test.sketches.onewire.seen }}

Nobody looked at the board's pins with an oscilloscope in that run. So it shows that the sketches build and start. It
does not show their signals, and the 1-Wire sketch was not tried with a sensor.

Every build of this manual also compiles the sketches on a computer, against stand-ins for the Arduino core and the three
libraries, with warnings as errors. The 1-Wire sketch is run there against a simulated sensor: no sensor, a wire held low,
a sensor that goes away, and {{ onewire.scratchpad }} zero bytes after the sensor answered.

::: {.callout .jargon}
To **upload** a sketch is to copy it from the computer into the board. The board keeps it, and runs it every time
it gets power.
:::

### Before you start: what must be on the computer

The Arduino software and the OneWire library are not in this manual, and the manual cannot carry them. So get them on
the computer while you have a network, before the day you need them.

- **The Arduino software.** Download the free Arduino IDE, the program that uploads sketches, from Arduino's website,
  arduino.cc, and install it. The board run that checked these sketches used {{ test.tool }}, with the core
  {{ test.core }}.
- **The OneWire library**, for the 1-Wire sketch only. Once the IDE is installed:
  1. Open **Sketch**, then **Include Library**, then **Manage Libraries**.
  2. Search for **OneWire**.
  3. Choose the library named exactly **OneWire**, with Paul Stoffregen among its authors, and install it.

  It is {{ d.name }}, version {{ d.version }}, by {{ d.maintainer }} and others, from {{ d.website }}. Our host check
  compiles against its own stand-in for the library, not the library itself; the version {{ d.version }} is the one the
  board run compiled against.

### Load a sketch

Loading needs a computer. Measuring does not, and the two are kept apart.

::: {.callout .safety}
A probe on the board while the board is plugged into a computer can short the two through the instrument, and that
can damage both and is dangerous. So never have the probes on the board while it is plugged into a computer. The
instrument's USB port is not isolated either: keep its own cable unplugged while you measure. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

1. Take every probe off the board.
2. Connect the board to the computer with a USB cable that carries data, not one that only charges.
3. In the program, open **Tools**, then **Board**, then **Arduino AVR Boards**. Choose **Arduino Uno** if your board is
   an Uno, or **Arduino Nano** if it is a Nano.
4. Open **Tools**, then **Port**, and choose the port that appeared when you plugged the board in.
5. [The shorter way: the PDF carries each sketch as an attachment. Save the attached file into a folder with the sketch's
   name, and open the .ino file in the Arduino program. If your PDF program hides attachments, use the listing instead, as
   below.]{.print-only} Open a new sketch with **File**, then **New Sketch**. Delete what it holds, and paste in
   one of the sketches below.
6. For the 1-Wire sketch, the OneWire library must already be on the computer (see above). Then press
   **Upload**, the arrow button at the top. Wait until the program says that the upload is done.
7. Unplug the board from the computer, as in {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Do not
   put the probes on yet: each circuit's section says when to put them on and when to connect the power bank.

### serial_uart

::: {style="break-after: avoid"}
It sends the word {{ uart.uart_text }} once every {{ uart.uart_line }} on the board's serial pin, for the
{{ ref("practice/serial", "serial signals") }} circuit.
:::

{{ sketch("serial_uart") }}

### serial_i2c

::: {style="break-after: avoid"}
It calls two addresses in turn on the I2C bus, {{ i2c.i2c_first }} and {{ i2c.i2c_second }} in hexadecimal, with a
{{ i2c.i2c_clock }} clock. Nothing is fitted at either, so nobody answers. It is for the
{{ ref("practice/serial", "serial signals") }} circuit.
:::

{{ sketch("serial_i2c") }}

### serial_spi

::: {style="break-after: avoid"}
It sends the bytes {{ spi.spi_message }} on the SPI pins with a {{ spi.spi_clock }} clock, and pauses for
{{ spi.spi_pause }} after each one. It is for the {{ ref("practice/serial", "serial signals") }} circuit.
:::

{{ sketch("serial_spi") }}

### glitch

::: {style="break-after: avoid"}
It makes pulses {{ glitch.width }} long, one about every {{ glitch.period }}. In every {{ glitch.every }} of them,
one is a half-height runt and one lasts only {{ glitch.short }}. It is for the
{{ ref("practice/glitch", "faults on purpose") }} circuit.
:::

{{ sketch("glitch") }}

### onewire

::: {style="break-after: avoid"}
It asks a DS18B20 temperature sensor for its reading again and again, which makes 1-Wire traffic for the
{{ ref("practice/onewire", "temperature sensor") }} circuit. The OneWire library must already be on the computer (see above). The program's **Serial
Monitor** shows the temperature while the board is on the computer, with the probes off. Set the monitor to
{{ onewire.monitor_baud }} baud, or it shows nonsense.
:::

{{ sketch("onewire") }}

### When it goes wrong

- **No port appears.** The cable may only charge, or the computer may need a driver for the board's USB chip. Ask
  the seller of the board which chip it has.
- **The upload fails.** Check that the board chosen under **Tools** is the one you have, and that the port is right.
  With an older original Nano, or a Nano made by others than Arduino, also try **Tools**, then **Processor**, then **ATmega328P (Old Bootloader)**.
- **The program says it cannot find `OneWire.h`.** The OneWire library is not installed.
- **The board does nothing on the power bank.** Some power banks switch themselves off at a small load. That is a general property of such banks, not a reading of ours.
  While the bank is connected, look at the board's power light and see whether it goes out. Then disconnect the power bank
  before you handle the board.

::: {.callout .try}
With the probes off, change the word in the `MESSAGE` line of serial_uart and upload it again. Then unplug the
board from the computer, power it from the bank, and let the decoder show you your own word.
:::
