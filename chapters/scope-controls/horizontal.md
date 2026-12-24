{#! sources: wiki:Oscilloscope; wiki:Performance-Profiles; wiki:Controls; src:include/openosc/acquisition/timebases.hpp; src:include/openosc/acquisition/sample_plan.hpp; locales/en.json; src:include/openosc/input/scope_scale_repeat.hpp; release:v0.23.9 !#}
The horizontal settings decide how much time the screen shows, from left to right. Time per division is the
main one. Behind it are two settings you rarely need to touch: how many numbers the instrument keeps for each
picture, and how often it takes them. They are explained here because the memory label on the screen refers
to them.

**What it is for.** Choosing how much of a signal you see at once: a few microseconds of a fast edge, or a few
seconds of a slow change.

**When would I use it.** A wave is too fast to count, so you need fewer microseconds per division. Or a change
takes longer than the screen shows, so you need more time per division.

::: {.callout .jargon}
**Sample rate** is how many voltage readings the instrument takes each second. The record's length in time is the
number of readings divided by the sample rate. A record is the block of readings kept for one picture, explained in
{{ ref("scope-first/run-stop", "Freeze and look") }}.
:::

### Change the time per division

1. If the F1 card is not lit, press {{ key("F1") }} once to select the scale.
2. Press {{ key("←") }} or {{ key("→") }}. The time on the card changes. Each press moves to the next step on
   the list of time values.
3. Watch the wave. With more time per division, one wave takes fewer divisions. With less time per division, it
   takes more.

Holding an arrow on the Scale card repeats the step about twice a second. Each tap still takes one step at once.

The range is from 10 nanoseconds to 20 seconds per division. The card shows the value after the volts, in the same line: the time
per division is the second number.

### Move the picture left or right

1. If the F2 card is not lit, press {{ key("F2") }} once to select the position.
2. Press {{ key("←") }} or {{ key("→") }}. The picture pans in time.

The setting {{ says("Pan direction") }} in Settings decides which way the arrows move. It is at
{{ menu("Settings", "Keys & tips", "Scope shortcuts", "Pan direction") }}. Its two choices are {{ says("Move waveform") }} and {{ says("Move view") }}.

### How much the instrument keeps

The {{ says("Record memory") }} is the number of readings kept for one picture across all the channels you have on. The
choices are 64K, 128K, 256K and 512K readings. Two channels on share the memory equally.

1. Press {{ key("F4") }} to open the ANALYZE panel.
2. Choose {{ says("Acquisition") }}, and press {{ key("MENU") }}.
3. Choose {{ says("Record memory") }} to set the number of readings. The same setting is also at
   {{ menu("Settings", "Device", "Performance", "Record memory") }}.
4. Press {{ key("F4") }} until you are back on the picture. One press returns you to the ANALYZE panel, not to the picture.

Above 64K readings, the {{ says("Deep memory") }} choice decides what the extra memory is used for. {{ says("Longer record") }} is
the default. It captures a longer span of time at the time per division you chose, so you can pan further. A
longer capture takes more time to finish. {{ says("Higher sample rate") }} uses the extra memory to take the readings
faster, up to the instrument's limit.

The instrument picks the sample rate from the time per division and the memory you chose. The limits for each
performance profile are in {{ ref("scope-controls/performance", "Performance profiles") }}.

The top line of the screen shows the memory label for the picture. A label such as **<512K** means the picture
used fewer readings than the 512K you allowed. The {{ says("Captured") }} row in the Acquisition part of the ANALYZE panel shows the exact
number of readings for each channel.

### When it goes wrong

- **A slow sweep takes a long time to draw.** A long capture takes longer to complete. The picture scrolls, as explained
  in {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}, only while the top line does not read {{ says("STOP") }}, {{ says("Rolling") }} is set to {{ says("Auto") }}, the trigger is in {{ says("Auto") }} mode on the {{ says("Edge") }} type,
  and the scope is at {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower.
- **The wave is cut short on the right.** Pan it with {{ key("F2") }} and the arrows. Or choose a slower time per
  division, so the whole wave fits the record.
{% if board.id == "zt703s" %}
- **The sample rate looks lower than you expect.** While the generator streams from its DAC, the highest sample
  rate of the oscilloscope is halved. See {{ ref("generator/background", "Keeping the output on") }}.
{% endif %}

::: {.callout .try}
If the F1 card is not lit, press {{ key("F1") }} once. Then press {{ key("→") }} several times to make the time per division longer. Count how many
complete waves fit across the grid, then press {{ key("←") }} the same number of times to put it back. Did
the number of waves go up or down?
:::
