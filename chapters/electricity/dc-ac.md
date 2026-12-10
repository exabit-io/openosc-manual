{#! sources: physics: direct current keeps one direction, alternating current changes direction, and a voltage may have a steady part and a changing part; this manual: dmm-first/battery (the box DC and AC), dmm-functions/dc-voltage, dmm-functions/ac-voltage (the RMS value; whether an AC reading includes a steady part is not established there), scope-controls/vertical (the coupling box), scope-first/first-signal (the 1 kHz square and the sine of the generator), practice/rc-highpass (the steady part removed by a capacitor, and its step 4 on DC volts with the R12 sentence); board:observed.generator_sine (one ZT-706S, seen once); the figure dc-ac computed by the course tool !#}
{% set w = ex("wave-sine") %}
Direct current keeps one direction. The voltage of a battery is direct: its plus end stays plus. Alternating current changes direction many times a second, and the sine that the generator makes is one such wave. A voltage can also have both parts: a steady part, and a part that changes on top of it.

{{ figure("dc-ac", "A steady line beside a sine wave. The steady line keeps its voltage; the sine goes up and down about its middle. Computed, not measured.") }}

### The two kinds

On the multimeter, DC volts reads the steady part of a voltage. The battery is the steady case: {{ ref("dmm-first/battery", "Measure a battery") }} measures it with DC volts. AC volts reads the size of a wave, and the number it shows is the RMS value, as {{ ref("dmm-functions/ac-voltage", "AC voltage") }} explains. Whether the AC reading also counts a steady part is not established for this meter.

A sine wave of {{ w.peak }} peak, at {{ w.frequency }}, has a peak-to-peak height of {{ w.peak_to_peak }}, an RMS value of {{ w.rms }} and a period of {{ w.period }}. These are worked out from the shape, not measured.

### The steady part and the changing part

On the oscilloscope, the coupling decides which part of a signal is drawn. With DC coupling the picture shows the whole voltage, including any steady part. With AC coupling the steady part is taken away, so the wave is drawn around the zero line, as {{ ref("scope-controls/vertical", "Coupling") }} explains. A capacitor in series does the same to a steady level: {{ ref("practice/rc-highpass", "A high-pass filter") }} shows it.

{% if board.observed is defined %}On one ZT-706S, a sine set to {{ board.observed.generator_sine.setting }} read from {{ board.observed.generator_sine.lowest }} up to {{ board.observed.generator_sine.peak_to_peak }} peak to peak, so it never went below zero. That is one reading, taken once, and it is not a specification.{% endif +%}

### Measure it

You need the battery and the generator. Connect channel 1's probe to the generator's signal terminal, as in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select DC volts, and check the three things: {{ says("DC") }} at the top left, {{ says("V") }} beside the number, and {{ says("COM+V") }} in the hint. Put the black lead on the battery's minus and the red lead on its plus. Read the number. Lift both leads.
2. Set the generator to a sine at 1 kHz, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on. Look at channel 1 with DC coupling. {% if board.id == "zt703s" %}On the ZT-703S, channel 1 should sit above zero, because the wave has a steady part.{% else %}On the ZT-706S, channel 1 should stand on the zero line and not go below it.{% endif +%}
3. Switch channel 1 to AC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}. The wave moves so that it is drawn around the zero line.
4. Check that the two views are of one wave. The peak-to-peak height is the same in both coupling views, and only the position moves. The distance the wave moved is its steady part.
5. Check the steady part a second way. Leave the probe where it is, press {{ key("MODE") }} for the multimeter, and select DC volts with the three checks. Put the black lead on the generator's ground terminal, and the red lead on the signal terminal, as in {{ ref("practice/rc-highpass", "A steady level disappears") }}. The reading is the steady part of the sine. The meter and the probes are on one circuit here, with one common, and the meter's leads are never on a second circuit. Lift both leads and press {{ key("MODE") }} to go back to the scope.

**Read more.** {{ book() }}.
