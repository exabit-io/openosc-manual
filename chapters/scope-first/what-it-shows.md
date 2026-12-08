{#! sources: wiki:Oscilloscope; src:include/openosc/ui/scope/plot_frame.hpp; src:include/openosc/acquisition/measurements.hpp; locales/en.json; screenshot scope-first-look !#}
A wave on the screen is a picture of a voltage changing over time. Two numbers turn the picture into
measurements: how many volts one division of the grid stands for, and how much time one division stands
for. Count the divisions, then multiply. You can do this before you use any automatic measurement, and
it tells you whether an automatic reading makes sense.

**What it is for.** Reading how big a wave is, from its lowest point to its highest, and how long one
complete wave takes.

**When would I use it.** You connect a circuit to the instrument and see a wave. You want to know
roughly how big it is and how fast it repeats, without setting up any menus.

{{ shot("scope-first-look", "The oscilloscope screen. The yellow trace is channel 1 and the blue trace is channel 2. The grid is behind them.") }}

The grid has ten divisions across and eight up and down. Each division is one box of the grid. With {{ says("Square grid") }}
on, the grid has ten across and five up and down, so each division is square.
The menus say {{ says("Scale / div") }} for the volts and {{ says("Time / div") }} for the time: one division up is so many
volts, and one division across is so many seconds.

::: {.callout .jargon}
**Peak to peak** ({{ says("Vpp") }}) is the height of a wave: the distance from its lowest point to its highest.
**Period** is the time one complete wave takes. **Frequency** is how many complete waves happen in one
second. It is one divided by the period.
:::

### Read the height

1. Look at the card at the bottom left, the one under {{ key("F1") }}. Its title reads Scale CH1, and its
   lower line holds the scale.
   The first number is the volts for one division up. The second number is the time for one division across.
   In the picture the line reads {{ says("500mV 200us") }}.
2. Find the highest point of one wave and its lowest point.
3. Count the divisions between those two points. Estimate to half a division.
4. Multiply the divisions by the volts per division. The answer is the peak-to-peak voltage, the height of
   the wave.

In the picture, the yellow wave is a little over one and a half divisions high. At 500 mV a division, that is
about 0.8 V. The picture comes from a simulator, so use it for practice. Your own signal gives its own
number.

### Read the time

A single wave is often a small part of a division, so count several waves at once.

5. Pick one point on a wave, such as the place where it crosses the middle line going up. Count the waves
   from there to the same point on a later wave, five waves on, for example.
6. Count the divisions between those two points. Estimate to half a division.
7. Divide the divisions by the number of waves. The answer is the divisions for one wave.
8. Multiply that by the time per division. The answer is the period: the time for one complete wave. Divide 1 by
   the period to get the frequency. A period of 0.5 milliseconds gives 1 divided by 0.0005 seconds, which is 2000 waves a second.

### What else is on the grid

The small yellow triangle at the top of the grid marks the trigger point in time. The yellow arrow at
the right edge marks the trigger level. The trigger is what tells the instrument where to start each
picture. It is explained in {{ ref("scope-trigger", "Trigger") }}.

The numbers **1** and **2** at the left edge mark where each channel's zero level sits. Moving that
zero is covered in {{ ref("scope-controls/vertical", "Volts per division") }}.

The two boxes at the top of the screen show readings for each channel. {{ says("f") }} is the frequency and
{{ says("Vpp") }} is the peak-to-peak height. This picture shows a dash in both boxes. Those readings are
explained in {{ ref("scope-measure/readouts", "Readings on the screen") }}.

### When it goes wrong

- **Part of the wave is cut off** at the top or bottom of the grid. The wave is bigger than the scale
  can show, so you cannot count its height. If the F1 card is not lit, press {{ key("F1") }} once. Then press
  {{ key("↑") }} or {{ key("↓") }} until the whole wave fits.
- **The wave is a thin line along the middle.** The scale is too large for the wave. If the F1 card is not lit,
  press {{ key("F1") }} once. Then press {{ key("↑") }} or {{ key("↓") }} until the volts-per-division number on
  the card is smaller.

::: {.callout .try}
If the F1 card is not lit, press {{ key("F1") }} once to select the scale. Then press {{ key("←") }} and
{{ key("→") }} to change the time per division. Before you press them, predict this: when the time per division goes up, will more
waves or fewer waves fit across the grid? Count the waves before and after to check.
:::
