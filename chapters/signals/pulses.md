{#! sources: physics: duty is the width divided by the period, and the average of a pulse train is its duty times its height; the rise time of an RC edge is about 2.2 times the time constant; this manual: scope-first/what-it-shows, scope-measure/readouts (the Duty readout), scope-measure/cursors, generator/waveforms ("Set the duty of a square wave"), scope-trigger/advanced (pulse width, rise time), practice/rc-step (rise time), practice/glitch (runts), practice/pwm (a voltage made from pulses), scope-first/first-signal; course/examples.yml (wave-square); figure pulse-numbers; screen scope-pulses (the firmware's screen test, pictured on a computer); board:observed.probe_reference.readout_duty (the 1 kHz reference's duty, read once on one ZT-706S) !#}
{% set sq = ex("wave-square") %}
{% set fw = ex("firmware") %}
A **pulse** is a voltage that steps up, stays up for a time, and steps down again. A **pulse train** is a run of pulses at a steady rate. The square wave of {{ ref("signals/waves", "Waves and their numbers") }} is a pulse train with equal halves.

### A pulse and its four numbers

{{ figure("pulse-numbers", "A pulse train with its width, period, duty, and the rise and fall between a tenth and nine tenths of the height, computed.") }}

Four numbers describe a pulse train:

- **Width:** the time the pulse stays high.
- **Period:** the time from the start of one pulse to the start of the next.
- **Duty:** the width as a share of the period, which is:

  $$\frac{\text{width}}{\text{period}}$$
- **Rise and fall:** the time an edge takes to climb from a tenth of the height to nine tenths, and to fall back the same way.

### A pulse train, worked out

A pulse train with a height of {{ sq.high }} at a frequency of {{ sq.frequency }} has a period of {{ sq.period }}. At a duty of {{ sq.duty }} it is high for that share of each period. Its average is the duty times the height: {{ sq.average }}. The average is the level that a smoothing filter settles to, as {{ ref("practice/pwm", "A voltage made from pulses") }} shows.

A slow edge does not change the width or the period. It changes only how long the edge takes. An RC circuit slows every edge: the rise time is about 2.2 times the time constant, so a bigger resistance or a bigger capacitance makes the edge slower ({{ ref("practice/rc-step", "A capacitor charging through a resistor") }}). A pulse that is too short to reach its full height is a runt, and {{ ref("practice/glitch", "Faults on purpose: runts and short pulses") }} makes one on purpose. The trigger can be set to find a pulse by its width, a runt, or its rise time: {{ ref("scope-trigger/advanced", "Pulse width") }} and {{ ref("scope-trigger/advanced", "Rise/fall time") }} show how each is set.

{{ shot("scope-pulses", "A pulse train on the oscilloscope. The picture is made on a computer by the firmware's screen test, not taken from an instrument.") }}

### Measure it

You need the 1 kHz reference of the instrument, which is a square wave on the signal terminal while the generator output is off, and the generator itself. The reference gives the duty. The period and the width are both read from the generator's own wave, on one trace.

1. With the generator output off, hook the channel 1 probe on the signal terminal. The square wave there is the 1 kHz reference. Set the probe and the channel as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
2. Read the duty from the Duty readout.{% if board.observed is defined %} On one ZT-706S it read {{ board.observed.probe_reference.readout_duty }}.{% else %} We have not read the reference of the ZT-703S.{% endif +%}
3. Set the generator to a square wave at {{ fw.reference_hz }}, the reference's own frequency, and at a duty of {{ sq.duty }}, as {{ ref("generator/waveforms", "Set the frequency") }} and {{ ref("generator/waveforms", "Set the duty of a square wave") }} show, and switch its output on. The channel 1 probe on the signal terminal shows the new train.
4. Read the period on that trace. Put one time cursor on the rising edge of one pulse and the other on the rising edge of the next, as {{ ref("scope-measure/cursors", "Measure with time cursors") }} shows. The distance between them is the period.
5. Measure the width on the same trace. Put one time cursor on the rising edge of that pulse and the other on its falling edge. The distance between them is the width.

The check: the width divided by the period, from steps 4 and 5, should agree with the duty the generator was set to and with the Duty readout on that trace, within the readout's last figure. If the two disagree, the cursors are on the wrong edges: look at the picture again before you change the duty.

**Read more.** {{ book() }}.
