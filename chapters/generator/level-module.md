{#! sources: wiki:Signal-Generator; board:observed (generator_sine, one ZT-706S, read by a second one); wiki:Supported-Devices; src:include/openosc/generator/capabilities.hpp; src:include/openosc/generator/module_wave.hpp; src:src/generator/module_wave.cpp:20-31; src:src/ui/editors/generator_editor.cpp; locales/en.json; screenshot generator-params-706 !#}
On the ZT-706S, the output level is an amplitude: the height of the wave, set in volts. You set it in steps of
0.1 V. The instrument shows the amplitude on the Params panel and in the Params card, and the figures on the screen
are the module's nominal values.

{{ board.status }}

**What it is for.** Setting how tall the output wave is, so that a circuit gets the size of signal you want.

**When would I use it.** You need a particular input level for a circuit or a probe check, rather than just any
signal.

{{ shot("generator-params-706", "The PARAMETERS panel of the generator on the ZT-706S. Amplitude reads 3.0 V (max 5.0) nominal.") }}

::: {.callout .jargon}
{{ says("Amplitude") }} is the height of the wave, from its lowest point to its highest, set in volts. The amplitude on the screen
is the nominal figure for the module.{% if board.observed is defined and board.observed.generator_sine is defined %} One
measurement: one ZT-706S was set to a 1 kHz sine of {{ board.observed.generator_sine.setting }}, and a second ZT-706S read
it as {{ board.observed.generator_sine.peak_to_peak }} peak to peak, from {{ board.observed.generator_sine.lowest }} up,
with only its X10 probe as the load. That is what one instrument did, not a specification.{% endif %} Read the true size
from the oscilloscope.
:::

### Set the amplitude

1. Press {{ key("F3") }} to open the Params panel.
2. Choose the {{ says("Amplitude") }} row with {{ key("↑") }} or {{ key("↓") }}.
3. Press {{ key("MENU") }} to start editing the number.
4. Press {{ key("←") }}, {{ key("→") }}, {{ key("↑") }} or {{ key("↓") }} to step the value. Each step is 0.1 V.
5. Press {{ key("MENU") }} to keep the value. Press {{ key("F4") }} to put back the value you had before.

The amplitude can be set from 0 V to 5 V. The limit depends on the shape, and the Amplitude row shows the highest value
for the shape as the max figure next to it. A sine can go to 5 V only below 1 MHz. Triangle, half sine and positive sine
go to 5 V below 1 MHz and to 4 V from 1 MHz up. Sawtooth is limited to 4 V. A square wave can go to 5 V.

{% if board.observed is defined and board.observed.generator_sine is defined %}
### Where the wave sits

A wave has a lowest point and a highest point. Its **peak-to-peak** height is the highest voltage minus the lowest:
the size the amplitude sets. Its **DC offset**, also called its DC component, is its average voltage over one whole cycle,
which can be above or below 0 V: the steady part the wave rides on, and the part that AC coupling takes away.

For a wave that has the same shape above and below its middle, such as a sine, the average is the point halfway
between the lowest and the highest. For a wave that does not, the halfway point is not the average. A pulse that is
high for only a short part of each cycle spends most of the cycle at its lowest point, so its average lies much nearer
its lowest point than its middle. {{ ref("practice/pwm#average", "A voltage made from pulses") }} works out the
average of such a wave from its duty.

On the one ZT-706S measured for this manual, the 1 kHz sine set to {{ board.observed.generator_sine.setting }} did not
swing around 0 V. A second ZT-706S read it with only its X10 probe as the load. Its lowest point was
{{ board.observed.generator_sine.lowest }}, and its highest point was its peak-to-peak height,
{{ board.observed.generator_sine.peak_to_peak }}, above that. A sine has the same shape above and below its middle, so
its average, its DC offset, was halfway up: half that height above 0 V. That is what one instrument did, not a
specification. To see this yourself, look at the output on channel 1 with DC coupling: the whole wave sits above the
zero line. With AC coupling the steady part is taken away and the wave is drawn around the zero line, as
{{ ref("scope-controls/vertical", "Volts per division") }} explains. Read the lowest and highest points of your own
instrument from the oscilloscope before a circuit depends on them.

{% endif %}
### The highest sine depends on the amplitude

The module cannot make every sine at every amplitude. The higher the amplitude, the lower the highest sine
frequency. These are the module's nominal figures, which the OpenOSC maintainer has not measured:

| Amplitude | Highest sine frequency |
| --- | --- |
| 3.0 V or less | 10 MHz |
| 3.5 V | 9.52 MHz |
| 4.0 V | 6.90 MHz |
| 5.0 V | 995 kHz |

If the amplitude is above the limit for the frequency you have set, the instrument lowers the amplitude to the limit and
says so with the note {{ says("Amplitude clamped to shape limit") }}.

### Duty

The Duty row is on the Params panel, for a square wave. The steps are in
{{ ref("generator/waveforms", "Waveform and frequency") }}.

### When it goes wrong

- **The amplitude is smaller than you set.** The note {{ says("Amplitude clamped to shape limit") }} may be on the
  screen. The frequency you chose is too high for that amplitude. Lower the frequency or the amplitude.
- **The wave on the oscilloscope is not the size the screen says.** The screen figure is nominal. Measure the wave
  on the oscilloscope, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

::: {.callout .try}
Set a sine at 1 kHz and an amplitude of 1.0 V. Look at its height on the oscilloscope, then set 2.0 V and look again.
The second wave should be taller than the first.
:::
