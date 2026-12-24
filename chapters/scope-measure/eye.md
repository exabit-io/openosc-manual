{#! sources: docs/EYE_DIAGRAM.md; src:include/openosc/ui/scope/eye.hpp (BandwidthHz); src:src/ui/scope/eye.cpp (at least eight edges in a record, the crossing within 3 % of a bit); src:src/application/instruments/analyze_keys.cpp (Analyze, Eye diagram: the view, the channel); src:src/application/instruments/scope_keys.cpp (REL, the next readings); locales/en.json; screenshots meas-eye, meas-eye-uart; the shape of an eye and what closes it, stated generally !#}
{#! open: The eye diagram: we have not used it on an instrument. What it shows is from the firmware's guide, its source and the pictures its own screen test draws. !#}
A digital line carries bits: a high or a low level for a fixed time, then the next one. An **eye diagram** cuts the
signal into pieces of that length and lays thousands of them on top of each other. Where every bit is clean, the
pieces fall on the same few lines, and an empty space stays open in the middle. That space is the eye. Where levels
vary or edges come early and late, the lines spread, and the eye closes.

{{ shot("meas-eye", "An open eye on a data line at 10 Mb/s. The firmware's own screen test drew it, from a signal it makes up: it is not the instrument's test signal, and not taken from an instrument. Red is where most traces run, blue where few do. The red outline in the middle is a mask, and PASS says that no trace crossed it.") }}

**For:** finding out why a data line loses bits now and then. One bit on the ordinary screen looks right; the one bad
bit in ten thousand is what makes the errors, and the eye keeps it on the screen. Use it on a long cable, on a line
whose edges look slow, or on a serial line between two boards whose clocks may differ.

::: {.callout .jargon}
The length of one bit is a **unit interval**, written **UI**. At 1 Mb/s one UI is 1 µs. The eye gives times as a part of
it: 0.1 UI is a tenth of a bit. **Jitter** is how far an edge comes from the moment it should come.
:::

### How to read the shape

- **Tall and wide open.** A receiver that looks at the middle of the bit finds a clear high or low every time.
- **Low, with thick lines at the top and bottom.** The levels vary: noise, a weak driver, or echoes on a cable without a
  resistor at its end.
- **Narrow, with thick crossings at the sides.** The edges come early and late: jitter, or a sender and a receiver whose clocks differ.
- **Rounded, with edges that take most of the bit.** Something slows the edges: too much capacitance, a pull-up resistor
  that is too large, or a probe set to X1.
- **The crossing above or below the middle.** High bits last longer than low ones, or the other way round.

### Your first eye

The instrument's own test signal is enough to try it. It is a square wave, so to the eye it is a line that sends high, low,
high, low.

1. Put the test signal on channel 1, as in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}.
2. Press {{ key("F1") }} until the Scale card names channel 1.
3. Press {{ key("F4") }}. {{ says("Analyze") }} opens.
4. Go down to {{ says("Eye diagram") }} and press {{ key("MENU") }}. The view changes at once, and the settings of the eye
   open in front of it.
5. Press {{ key("F4") }} until the menus are closed.

Now the grid shows the eye. The strip under it gives the bit rate that the instrument found, the samples in each bit,
the number of bits laid over each other so far, and the time per division of this view. Each half of the square wave
counts as one bit, so a 1 kHz square reads 2 kb/s.

A square wave has an edge at the end of every bit. A line that carries real data also has bits that follow one of
their own kind. They run straight on, and draw the lines above and below each crossing that you see in the picture above.

To leave, choose {{ menu("Analyze", "Display", "View") }} and take {{ says("Y-T") }}, the ordinary view.

### The readings above the grid

They stand where the measurements stand in the ordinary view. {{ key("REL") }} turns between two pages.

| Reading | What it says |
| --- | --- |
| H | Height: the opening between the two levels, in volts. 0 means closed. |
| W | Width: the opening from side to side, in UI. |
| J | Jitter, as an average (RMS). |
| Q | How far the levels stand apart, compared with how much they vary. Larger is better. |
| tr, tf | How long an edge takes to rise and to fall, from 10 % to 90 % of the way. |
| X | Where the edges cross, in percent of the height between the levels. 50 % is the middle. |
| Jpp | Jitter from the earliest edge to the latest. |

{{ shot("meas-eye-uart", "The second page of readings, on a serial line. The sign < marks a value that is an upper limit, because the edges are faster than the samples can follow. Baud says that the line runs 1.5 % faster than the rate that was set.") }}

The height leaves out the spread of each level. With $\sigma$ the standard deviation, a measure of that spread:

$$H = (V_{\mathrm{high}} - 3\sigma_{\mathrm{high}}) - (V_{\mathrm{low}} + 3\sigma_{\mathrm{low}})$$

The width is what the jitter leaves of one bit:

$$W = 1 - \frac{J_{\mathrm{pp}}}{\mathrm{UI}}$$

**<** before a value means "at most this", **>** means "at least this". Both appear when an edge takes less time than two samples.
Shorten the time per division, and the instrument samples faster.

### What the eye cannot tell you {.checks}

- **Fast lines.** The inputs pass signals up to about 50 MHz. Up to 20 or 25 Mb/s the eye shows the line; above that it
  shows mostly the instrument, and the text {{ says("Above the input bandwidth") }} appears.
- **The probe counts.** Set it to X10. At X1 a probe passes only a few megahertz and rounds every edge.
- **It proves no standard.** The makers of USB, Ethernet and other buses publish eye tests with their own masks and
  equipment. This view holds none of them. It shows whether a line is good or poor, and whether a change made it better.
- **Too few bits.** The record must hold at least eight edges. {{ says("Too few bits: lengthen the time/div") }} says so.

{{ ref("scope-measure/eye-settings", "Eye diagram: the clock, the window and the masks") }} has every setting and every message.
