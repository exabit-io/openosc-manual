{#! sources: circuits/circuits.yml (symbols); circuits/parts.yml (breadboard, wires, battery, hook-clip leads); tools/circuits.py (draw_symbols, tap); board:markings; board:generator_terminals (checked on the ZT-706S, not on the ZT-703S); board:observed.generator_sine; assets/generator-terminals-zt706s.svg; this manual: practice/parts, dmm-first/continuity, dmm-functions/continuity-diode, tour/jacks, safety/battery, safety/usb-not-isolated, computer/usb-modes, practice/divider !#}
A circuit here is a few parts pushed into a breadboard and joined with wires. The breadboard does most of the joining,
so before you build anything you need to know which of its holes share a connection. This section explains the
breadboard, how to read a drawing, and how the generator is connected.

**What it teaches.** Which holes of a breadboard are joined, how to find out for yourself, and how to read the drawings
in this chapter.

{{ circuit("symbols", "The symbols used in every circuit drawing. A dot is a joint. An open circle is a place to connect something, named beside it. The battery's long line is its plus end, marked +. Its red wire goes to +9 V, and its black wire goes to ground.") }}

### What you need

- A breadboard and jumper wires, as in {{ ref("practice/parts", "What to buy") }}.
- A 9 V battery with its clip. Its two bare wire ends go into the breadboard.
- The multimeter with its test leads, and the instrument with its two probes.
- For the circuits that use the generator: two hook-clip leads, one for the signal and one for the ground.

### Find which holes are joined

{{ place("holes") }}Most holes on a breadboard are joined in short runs, and the long rows at the edges carry the supply and the ground.
The pattern is not the same on every board, and a split rail or a gap in the wrong place spoils a circuit. So test your
own board before you trust it.

1. With nothing in the breadboard, turn the multimeter to the continuity function, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}. It beeps when the resistance between the leads is below
   its threshold: here, that the two holes are joined.
2. Touch the leads to two holes in the same short run, then to two holes on either side of the centre gap, and then
   to two holes in the same long rail. Write down which pairs beep and which do not.
3. Check each long rail along its length. Some boards split a rail in the middle. If yours does, a circuit that uses
   both halves needs a wire across the split.

Keep the list you wrote. Every circuit assumes the pattern you found, and the drawings show the joints as dots.

### Read the drawing

- **A dot** is a joint. Wires and parts that meet at a dot are connected.
- **An open circle** is a place to connect something: a probe, the generator's signal, a meter lead, the ground clips or
  the power bank. Each is named beside it, and the lead or clip with that name goes there.
- **The battery** is drawn with its long line as plus, and the legend marks the two ends + and −. Drawings, and this
  manual, speak of current going round the circuit from plus to minus: that is the convention, while the electrons
  themselves move from minus to plus. Neither changes which terminal is which, or how a part is connected.
  The battery's red wire goes to +9 V. A breadboard has no row marked +9 V, so use one of its long rails at the edge,
  usually the one marked + or red, and treat that rail as +9 V. Use the same rail every time, and check it against the
  drawing before the red wire goes in. The battery's black wire goes to the ground symbol.
- **Every ground symbol** is the ground row. The open circle labelled "ground clip" or "ground clips" shows where the
  clips go on that row. In the generator circuits it is labelled "ground clips, GEN ground".
- **Every part** has its name beside it, such as R1 or C1. The same name is in the parts list of the circuit.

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
holds while the generator's output reads {{ says("Off") }} too: while the output is off, the signal terminal carries a
1 kHz square, as step 1 of "Stay safe while you build" below says.

{% if board.observed is defined and board.observed.generator_sine is defined %}
Look at channel 1 first. On this model the wave runs from {{ board.observed.generator_sine.lowest }} up to about the
amplitude you set, {{ board.observed.generator_sine.setting }}. One instrument read it as
{{ board.observed.generator_sine.peak_to_peak }} peak to peak: what one instrument showed, not a specification.
{% else %}
Look at channel 1 first.
{% endif %}

Connect nothing else to the generator's output, ever.

### The small computer board

{{ place("board") }}Some circuits here use a small computer board, an Arduino Uno or Nano. Both have the same pins. A Nano sits in the
breadboard, across the centre gap, with its pins in the rows. An Uno does not fit a breadboard, so it stands beside it,
and you reach its pins with jumper wires from its sockets. Either way, run it from a USB power bank while you measure,
not from a computer. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before you connect a
computer to anything here. The sketches in {{ ref("practice/sketches", "The sketches") }} were compiled for both boards
and uploaded to an {{ sketch_test.run_on }}. That section says what was seen on the board, and what was not.

### Stay safe while you build

- Use only the 9 V battery, a USB power bank for the small computer board, or the instrument's own generator. No circuit here needs mains, and nothing from a wall socket
  belongs on a breadboard. See {{ ref("safety/battery", "Battery and charging") }}.
- The instrument's USB port is not isolated from its measurement inputs. Before you connect a computer, read
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} and {{ ref("computer/usb-modes", "USB modes") }}.
- Some parts have a side that matters: an electrolytic capacitor and an LED do not work if they are the wrong way round.

{{ place("safe") }}Every circuit in this chapter refers back to these steps. Follow them before you take out or put in a part, move a
wire, or test a circuit that has been powered with continuity, resistance, diode or capacitance:

1. Disconnect every supply the drawing shows: take the battery's clip off, unplug the small computer board's USB cable
   from the power bank or the computer, and unclip the generator's signal lead from the circuit. Switching the
   generator's output off is not enough. While the output is off, the instrument puts a 1 kHz square on the signal
   terminal, unless {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is switched off.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both meter leads in the air, select DC
   volts and check it as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Hold the meter leads across
   each capacitor in the circuit, the red one on the leg marked + if it has one, and then across the supply rails. Each
   reading must be close to 0 V.
3. If a reading is not close to 0 V, wait a minute and measure again. Where a circuit's own steps tell you to hold a
   resistor across a capacitor, do that, for the time they give, and measure again. If it still does not read close
   to 0 V, change nothing: check that every supply is really off, and stop if you cannot find why.
4. Lift both meter leads. Only now change the part or the wire, or select continuity, resistance, diode or
   capacitance.
5. When you have finished, put every part back with the supplies still off, lift the meter leads, and check the
   circuit against the drawing. Then connect the supplies as in steps 6 to 8 of "Build it" below: the battery or the
   power bank, and the generator's signal lead last. Repeat the measurement that sent you here. If it was on the
   oscilloscope, lift the meter leads and press {{ key("MODE") }} to go back to the scope first.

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

1. Check the holes you will use, as in the section above.
2. Put in the parts as the drawing shows. Push each leg all the way in: a leg that is only half in can look connected
   and is not.
3. Put the wires in one at a time, and check each against the drawing.
4. Join the ground row. Put the generator's ground lead and the probes' ground clips on it, and each probe's hook on
   the point the drawing marks for its channel. Leave the generator's signal lead off the circuit.
5. Check every part, wire, probe and clip against the drawing once more. Nothing is wired after the next step: a
   change after it starts again at "Stay safe while you build".
6. {{ place("supply") }}Now connect the supplies, and only the ones the drawing shows. A battery: its red wire to the rail for +9 V, its
   black wire to the ground row. The small computer board: its USB cable to the power bank.
7. With a battery, measure the +9 V rail. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With
   both meter leads in the air, select DC volts and check it as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then put the black lead on the ground row and the red lead
   on the rail. A battery is rarely exactly 9 V, so the reading is close to nine volts, not equal to it. If the reading
   has a minus sign, disconnect the battery at once: its wires are the wrong way round. Lift both leads when you have
   the reading.
8. Last, if the drawing shows the generator: clip its signal lead to the point marked GEN, as in "Connect the
   generator" above.

### When it goes wrong

- **Nothing happens, though every part is in.** The holes may not be joined the way the drawing assumes. Disconnect
  every supply and check for 0 V, as in "Stay safe while you build" above, then test the holes again with the
  continuity function. Put right what you find with the supplies still off, then connect them again as in steps 5 to 8
  of "Build it".
- **The trace jumps, or looks noisy.** A ground clip may not be on the ground row. Disconnect every supply as in step 1
  of "Stay safe while you build", move the clip to the ground row, and check it against the drawing. Then connect the
  supplies again as in steps 6 to 8 of "Build it", and look again.
- **A part is warm, or smells.** At once, disconnect every supply the drawing shows: take the battery's clip off,
  unplug the small computer board's USB cable, and unclip the generator's signal lead. Do not touch the warm part
  until it has cooled. Then check for 0 V as in "Stay safe while you build" above, and check that the battery is the
  right way round and that every polarised part is turned as the drawing shows. Put right what you find with the
  supplies still off, then connect them again as in steps 5 to 8 of "Build it".
- **The reading is far from nine volts.** The battery is flat, or its clip is not pressed onto its wire ends.

::: {.callout .try}
Draw the joined holes of your breadboard on paper, with the short runs, the centre gap and the rails marked. Then build
{{ ref("practice/divider", "A voltage divider") }} from the drawing and check each joint against your drawing.
:::

This section has no circuit, so it has no book citation. The circuits that follow cite the book where it teaches each one.
