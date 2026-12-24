{#! sources: physics: the sine wave as the height of a point going round a circle at a steady speed; period T and frequency f = 1 ÷ T; peak, peak to peak, average and RMS of a sine (RMS = peak ÷ √2) and of a pulse train (average = high level × duty); this manual: scope-first/what-it-shows (the grid, peak to peak, period, frequency), scope-measure/readouts (f, T, Vpp, Avg, RMS, AC RMS, Duty), dmm-functions/ac-voltage (RMS), generator/waveforms, generator/background (the 1 kHz reference), scope-first/first-signal; board:observed.generator_sine and board:observed.probe_reference (each seen once on one ZT-706S); course/examples.yml (wave-sine, wave-square); figure wave-numbers; screens scope-sine, scope-square, scope-triangle !#}
{% set w = ex("wave-sine") %}
{% set q = ex("wave-square") %}
{% if board.observed is defined %}{% set z = ex("wave-seen") %}{% endif %}
A **wave** is a voltage that rises and falls and repeats. Its shape says how it moves, and a handful of numbers say how big and how fast.

### The shapes

A **sine wave** is the smooth curve you get from the height of a point going round a circle at a steady speed: it climbs, flattens at the top, falls, flattens at the bottom, and starts again. A mass on a spring swings this way. Not every smooth repeating wave is a sine, but any repeating wave can be built by adding sines, whose frequencies are whole multiples of its own, and a steady level. The sine is the generator's first shape.

{{ shot("scope-sine", "A sine wave on the oscilloscope, a picture made on a computer.") }}

A **square wave** jumps between two levels and stays on each. A **triangle wave** climbs at a steady rate and falls at a steady rate. The generator makes all three ({{ ref("generator/waveforms", "Waveform and frequency") }}).

{{ shot("scope-square", "A square wave on the oscilloscope, a picture made on a computer.") }}

{{ shot("scope-triangle", "A triangle wave on the oscilloscope, a picture made on a computer.") }}

### The numbers

{{ figure("wave-numbers", "A sine wave with its period, its peak, its peak to peak and its RMS marked, computed.") }}

- **Period** is the time of one whole wave, and **frequency** is how many waves there are in a second: frequency is one divided by the period. A sine of {{ w.frequency }} has a period of {{ w.period }}.
- **Peak** is the highest the voltage gets, measured from the middle. **Peak to peak** is from the lowest point to the highest, twice the peak for a sine: {{ w.peak }} and {{ w.peak_to_peak }} in the figure. {% if board.id == "zt706s" %}On the generator's Params panel the **Amplitude** row sets the whole height, peak to peak, not the peak.{% else %}On the ZT-703S, for a sine, the **Amplitude** row of the generator's Params panel shows the whole height too, peak to peak, as an estimate worked from the DAC codes ({{ ref("generator/level-dac", "Output level") }}).{% endif +%}
- **Average** is the level the wave sits on, the voltage you would get by smoothing it. A sine centred on zero averages zero; a wave that stands on a steady level, a **DC offset**, averages that level. A square wave from zero to {{ q.high }} at a duty of {{ q.duty }} averages {{ q.average }}: the high level times the share of the time it is high.
- **RMS** is the steady voltage that would heat a resistor as much as the wave does. For a sine centred on zero, of peak $V_{\mathrm{peak}}$, it is

  $$V_{\mathrm{rms}} = \frac{V_{\mathrm{peak}}}{\sqrt{2}}$$

  about 0.7 of the peak: {{ w.rms }} for {{ w.peak }}. If the wave stands on a DC level $V_{\mathrm{dc}}$, the RMS with the level included is

  $$V_{\mathrm{rms}} = \sqrt{V_{\mathrm{dc}}^2 + \frac{V_{\mathrm{peak}}^2}{2}}$$

  and the **AC RMS**, with the level taken out, is still $V_{\mathrm{peak}}$ divided by $\sqrt{2}$. The meter's AC volts is meant to show the RMS of a centred sine ({{ ref("dmm-functions/ac-voltage", "AC voltage") }}); what it shows for a wave on a level we have not measured.

### Measure it

You need the instrument and one probe.

1. Put the probe on the generator's signal terminal with the output off, and let Auto Setup find the picture, as in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. That is the 1 kHz reference. Read its period by counting divisions ({{ ref("scope-first/what-it-shows", "What the grid means") }}), then its frequency from the readout, {{ says("f") }}.
2. Show the duty ({{ ref("scope-measure/readouts", "Choose the readouts") }}) and read it.
3. Set the generator to a sine at the same frequency and switch its output on ({{ ref("generator/waveforms", "Waveform and frequency") }}). Show {{ says("Vpp") }} and {{ says("AC RMS") }} on channel 1, and read both.

**Check.** The frequency readout agrees with one divided by the period you counted. The reference, a square wave, {% if board.observed is defined %}read a duty of {{ board.observed.probe_reference.readout_duty }} on the one instrument we looked at{% else %}should read a duty of about half{% endif %}. For the sine, the AC RMS divided by the peak to peak is

$$\frac{ {{ w.rms | tex }} }{ {{ w.peak_to_peak | tex }} }$$

about 0.35, whatever height the generator gives: a height we know only as nominal. The reference's frequency is the known quantity; its height is not.

### In the instrument

The readout list is in {{ ref("scope-measure/readouts", "Automatic measurements") }}: frequency, period, peak to peak, the average, the RMS with the average included, and the AC RMS with it taken out.{% if board.observed is defined %} On one ZT-706S the reference read {{ board.observed.probe_reference.frequency }}, and a sine set to {{ board.observed.generator_sine.setting }} read {{ board.observed.generator_sine.peak_to_peak }} peak to peak at {{ board.observed.generator_sine.frequency }}. We saw each once, with no standard to compare them with. That sine stood on a level: its lowest point was {{ board.observed.generator_sine.lowest }}, so its middle sat at about {{ z.level }}, its AC RMS was about {{ z.ac_rms }} and its RMS with the level included about {{ z.total_rms }}, worked from that one reading.{% endif +%}

**Read more.** {{ book() }}.
