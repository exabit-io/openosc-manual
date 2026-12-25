{#! sources: wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:include/openosc/measurement/dmm/display_prefix.hpp; src:src/ui/screens/meter_screen.cpp; zoyi:resistance; zoyi:specifications (ZT-706S manual, PDF p37; ZT-703S manual, PDF p37); screenshots dmm-ohms, dmm-ohms-mega !#}
**Resistance** tells you how hard it is for electricity to pass through a part, a wire or a path. The unit is the
ohm, written Ω. Resistors, the thin wires in a fuse or heater, and the body of a switch all have a resistance. The
multimeter measures it with its own small signal, so the part must not be connected to anything that has power.

**You need:** the {{ board.label }}, the red and the black test lead, and a part to measure, such as a resistor from
a kit.

::: {.callout .safety}
Before you measure resistance, do the steps in {{ ref("bench/safe", "Stay safe while you build") }}: unclip the generator's
signal lead first, because switching its output off is not enough, and disconnect every power source from the part, the
generator included. Then discharge every capacitor, and last check with DC volts that the points you will touch read close
to 0 V. It is strictly prohibited to apply voltage in this range.
:::

### When you would use it

Use resistance to find out the value of a part you cannot read, to check a resistor against its colour code, or to
check a wire or a switch that should be a path with almost no resistance. For a quick yes or no on a connection,
use continuity instead: {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.

### How to measure

1. Switch the instrument on, and press {{ key("MODE") }} once if the screen shows a waveform grid.
2. Plug the black lead into **COM** and the red lead into the jack for voltage and resistance. The screen shows
   {{ says("COM+V") }} at the top.
3. Press {{ key("F2") }} once, and check the three things before the probes touch the part: the top left shows the zigzag resistor
   symbol, the unit beside the number is Ω, kΩ or MΩ, and the hint at the top reads {{ says("COM+V") }}. The resistance group at the
   bottom is highlighted.
4. Connect the black probe to one end of the part and touch the red probe to the other end. The order does not matter.
5. Read the number. Its unit is at the top right. Then lift both probes off the part.

{{ shot("dmm-ohms", "Resistance in kilohms: 10.602 kΩ in this picture.") }}

### The units

The meter puts the number in the unit that keeps it between one and a thousand. A reading in ohms changes to kΩ
(thousands of ohms) and then to MΩ (millions of ohms) as it grows, so you read the value without converting it.

{{ shot("dmm-ohms-mega", "Resistance in megohms: about 2.8 MΩ in this picture.") }}

The meter chooses the range for you. The label beside {{ says("AUTO") }} shows the largest value that range can show. On the
{{ board.label }} the resistance ranges are:

{% if board.id == "zt706s" %}
660.00 Ω, 6.6000 kΩ, 66.000 kΩ, 660.00 kΩ, 6.6000 MΩ and 66.000 MΩ (manufacturer's manual, page 33).
{% else %}
250.00 Ω, 2.5000 kΩ, 25.000 kΩ, 250.00 kΩ, 2.5000 MΩ, 25.00 MΩ and 250.0 MΩ (manufacturer's manual, page 33).
{% endif %}

### Lead resistance and {{ key("REL") }}

Every lead and probe adds a little resistance of its own. For most jobs it does not matter. For a small resistance, it
does. The {{ key("REL") }} key takes a reading as the reference and shows the difference from it afterwards. The steps are in
{{ ref("dmm-tools/relative", "Relative measurement") }}. In short: with resistance selected, as in step 3 above, touch the probe
tips together, press {{ key("REL") }}, and the reading goes to zero. From then on the meter shows the part's resistance without the leads.
The status word at the top then ends with {{ says("REL") }}.

If there is no valid reading to take as the reference, the meter refuses and says so.

**Wake on measurement.** When the display has dimmed or switched off, the Wake on measurement setting wakes it as soon as the probes make contact in this function, if that setting is on. A brief overload flicker in the same range does not wake it. The setting is {{ menu("Settings", "Device", "Power", "Wake on measurement") }}.

### What can go wrong

- **A reading that is too low.** Something else is connected to the part, or the part is not out of its circuit. See
  {{ ref("dmm-first/resistor", "Measure a resistor") }}.
- **A reading that changes when you touch the part.** Your fingers are in the path. Hold the probes by their handles, with your fingers behind the protective collars, and touch only the tips to the part.
- **{{ says("OL") }} on the screen.** The part is open, the probes touch nothing, or the value is larger than the meter
  can show in the range it is on. A broken wire usually shows this.
- **A reading in the wrong unit.** Check the unit at the top right. It is not a fault; the meter changes the unit as the
  value changes.

::: {.callout .try}
Measure two resistors from a kit and write down both numbers. Which one is higher? Then read the colour bands on each
resistor and see whether they agree with the meter.
:::

For the rest of the functions, see {{ ref("dmm-functions", "Every multimeter function") }}.
