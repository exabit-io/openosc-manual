{#! sources: circuits/circuits.yml (onewire); web:Paul Stoffregen, OneWire library, https://github.com/PaulStoffregen/OneWire (the times of the conversion and the read are computed from its code, not measured); src:include/openosc/decode/protocols/onewire.hpp (its reset and presence limits); tools/circuits.py (onewire facts, read from circuits/sketches/onewire/onewire.ino); course/examples.yml and course/datasheets.yml (the pin labels of the Arduino Uno R3 sheet, page 10); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: scope-decode/what-decoding, scope-decode/others, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-controls/horizontal, scope-controls/vertical, scope-controls/zoom-pan, files/captures, safety/usb-not-isolated !#}
{% set c = circuits["onewire"].facts %}
{% set b = ex("ds-uno-r3") %}
A DS18B20 is a temperature sensor that talks on one wire. As the OneWire library runs it, the board pulls that
wire low to start each exchange, and the sensor answers on the same wire. The board sends commands and reads back
the sensor's memory, which the library reads as the temperature. The decoder shows the traffic, as in
{{ ref("scope-decode/what-decoding", "What decoding does") }}.

**What it teaches.** How one data wire carries a conversation in both directions: the reset that starts it,
the command bytes, and the reply.

{{ circuit("onewire", "An Arduino Uno or Nano powered from a USB power bank, and a temperature sensor. The board's 5 volt pin goes to the sensor's supply leg, its ground pin to the sensor's ground leg, and pin " ~ b.pin_d2 ~ " to its data leg. A resistor holds the data wire high. Channel 1 looks at the data wire.") }}

### What you need

{{ bom("onewire") }}

You also need both probes, the board's USB cable and a USB power bank.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. The instrument's USB port is
not isolated: read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first, and run the instrument
on its battery, with its USB cable out, for every measurement here.
:::

### Build it

1. Load the sketch onewire from a computer, as in {{ ref("practice/sketches", "Load a sketch") }}. The OneWire library
   must already be on the computer (see {{ ref("practice/sketches", "Before you start: what must be on the computer") }}). Then unplug the board from
   the computer.
2. Before you push a part in, follow {{ ref("bench/safe", "Stay safe while you build") }}: the board unplugged from the
   computer and from the power bank. Hold the sensor with its flat face towards you and its legs down. Push it into the
   breadboard: its left leg goes to GND, its middle leg (the data leg) to pin {{ b.pin_d2 }}, and its right leg to 5V. The legs are
   in the figure below. A sensor
   fitted the wrong way round can get hot and be damaged. If it gets hot, at once disconnect every supply the drawing
   shows: unplug the board's USB cable, and do not touch the sensor until it has cooled.
3. Put **R1** between the row of the data leg and the 5V row.
4. Check the sensor and R1 against the drawing. Then plug the board into the computer, with the probes off, and set the
   Serial Monitor to {{ c.monitor_baud }} baud. It prints a temperature. The text "No sensor found" means the sensor did
   not answer a reset: the first one, or the second one, just before the temperature is read. Check the wiring, unplug the board, and repeat this step.
5. Unplug the board from the computer. Clip the channel 1 probe to the data row, and its ground clip to the GND pin.
6. Check the wiring against the drawing. Then connect the USB power bank to the board with its cable, last. The sketch
   runs from the bank, and the line is the one to look at, as in the measurement below.

{{ figure("onewire-sensor", "The sensor from the front, flat face towards the reader, with its three legs named left to right: GND, data, supply. Drawn, not to scale.") }}

### Measure it

1. Set the volts per division so that the whole swing of the data wire, from its low level to its high one,
   fills most of the screen, as in {{ ref("scope-controls/vertical", "Vertical") }}. Set the time per division so
   that a whole exchange fits, as in {{ ref("scope-controls/horizontal", "Time per division") }}. The reset alone
   lasts about {{ c.reset }}. Check: with two cursors on the reset of your capture, the low part is about
   {{ c.reset }}, the time the library holds the line low.
2. Set the source to channel 1 first, as in {{ ref("scope-trigger/edge", "Set up an edge trigger") }}. Then set the trigger to a pulse that is low for longer than the sensor's answer, as in
   {{ ref("scope-trigger/advanced", "Pulse width") }}: polarity {{ says("Negative") }}, the level in
   the middle of the swing, and, on the {{ says("Timing") }} page, time {{ says("More than") }} with the lower limit at {{ c.reset_limit }}.
   The sensor's answer is shorter than the limit, and the reset is at least {{ c.reset }}, so only the reset fires.
3. Choose {{ says("Normal") }} mode, as in {{ ref("scope-trigger/modes", "The trigger modes") }}. The trigger fires
   at the end of the reset, so set the pretrigger, as in {{ ref("scope-trigger/pretrigger", "Pretrigger") }}, so
   that the reset is still on the screen to the left of the trigger point. The reset and the sensor's answer are in the figure below.
4. Open the decoder with protocol 1-Wire and the data line on channel 1, as in
   {{ ref("scope-decode/others#onewire", "1-Wire") }}. Each row is one exchange, starting at a reset.
5. Read one capture at a time. The sketch sends a conversion ({{ c.skip }} and {{ c.convert }}, which asks the sensor to start
   a reading, about {{ c.convert_time }} on the wire), waits {{ c.wait }}, then reads the sensor's memory ({{ c.skip }} and
   {{ c.read }}, and {{ c.scratchpad }} bytes come back, about {{ c.read_time }}). It starts the next conversion at once, with no wait on the wire.
   These times are computed from the library's code, not measured. A capture can therefore show a read followed straight by a
   conversion. Look at one exchange at a time, starting at a reset.
6. Stop the picture if it is running: press {{ key("HOLD") }} when the top line reads {{ says("RUN") }}, {{ says("TRIG'D") }}, {{ says("AUTO") }} or {{ says("WAIT") }}, and leave {{ key("HOLD") }} alone if it already reads {{ says("STOP") }}, since a press would run the scope again. Then zoom in on one reset and the sensor's answer, as in {{ ref("scope-controls/zoom-pan", "Open Zoom & Pan") }}, skipping that section's first step, because the picture is still.
7. Save one exchange as a waveform, as in {{ ref("files/captures", "Saving a waveform") }}, to look at later on
   a computer.

{{ figure("onewire-reset", "Expected: the data line for one exchange: the reset, its low part, then the sensor's presence answer, then the command bytes. Drawn from the library's timing, not measured.") }}

**When it goes wrong.**

- **"No sensor found. Check the wiring." in the Serial Monitor.** The library's reset found no answer on the data wire. A wire
  held low, a leg against the ground row, or a sensor that stops answering before the read all give this message. Before you
  touch a leg or R1, disconnect every supply the drawing shows, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Then check the legs against the drawing and R1.
- **"Read error" in the Serial Monitor.** The check byte failed, which points to a loose leg or a missing R1. {{ c.scratchpad }} zero bytes
  after the sensor has answered give this message too. A data wire held low gives "No sensor found" instead. Disconnect the
  supplies as above, then check the legs and R1.
- **No rows in the decoder.** The data wire is not on channel 1, or the reset is not on the screen. Check the
  pretrigger.

::: {.callout .try}
Take the probe off. Plug the board into the computer, hold the sensor between two fingers, and watch the
temperature in the Serial Monitor rise. Unplug the computer before you put the probe back on.
:::

**Read more.** {{ book("onewire") }}.
