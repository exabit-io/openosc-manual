{#! sources: circuits/circuits.yml (glitch); tools/circuits.py (glitch facts, read from circuits/sketches/glitch/glitch.ino); course/examples.yml and course/datasheets.yml (the pin labels of the Arduino Uno R3 sheet, page 10); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: scope-first/run-stop, scope-controls/horizontal, scope-controls/vertical, scope-controls/zoom-pan, scope-trigger/modes, scope-trigger/pretrigger, scope-trigger/advanced, files/captures, safety/usb-not-isolated !#}
{% set c = circuits["glitch"].facts %}
{% set b = ex("ds-uno-r3") %}
Most pulses are the same. Now and then one is wrong: too short, or lower than a full pulse. This board makes
such pulses on purpose, so you can practise catching the odd one. The board does the work; you set the
trigger to find the fault.

**What it teaches.** How to set the trigger to catch a pulse that is too short, and one that never reaches
full height; how the pretrigger shows what came before a fault; and how to find one fault in a long record.

{{ circuit("glitch", "An Arduino Uno or Nano board. Its pins " ~ b.pin_d2 ~ " and " ~ b.pin_d3 ~ " each go through a resistor to one joining point. Channel 1 looks at that point.") }}

### What you need

{{ bom("glitch") }}

You also need both probes, the board's USB cable and a USB power bank. The bank is the only supply.

::: {.callout .safety}
A short through the instrument and the computer can damage both, and it is dangerous. The instrument's USB port is
not isolated: read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first, and run the instrument on
its battery, with its USB cable out, for every measurement here.
:::

### Build it

1. Load the sketch glitch from a computer, as in {{ ref("practice/sketches", "The sketches") }}. Then unplug the board
   from the computer, as in {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
2. Before you push a part in, follow {{ ref("bench/safe", "Stay safe while you build") }}: the board unplugged from the computer and from the power bank. Push **R1** and **R2** into the breadboard, each with one leg in one joining row.
3. Connect the free leg of **R1** to pin {{ b.pin_d2 }}, and the free leg of **R2** to pin {{ b.pin_d3 }}, with jumper wires.
4. Clip the channel 1 probe to the joining row, and its ground clip to the GND pin.
5. Connect the USB power bank to the board with its cable. The sketch runs from the bank.

### Measure it

1. Set the time per division so that a few pulses fit across the screen, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}. Set the volts per division so that a full pulse
   fills most of the screen height, as in {{ ref("scope-controls/vertical", "Vertical") }}. A pulse lasts
   {{ c.width }}, and the pulses come every {{ c.period }}. A full pulse reaches {{ c.full }}, and a runt reaches
   {{ c.runt }}.
2. Find the runt. Set the source to channel 1 first, as in {{ ref("scope-trigger/edge", "Set up an edge trigger") }}. Then set the trigger to the runt type, as in {{ ref("scope-trigger/advanced", "Runt") }}: polarity
   positive, {{ says("Low level") }} at {{ c.runt_low }}, {{ says("High level") }} at {{ c.runt_high }}, and, on the
   {{ says("Timing") }} page, time {{ says("Any") }}. The runt crosses the low level but not the high one, so the trigger fires on it. Check: the runt is
   caught, and a full pulse, which crosses both levels, is not. The two are in the first figure below.
3. Choose {{ says("Normal") }} mode, as in {{ ref("scope-trigger/modes", "The trigger modes") }}, so that the
   picture only changes when a fault happens. Faults are rare: the pattern repeats every {{ c.fault_every }},
   and inside it one pulse is a runt and one is short.
4. Show the pulses before the fault, as in {{ ref("scope-trigger/pretrigger", "Pretrigger") }}.
5. Find the short pulse. Set the trigger to pulse width, as in
   {{ ref("scope-trigger/advanced", "Pulse width") }}: polarity positive, the level at {{ c.runt_high }}, and, on the
   {{ says("Timing") }} page, time {{ says("Less than") }} with the upper limit at {{ c.width_limit }}. A pulse of {{ c.short }} is caught, and a
   normal one of {{ c.width }} is not. The short pulse is in the second figure below.
6. To look at one fault in a long record, stop the picture, as in
   {{ ref("scope-first/run-stop", "Stop and start") }}, and open Zoom & Pan, as in
   {{ ref("scope-controls/zoom-pan", "Open Zoom & Pan") }}.

{{ figure("glitch-runt", "Expected: a full pulse and a runt on one time axis, with the low and high levels of the trigger marked. The runt crosses the low level and stops below the high one. Drawn from the circuit's numbers, not measured.") }}

{{ figure("glitch-short", "Expected: a short pulse and a normal pulse on one time axis, with the upper width limit marked. Drawn from the circuit's numbers, not measured.") }}

### When it goes wrong

- **The same pulses every time, and no fault.** The trigger is on Auto. Choose Normal mode, and wait for a fault.
- **Every pulse is caught.** The high level is above a full pulse, so full pulses count as runts.
- **No runt is caught.** The low level is above the runt's height, or the high level is below the runt's height.
- **Nothing on channel 1.** The sketch is not loaded, or the power bank is off or not connected. Before you check the wiring,
  unplug the board's USB cable from the power bank and from the computer, as in
  {{ ref("bench/safe", "Stay safe while you build") }}.

::: {.callout .try}
Raise the low level until it is above the runt's height. The runts are no longer caught, and the trigger
waits for something else. Set the level back.
:::

**Read more.** {{ book("glitch") }}.
