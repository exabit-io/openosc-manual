{#! sources: wiki:Oscilloscope; wiki:Controls; zoyi:vertical (ZT-706S manual, PDF p16); zoyi:vertical (ZT-703S manual, PDF p16); zoyi:probe (ZT-703S manual, PDF p14); zoyi:specifications (ZT-703S manual, PDF p39); src:include/openosc/acquisition/ranges.hpp; src:include/openosc/ui/scope/display_scale.hpp; src:src/ui/editors/channel_editor.cpp; locales/en.json; src:include/openosc/input/scope_scale_repeat.hpp; release:v0.23.9 !#}
Each channel has its own vertical settings. They decide how many volts one division of the grid stands for,
where the channel's zero sits on the screen, and how the input is connected. You change them with the
same keys you used in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

**What it is for.** Making a wave fit the grid so you can read it, and moving a channel up or down so that
two waves do not sit on top of each other.

**When would I use it?** The wave runs off the top or bottom of the grid. Or the wave is so small that it is
a thin line. Or you want to see channel 1 and channel 2 apart from each other.

::: {.callout .jargon}
The coupling decides which part of the signal reaches the screen. **DC coupling** shows all of it, including any
steady voltage the signal sits on. **AC coupling** blocks the steady part, so only the part that changes is drawn.
:::

### Change the volts per division

1. If the F1 card at the bottom left is not lit, press {{ key("F1") }} once to select the scale.
2. Press {{ key("↑") }} or {{ key("↓") }}. The number on the card changes, and the wave grows or shrinks.
3. Keep pressing until the whole wave fits the grid, with room above and below it.
4. Press {{ key("F1") }} again to switch to the other channel, if both are on, and to {{ says("MATH") }} when it is shown.

Holding an arrow on the Scale card repeats the step about twice a second. Each tap still takes one step at once.

The range runs from 20 mV to 10 V per division on the usual 1-2-5 steps. Under {{ menu("Settings", "Keys & tips", "Scope shortcuts", "V/div steps") }}, set to {{ says("All") }}, the keys also stop at 40 mV and 2.5 V. The probe ratio multiplies the number: with a 10:1 probe
set on the instrument, the scale shows ten times as many volts. See
{{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

### Move the wave up or down

1. If the F2 card is not lit, press {{ key("F2") }} once to select the position.
2. Press {{ key("↑") }} or {{ key("↓") }}. The wave moves up or down. The small number at the left edge that
   matches the channel moves with it.
3. Press {{ key("F2") }} again to switch to the other channel, if both are on.

The number at the left edge marks where that channel's zero is. A flat trace at zero sits on that number.

### Open the channel panel

The other settings for a channel are in its panel. Select the scale or the position, then press
{{ key("MENU") }}. The panel has these rows, from the top: {{ says("Channel") }}, {{ says("Enabled") }}, {{ says("Coupling") }},
{{ says("Probe") }}, {{ says("Scale / div") }}, {{ says("Analog zero") }}, {{ says("Invert") }}, {{ says("Trace") }} and {{ says("Digital adjustments") }}. The {{ says("Trace") }} row opens a page with {{ says("Trace brightness") }} and {{ says("Density") }}, which {{ ref("scope-controls/trace", "How the trace is drawn") }} explains. The {{ says("Analog zero") }} row is the channel's position as a number: it moves the input's zero itself, so it changes what the next captures can hold, and after a STOP it applies when you run again. The {{ says("Digital adjustments") }} row opens a page with a gain and an offset that change only the drawing: they make a trace larger or move it, while the record and the trigger stay as they are.

1. Press {{ key("MENU") }} to open the panel for the selected channel.
2. Press {{ key("↑") }} or {{ key("↓") }} to move from row to row.
3. On {{ says("Channel") }}, press {{ key("MENU") }} to choose which channel the panel edits, channel 1 or channel 2.
4. On {{ says("Enabled") }}, press {{ key("MENU") }} to switch the channel on or off.
5. On {{ says("Coupling") }}, press {{ key("MENU") }} to switch between DC and AC.
6. On {{ says("Invert") }}, press {{ key("MENU") }} to turn the trace upside down, and again to turn it back.
7. Press {{ key("F4") }} until you are back on the picture.

Turning a channel off with {{ says("Enabled") }} makes its wave disappear from the screen. Turning it back on brings it back.

### The limits of the input

The hardware input limits still apply when you change the scale: the probe ratio changes the numbers on the
screen, not the voltage the input can take. The trigger level keeps its voltage when you change the volts per
division or the position. If that voltage is no longer on the grid, the level waits at the edge until you widen
the range again.

The manufacturer's manual gives the scale for the probe ratios. With the X1 setting, the range is 20 mV
to 10 V per division. With the X10 setting, it is 200 mV to 100 V per division. The position offset is four divisions
above and below the centre.

### When it goes wrong

- **You cannot switch the last channel off.** The instrument keeps it on. The row shows the setting actually in
  use, and a message says why.
- **The wave is on the screen but off the grid.** Move it back with {{ key("F2") }} and the arrows.
- **The volts are ten times too big or too small.** Check the probe ratio against the switch on the probe, as in
  {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

::: {.callout .try}
If the F1 card is not lit, press {{ key("F1") }} once. Then press {{ key("↑") }} or {{ key("↓") }} until the wave
is about two divisions high. If the F2 card is not lit, press {{ key("F2") }} once, and move the wave so that it sits
on the grid's middle line. Note the number at the left edge, then move it again and see that the number follows the
wave.
:::
