{#! sources: release:v0.23.28; release:v0.23.29; release:v0.24.2; src:src/ui/scope/phosphor.cpp; src:src/ui/scope/traces.cpp; include/openosc/ui/scope/options.hpp !#}
The trace is the drawing of the wave on the grid. It can be drawn as a line through the samples, as separate dots, or as the
range of values in each column. It can also be shaded to show how often the signal reached each place.

**What it is for.** Seeing a wave in the way that suits it: the separate samples of a fast signal, the full range of a noisy
one, or the places where a signal spends most of its time.

**When would I use it?** A line hides the samples, so you cannot count them: choose Points. A noisy signal looks like a solid
band: choose Envelope, or Density. Something that happens only in a few records, such as a glitch now and then, is a case for
Colors, which counts over recent records. A signal you want to see inside one acquisition is a case for a Phosphor mode.

### Where the settings are

- The style is at {{ menu("Analyze", "Display", "Trace") }}, on the row {{ says("Trace style") }}. The same page has
  {{ says("Samples") }}, {{ says("Interpolation") }}, {{ says("Average") }}, {{ says("Peak hold") }} and {{ says("Glow") }}.
- The density is set for each input at {{ menu("Channel", "Trace") }}: {{ says("Density") }}, with {{ says("Density duration") }}
  and {{ says("Density color") }} where they apply, and {{ says("Trace brightness") }}.

### The three styles

- **{{ says("Vectors") }}** is the usual one. A line joins each sample to the next. It is the default.
- **{{ says("Points") }}** draws one dot for each sample. At a fast time per division or a high zoom, the dots leave gaps between
  them, so you can count the samples in each cycle. Zoom out, or slow the time per division, to see the wave as a continuous
  line again.
- **{{ says("Envelope") }}** draws, for each column of the grid, the highest and the lowest sample in it. A fast or noisy signal
  then shows as a band, and a brief spike shows as a thin tip that a line might skip.

### Density

Density shades the trace by how often each place on the grid was reached. Colors and Mono count over recent records; the
Phosphor modes grade one acquisition at a time. It is off by default. Its choices are:

- {{ says("Colors") }}: heat colours, from the places reached least to the places reached most.
- {{ says("Mono") }}: one colour, in brighter and darker shades.
- {{ says("Phosphor") }}, {{ says("Phosphor auto") }} and {{ says("Phosphor soft") }}: the phosphor modes.

The phosphor modes work in the Y-T view and in Y-T plus FFT.

- {{ says("Phosphor") }} brightens the parts of the trace where more samples landed in the same acquisition. On a pulse train,
  the level the signal spends longer at appears brighter.
- {{ says("Phosphor auto") }} goes back to the ordinary trace when single cycles are easy to see.
- {{ says("Phosphor soft") }} emphasises the middle of a noisy band and keeps outliers faintly visible. On a square wave or a pulse
  train it shows the two levels, with the transitions faint.

{{ says("Density duration") }} appears for {{ says("Colors") }}: it sets how long old records still count. {{ says("Auto") }}
follows {{ says("Persistence") }} ({{ ref("scope-measure/xy-reference", "Persistence") }}), or 1 s when Persistence is off; the other choices are fixed times. {{ says("Density color") }}
appears for {{ says("Mono") }} and the three phosphor modes: it sets the colour of the shading.

Averaging takes priority over the phosphor modes. With {{ says("HD mean") }} set on {{ says("Samples") }}, or frame averaging
on {{ says("Average") }}, both on the same page, the trace keeps its normal drawing, and the phosphor modes do not change it.

::: {.callout .try}
Set {{ says("Density") }} to {{ says("Phosphor") }} on the test signal, then press {{ key("HOLD") }}. The frozen picture is one
acquisition, so you can change the mode between {{ says("Phosphor") }}, {{ says("Phosphor auto") }} and
{{ says("Phosphor soft") }} and compare them on the same wave.
:::

### What can go wrong

- **The trace is one plain colour.** Density is off by default. Choose {{ says("Colors") }}, {{ says("Mono") }} or a phosphor
  mode in {{ menu("Channel", "Trace") }}.
- **The wave is drawn as separate dots.** That is {{ says("Points") }} at a fast time per division or a high zoom, not a fault.
  Zoom out or slow the time per division to see a line.
- **Old shading stays on the screen.** While {{ says("Density duration") }} is {{ says("Auto") }}, the shading lasts as long as
  {{ says("Persistence") }} is set. Choose a shorter fixed duration, or a shorter persistence.
