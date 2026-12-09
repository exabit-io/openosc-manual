{#! sources: wiki:Multimeter; wiki:Controls; src:src/measurement/dmm/ranges.cpp; src:src/application/instruments/meter_keys.cpp; src:src/measurement/dmm/meter_commands.cpp; src:include/openosc/measurement/dmm/display_prefix.hpp; release:v0.23.10; zoyi:specifications (ZT-706S manual, PDF p36; ZT-703S manual, PDF p36); screenshots dmm-vdc, dmm-ohms, dmm-capacitance, dmm-overload !#}
A **range** is the band of values the meter can show at one setting. Each range has a top value, and the meter
measures and shows numbers up to that value with a fixed number of digits. A small range shows small changes in
finer steps. A large range shows the same kind of number, but its steps are bigger.

The display of the {{ board.label }} counts up to {{ board.dmm.counts_text }}: that is the largest count it can show. A
count is one step of the last digit of the reading. A range sets where the decimal point falls, so the steps in each
range are different. {% if board.id == "zt706s" %}On the 66.000 V range, for example, the steps are 0.001 V.
{% else %}On
the 25.000 V range, for example, the steps are 0.001 V.
{% endif %}

**You need:** the {{ board.label }}, the test leads, and any voltage or resistance to measure, such as a battery.

::: {.callout .safety}
The manufacturer's manual says: disconnect the test probes and the circuit before changing the test range. Lift the
probes off the circuit, change the range, then put the probes back to read.
:::

### Auto range

In {{ says("AUTO") }} the meter chooses the range for you, and changes it as the value changes. The label at the top right shows
{{ says("AUTO") }} with a number beside it: the largest value the range you are on can show. Most of the time this is
all you need. {{ ref("dmm-functions/dc-voltage", "DC voltage") }} shows an example on a battery.

{{ shot("dmm-vdc", "Auto range: the label beside AUTO shows the top of the range the reading is in.") }}

### Manual range

Press {{ key("AUTO") }} once. The label changes to {{ says("MANUAL") }}, and the meter stays on the range it is on. Each
further short press of {{ key("AUTO") }} moves to the next range. The same key works this way in every function that
has ranges.

Once you are in {{ says("MANUAL") }}, the arrow keys step the range: {{ key("↑") }} and {{ key("↓") }} move to the neighbouring range,
one step at a time. They change the range only in {{ says("MANUAL") }}; in {{ says("AUTO") }} they do nothing to the range. In {{ says("MANUAL") }} the reading also keeps the unit and the
decimal places of its range, so the number does not change its prefix as the value changes.

To return to automatic, hold {{ key("AUTO") }} for about two seconds. The label returns to {{ says("AUTO") }}.

::: {.callout .tip}
You can also choose the range in the meter's menu: press {{ key("MENU") }} briefly, go down to {{ menu("Measurement", "Range") }}, the first
row, and choose Auto or Manual there.
{{ ref("dmm-tools/hold", "The four HOLD modes") }} and the other rows of that panel are described in the sections of this
chapter.
:::

### When manual is better

Auto is the right choice most of the time. Choose manual when a value sits near the edge between two ranges. Then the
meter can move back and forth between them, and the digits change their position as it does. On one fixed range the
reading stays steady, and the bar and the trend stop jumping.

### When the range is overloaded

If the value goes above the top of the range you are on, the meter shows {{ says("OL") }} and the red
{{ says("OVERLOAD") }} badge. In {{ says("AUTO") }} the meter moves up by itself. In {{ says("MANUAL") }}, go up one range at a time: lift the probes
off the circuit, step up with {{ key("↑") }} or with a short press of {{ key("AUTO") }}, then connect the probes again to
read. If the meter is already on the top range, leave the probes off and check the limits in
{{ ref("safety/limits", "What the inputs can take") }} before you measure again.

{{ shot("dmm-overload", "An overload on DC volts: OL in place of the number, with the red OVERLOAD badge at the top left.") }}

### Functions without ranges

Continuity and diode have no ranges to choose. The Range row of the panel then shows {{ says("None") }}, and the range
label shows {{ says("UNKNOWN") }} on the screen, as in the continuity picture in
{{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}. The keys do nothing to the range in these
two functions.

### The ranges on this model

The ranges depend on the function. On the {{ board.label }} the ranges for DC voltage are listed in
{{ ref("dmm-functions/dc-voltage", "DC voltage") }}, and the ranges for resistance in
{{ ref("dmm-functions/resistance", "Resistance") }}. The top range of a capacitance reading is shown as a range label
in the unit of that range, while the reading itself may be in a smaller unit, as in
{{ ref("dmm-functions/capacitance", "Capacitance") }}.

{{ shot("dmm-ohms", "Resistance in auto range: the label beside AUTO shows the top of the range in use, and the reading is 10.602 kΩ.") }}

::: {.callout .try}
With the probes off the battery, press {{ key("AUTO") }} once and write down the range label. Lift the probes off again,
press {{ key("AUTO") }} once more and compare the label. Last, hold {{ key("AUTO") }} for about two seconds and check that
the label returns to {{ says("AUTO") }}. Put the probes back only to read.
:::

For the keys in general, see {{ ref("tour/keys", "The keys") }}. For the meaning of each function, see
{{ ref("dmm-functions", "Every multimeter function") }}.
