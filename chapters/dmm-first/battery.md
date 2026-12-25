{#! sources: wiki:Multimeter; wiki:Controls; src:include/openosc/settings/instrument_preferences.hpp; src:src/application/instruments/meter_keys.cpp; screenshots dmm-vdc, dmm-hold, dmm-analog, dmm-trend !#}
A battery is the best first thing to measure, and you
already know roughly what the answer should be.

**You need:** the {{ board.label }}, the red and the black test lead, and any small battery (an alkaline AA or AAA,
or a 9 V block).

1. Switch the instrument on. If the screen shows a grid with waveforms, you are looking at the
   oscilloscope: press {{ key("MODE") }} once to get the multimeter.
2. Plug the black lead into the jack marked **COM** and the red lead into the jack marked **VΩHz** (the screen calls it **V**). The
   hint at the top of the screen names the jacks of the function now selected; step 3 checks it.{% if board.front_panel is defined %} The jacks are drawn on {{ ref("tour/keys#front", "the front view") }}.{% endif +%}
3. {{ place("check") }}Before you touch the battery, check three things: the top left reads {{ says("DC") }}, the unit beside the number is
   {{ says("V") }}, and the hint at the top reads {{ says("COM+V") }}. {{ says("DC") }} alone is not enough: the current
   functions show it too. If any of the three differs, check that the red lead is in the V jack, then press {{ key("F1") }}
   until all three are right. If the unit stays A, a {{ ref("dmm-functions/clamp", "current clamp scale") }} is set: turn it off first.
4. Hold the red probe on the battery's **+** end and the black probe on its **−** end. The meter shows the voltage
   between the two tips. Neither tip has to touch earth: {{ ref("dmm-functions/dc-voltage", "DC voltage") }} explains the ground point.
5. Read the large number.

{{ shot("dmm-vdc", "The multimeter measuring DC volts. Your reading will be your battery's voltage.") }}

A fresh alkaline AA or AAA battery reads a little over 1.5 V; another kind of cell, a rechargeable one for example, reads
differently. A reading with nothing
connected does not show how much charge is left under load. A 9 V block reads a little over 9 V when new.

::: {.callout .try}
Lift both probes, put the red one on **−** and the black one on **+**, and connect them again. The number stays the same
but gains a minus sign.
The meter is telling you that the red probe is on the lower voltage. You will
use this later to find out which wire is which.
:::

### What else is on the screen

{{ says("AUTO") }}
:   The meter chooses the measuring range for you. The value next to it is the most the range you
    are on can show.

{{ says("MIN") }}, {{ says("MAX") }}, {{ says("AVG") }}
:   The lowest, highest and average reading since you started. Useful when a value wobbles.

The bar under the numbers
:   The same reading drawn as a bar. A bar reacts faster than digits, so you can see a value move
    even when the digits are a blur.

::: {.callout .jargon}
**DC** means direct current: a current that flows in one direction only. A DC voltage keeps the same polarity, like a
battery's, and DC volts is the meter function that measures it. **AC** is alternating current: a current that changes
direction many times a second, like the mains. An AC voltage changes its polarity in the same way. Batteries, USB power
and most electronics give or use DC.
:::

### Freeze the reading

Sometimes you cannot look at the screen while you hold the probes. Press {{ key("HOLD") }} and the
reading stays on the screen after you take the probes away. The green {{ says("LIVE") }} badge turns
into a red {{ says("HOLD") }} badge. Press {{ key("HOLD") }} again to go back to live readings.

::: {.shots}
{{ shot("dmm-hold", "HOLD keeps the last reading on the screen.") }}
{{ shot("dmm-analog", "The same measurement on the analog dial.") }}
:::

### Other ways to look at the same number

Press {{ key("→") }} to step through three views of the same measurement: the one above, a trend
chart and an analog dial. A fourth view, statistics on their own, is offered only when you switch off
the statistics under the reading: see {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}.
The trend chart draws the reading over the last minute, which
shows at a glance whether a battery sags when you connect something to it.

{{ shot("dmm-trend", "The trend view draws how the reading changes over time.") }}
