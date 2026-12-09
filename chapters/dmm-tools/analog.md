{#! sources: wiki:Multimeter; src:src/ui/components/analog_dial.cpp; src:src/application/instruments/layout_keys.cpp; src:src/ui/editors/meter_properties.cpp; screenshots dmm-analog, dmm-analog-negative; release:v0.23.7 !#}
The **analog dial** shows the reading as a needle sweeping across a scale, like the dial of an older meter. The digits
are still there, underneath, so you lose nothing by looking at the dial. What the needle adds is movement: you see the
direction and the size of a change before you can read the number.

**You need:** the {{ board.label }}, the test leads, and a part you want to adjust or check, such as a variable resistor
(a trimmer) in a small circuit.

### When you would use it

Use the dial when you are adjusting something and want to see which way it moves. Two common jobs suit it:

- **Peaking**: turning a part to find its highest value. The needle climbs as you approach the peak, and falls as you pass
  it. Watch the needle rather than the digits.
- **Nulling**: turning a part to find zero. Zero is at the low end of the scale, on the left, so the needle swings
  towards the left and rests at the end when you have reached it.

### How to show the dial

Press {{ key("→") }} until the dial appears, or choose **Analog** in {{ menu("Measurement", "Display") }}, the second row of the Measurement list. The Display
row lists the views in the order Primary, Statistics (only when its setting is off), Trend and Analog.

{{ shot("dmm-analog", "The analog dial: a red needle on the scale of the range it is on. MIN, MAX and AVG sit between the dial and the large reading.") }}

The picture above is the dial for DC volts on the {{ board.label }}. The scale follows the range that the meter is on, so
the numbers on the dial change when the range changes. The range label sits in the middle of the dial.

### Reading the dial

- The **needle** points to the reading on the scale. It moves smoothly towards each new reading, between the readings
  themselves, so a change looks like a sweep rather than a jump.
- The **digits** under the dial are the same reading as on the other views, in the same unit. A negative reading has
  a minus sign in front of them, and the needle sits at the low end of the scale. Zero also rests the needle at the low end,
so read the digits: only a minus sign shows a negative reading.
- The **MIN, MAX and AVG** values sit between the dial and the big digits, as described in
  {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}.
- When the reading is an overload, the dial and the digits both show {{ says("OL") }}, as they do on the other views.

{{ shot("dmm-analog-negative", "A negative reading on the dial: -12.345 V, with the needle at the low end of the scale.") }}

For diode readings, the dial uses a scale from 0 to 3.3 V on both models, the same as the bar under the digital reading.

### Layout and colours

The analog view has its own layout. Its rows and blocks can be arranged in {{ menu("Measurement", "Layout") }}, the {{ row_number("panel/meter/measurement/analyze-layout") }} row of the Measurement list, which is
separate from the digital layout. The colours of the dial come from {{ menu("Measurement", "Appearance") }}, the {{ row_number("panel/meter/measurement/appearance") }} row.

The **Base colors** row of the same panel offers {{ says("Dark") }}, {{ says("Amber") }} and {{ says("Paper") }}. Amber and
Paper colour the top status bar and the F1–F4 cards as well as the reading area. Dark follows the instrument's theme.

The **Preset** row of Appearance has two choices:

- **Custom** is your own look.
- **Hybrid** is a fixed look: a dark background, a white scale, an orange needle and amber digits. Choosing Hybrid keeps your
  Custom look, so choosing Custom brings it back. Changing the look while Hybrid is shown makes that look your new Custom one.

**Reset element** and **Reset all** in the same panel return the colours to the base look. The meter shows a message
when a reset is done.

::: {.callout .jargon}
**Peak** is the highest value in a run of values, and **null** is the point where a value is zero. Adjusting a part to a
peak or a null is a common way of tuning a circuit, and the needle shows which way to turn.
:::

### What can go wrong

- **The needle is at one end of the scale.** The value is beyond the range the scale shows. The scale follows the range, so
  check the range label, then the reading. An overload shows {{ says("OL") }}.
- **The colours are hard to read.** Choose Hybrid, or reset the element to the base look, from the Appearance panel.

::: {.callout .try}
Use a 10 kΩ trimmer (a small adjustable resistor with three pins). A trimmer of a very low value across a battery gets
hot, so use one of this value. Before you connect the battery, select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}:
the black lead in COM, the red lead in the V jack, the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and the hint reads
{{ says("COM+V") }}. With the battery off, connect the trimmer's two outer pins to the battery's two ends, so the battery never
touches the middle pin directly, and then connect the battery last. Connect the black probe to one outer pin first, then the red probe to the
middle pin, and watch the dial. Turn the trimmer slowly one way, then back, and find the point where the needle reaches its highest
position. Write down the digits at that point, then lift both probes, and disconnect the battery when you are done.
:::

For the digital views, see {{ ref("dmm-tools/ranges", "Auto and manual range") }} for how the range sets the scale.
