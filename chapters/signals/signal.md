{#! sources: physics: a signal is a voltage that changes with time, and information is carried in how it changes; this manual: scope-first/what-it-shows (the grid, time across and voltage up, counting divisions), scope-first/probe (the probe ratio), scope-first/first-signal, scope-measure/readouts, generator/background (the 1 kHz reference), signals/waves, signals/noise; board:observed.probe_reference (seen once on one ZT-706S); screens scope-sine and scope-square !#}
A **signal** is a voltage that changes with time, and that carries something by the way it changes: a temperature from a sensor, a number from a chip, the press of a button. The oscilloscope draws it as a picture, with time across and voltage up ({{ ref("scope-first/what-it-shows", "What the grid means") }}), so that you can ask four questions of it.

### Four questions

- **How high?** The voltage, from the lowest point to the highest: count the divisions up and multiply by the volts for one division.
- **How often?** How many times a second it repeats: count the divisions of one repeat, multiply by the time for one division, and take one over the answer.
- **What shape?** Smooth like a sine, flat-topped like a square, a single step, a burst of pulses. The shape is usually the message ({{ ref("signals/waves", "Waves and their numbers") }}).
- **How clean?** Whether the trace is thin and steady, or thickened and fuzzy by voltage nobody sent ({{ ref("signals/noise", "Noise") }}).

{{ shot("scope-sine", "A sine wave: smooth, and clean.") }}

{{ shot("scope-square", "A square wave: two levels, with quick edges between them.") }}

A signal need not repeat. A battery clipped on makes a step, a button makes a short burst, a fault makes a single spike. The picture shows these just as well, once the trigger holds still the moment you care about ({{ ref("scope-trigger/edge", "The edge trigger") }}).

### Measure it

You need the instrument and one probe.

1. Put the probe on the generator's signal terminal with the output off, and let Auto Setup find the picture ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}). This is the 1 kHz reference. Check that the probe's switch and the channel's probe ratio agree ({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).
2. Answer the questions by counting. Count the divisions between the lowest and the highest point, and multiply by the volts per division: how high. Count the divisions of one repeat, multiply by the time per division, and take one over the answer: how often. Look at the shape and at the thickness of the line.

**Check.** Your two numbers agree with the readouts {{ says("Vpp") }} and {{ says("f") }} above the grid, within the half division you can read by eye ({{ ref("scope-measure/readouts", "Automatic measurements") }}). The reference is a square wave, with a trace as thin as the screen allows. Its frequency is the figure to trust: its height is nominal. A height ten times out means that the probe's switch and the channel's ratio do not match.

### In the instrument

The signals the instrument gives itself are the reference and the generator's waves ({{ ref("generator/background", "Keeping the output on") }}).{% if board.observed is defined %} On one ZT-706S the reference read {{ board.observed.probe_reference.frequency }}, seen once.{% endif +%}

**Read more.** {{ book() }}.
