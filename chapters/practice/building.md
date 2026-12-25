{#! sources: circuits/circuits.yml (symbols); circuits/parts.yml (breadboard, wires, battery, hook-clip leads); course/examples.yml (ohm-loop: the battery's voltage); tools/circuits.py (draw_symbols, tap); board:markings; board:generator_terminals (checked on the ZT-706S, not on the ZT-703S); board:observed.generator_sine; assets/generator-terminals-zt706s.svg; this manual: practice/parts, dmm-first/continuity, dmm-functions/continuity-diode, tour/jacks, safety/battery, safety/usb-not-isolated, computer/usb-modes, practice/divider !#}
{% set bt = ex("ohm-loop") %}
A circuit here is a few parts pushed into a breadboard and joined with wires. The breadboard does most of the joining,
so before you build anything you need to know which of its holes share a connection. This section explains how a
circuit of this chapter goes together, and how the generator is connected.

**What it teaches.** How the parts, the probes, the ground and the generator are put on the breadboard, in which
order, and what to do when a circuit does not work.


### What you need

- A breadboard and jumper wires, as in {{ ref("bench/kit", "What to buy") }}.
- A {{ bt.volts }} battery. Its two bare wire ends go into the breadboard.
- The instrument, with its test leads and its two probes.
- For the circuits that use the generator: two hook-clip leads, one for the signal and one for the ground.

### Find which holes are joined

Before you build anything, find out which holes of your breadboard are joined, as in {{ ref("bench/breadboard", "The breadboard") }}. Every circuit assumes the pattern you found. The usual pattern is in the figure of {{ ref("bench/breadboard", "The breadboard") }}; the pattern on your board may differ.

### Read the drawing

The drawings of this chapter are read as {{ ref("electricity/drawings", "How a circuit drawing is read") }} explains: a dot is a joint, an open circle is a place to connect something, named beside it, and every part has its name beside it, such as R1 or C1, which is also in the circuit's parts list.

### Where the ground goes

Every ground in these circuits is one connection: the ground row. The battery's black wire, the generator's ground, both
ground clips of the probes, and the meter's black lead when the drawing says so, all go there. Connect the ground row
first, and check it with the continuity function before any supply is connected.

### Connect the generator

{{ place("generator") }}The generator's output is not a socket. Under the rubber cover beside the USB socket are two bare metal terminals.
{% if board.markings.generator is defined %}The cover is marked {{ board.markings.generator }} and USB.
{% endif %}Nothing plugs in. The signal terminal is
{{ board.generator_terminals.signal }}, and the ground terminal is {{ board.generator_terminals.ground }}. A probe's hook
fits the signal terminal.
{% if not board.generator_terminals_checked %}
Nobody on this project has checked these terminals on a {{ board.label }}. Compare the drawing with your instrument
before you rely on it.
{% endif %}

![The generator's two terminals{% if board.generator_terminals_checked %} on the {{ board.label }}{% else %}, as they are on the ZT-706S{% endif %}, with the cover open.](assets/generator-terminals-zt706s.svg){alt="The two generator terminals under the cover: a round terminal with a hole, named Ground; a flat terminal with an opening, named Signal; and the USB socket."}

Use the two hook-clip leads: one from the signal terminal to the circuit, and one from the ground terminal to the ground
row. Only the hook is known to fit a terminal, so hook each lead on its terminal. Once a lead is on the signal terminal,
put channel 1's hook on the circuit's input instead: the point marked GEN, not the terminal.

The ground lead goes on with the rest of the wiring. The signal lead goes on the point marked GEN last of all: after
every part, wire, probe and clip, after the check against the drawing, and after the battery or the power bank. That
holds while the generator's output reads {{ says("Off") }} too: the signal terminal can still carry the 1 kHz
reference then, a square wave, as step 1 of {{ ref("bench/safe", "Stay safe while you build") }} says.

{% if board.observed is defined and board.observed.generator_sine is defined %}
Look at channel 1 first. On this model the wave runs from {{ board.observed.generator_sine.lowest }} up to about the
amplitude you set, {{ board.observed.generator_sine.setting }}. One instrument read it as
{{ board.observed.generator_sine.peak_to_peak }} peak to peak: what one instrument showed, not a specification.
{% else %}
Look at channel 1 first.
{% endif %}

Anything else connected to the generator's output may bring a voltage onto it, which the caution forbids ({{ ref("safety/limits", "What the inputs can take") }} shows its wording), and a second connection changes the wave you see. Connect only what the drawing shows.

### The small computer board

{{ place("board") }}Some circuits here use a small computer board, an Arduino Uno or Nano. A Nano sits in the
breadboard, across the centre gap, with its pins in the rows. An Uno does not fit a breadboard, so it stands beside it,
and you reach its pins with jumper wires from its sockets. Either way, run it from a USB power bank while you measure,
not from a computer. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before you connect a
computer to anything here. The five practice sketches in {{ ref("practice/sketches", "The sketches") }} were compiled for both boards
and uploaded to an {{ sketch_test.run_on }}. That section says what was seen on the board, and what was not.

### Stay safe while you build

Before you take out or put in a part, move a wire, or use continuity, resistance, diode or capacitance on a circuit that has been powered, follow the steps in {{ ref("bench/safe", "Stay safe while you build") }}. Every circuit of this chapter refers to them.

### Before each circuit

The instrument keeps its settings from one circuit to the next, so check these before you start, unless the circuit's
steps say otherwise:

- Every channel the drawing uses switched on. A channel left off by the last circuit shows nothing. See
  {{ ref("scope-controls/vertical", "Volts per division") }} for the channel panel and its {{ says("Enabled") }} row.
- Both channels on DC coupling, as in {{ ref("scope-controls/vertical", "Volts per division") }}.
- The probe ratio of each channel matching the switch on its probe, as in
  {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
- The edge trigger in Auto mode, and the oscilloscope running, not stopped, as in
  {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}.

### Build it

1. Check the holes you will use, as in {{ ref("bench/breadboard", "The breadboard") }}.
2. Put in the parts as the drawing shows. Push each leg all the way in: a leg that is only half in can look connected
   and is not.
3. Put the wires in one at a time, and check each against the drawing.
4. Join the ground row. Put the generator's ground lead and the probes' ground clips on it, and each probe's hook on
   the point the drawing marks for its channel. Leave the generator's signal lead off the circuit.
5. Check every part, wire, probe and clip against the drawing once more. After the next step only
   the generator's signal lead still goes on, in step 8. Any other change starts again at "Stay safe while you build".
6. {{ place("supply") }}Now connect the supplies, and only the ones the drawing shows. A battery: its red wire to the rail for +{{ bt.volts }}, its
   black wire to the ground row. The small computer board: its USB cable to the power bank.
7. With a battery, measure the +{{ bt.volts }} rail. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With
   both meter leads in the air, select DC volts with the black lead in COM and the red lead in VΩHz: the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and the hint reads {{ says("COM+V") }}, as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then put the black lead on the ground row and the red lead
   on the rail. A battery is rarely exactly {{ bt.volts }}, so the reading is close to {{ bt.volts }}, not equal to it. If the reading
   has a minus sign, disconnect the battery at once: its wires are the wrong way round. Lift both leads when you have
   the reading.
8. Last, if the drawing shows the generator: clip its signal lead to the point marked GEN, as in "Connect the
   generator" above.

### When it goes wrong

- **Nothing happens, though every part is in.** The holes may not be joined the way the drawing assumes. Disconnect
  every supply and check for 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}, then test the holes again with the
  continuity function. Put right what you find with the supplies still off, then connect them again as in steps 5 to 8
  of "Build it".
- **The trace jumps, or looks noisy.** A ground clip may not be on the ground row. Disconnect every supply as in step 1
  of "Stay safe while you build", move the clip to the ground row, and check it against the drawing. Then connect the
  supplies again as in steps 6 to 8 of "Build it", and look again.
- **A part is warm, or smells.** At once, disconnect every supply the drawing shows: unclip the generator's signal lead,
  then take the battery off and unplug the small computer board's USB cable. The warm part can burn you: leave it
  until it has cooled. Then check for 0 V as in {{ ref("bench/safe", "Stay safe while you build") }}, and check that the battery is the
  right way round and that every polarised part is turned as the drawing shows. Put right what you find with the
  supplies still off, then connect them again as in steps 5 to 8 of "Build it".
- **The reading in step 7 is not close to {{ bt.volts }}.** The battery is flat, a cell is loose in its holder, or the clip is not pressed onto the block.

::: {.callout .try}
Draw the joined holes of your breadboard on paper, with the short runs, the centre gap and the rails marked. Then build
{{ ref("practice/divider", "A voltage divider") }} from the drawing and check each joint against your drawing.
:::

This section has no circuit, so it has no book citation. Most of the circuits that follow name the place where the book teaches them.
