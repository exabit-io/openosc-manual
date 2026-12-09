{#! sources: wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:include/openosc/measurement/dmm/terminals.hpp; zoyi:specifications (ZT-706S manual, PDF p36; ZT-703S manual, PDF p36); zoyi:voltage; screenshots dmm-vdc, dmm-statistics, dmm-negative !#}
**DC voltage** measures a steady voltage that keeps one direction, like the voltage of a battery, a power
adapter or the supply rail of a small board. "DC" is short for direct current, and "V" is the unit: volts.
Most of the voltages you will ever read on a small electronic project are DC.

**You need:** the {{ board.label }}, the red and the black test lead, and something with a DC supply, such as a
battery. {{ ref("dmm-first/battery#check", "Measure a battery") }} is the first thing to try.

::: {.callout .jargon}
**Ground**, also called 0 V or the common point, is the point that other voltages are measured against. On a
battery it is usually the negative end. Every voltage reading is a difference between two points: the number on the
screen is the potential of the red tip minus the potential of the black (COM) tip. Ground is often one of the two,
but neither tip has to be on ground. Each may touch any point of the circuit that the input limits below allow.
:::

::: {.callout .safety}
Measure only the voltages that the safety chapter allows. What each input can take, and what counts as mains,
is in {{ ref("safety/limits", "What the inputs can take") }} and {{ ref("safety/mains", "Mains electricity") }}.
Do not connect the leads to anything you have not checked against those pages.
:::

### When you would use it

Use DC voltage to check that a battery still has charge, that a power adapter gives the voltage printed on it,
and that a small board gets power at the point you expect.

::: {.callout .safety}
Before a probe touches an adapter's output, check that its case and cable are undamaged. The label says what the
output is meant to give; it does not show that the output is separated from mains. If you do not know that it is, use a
battery instead. Put the black lead on the output's negative wire, as the drawing on the label shows. If the label does not
show which wire is which, do not connect.
::: A supply rail is a wire that carries the power to
the parts of a board; measuring it tells you whether the power is there at all.

### How to measure

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get the
   multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the **V** jack. The screen shows
   {{ says("COM+V") }} at the top.
3. Press {{ key("F1") }} until the top left of the screen shows {{ says("DC") }}, the unit beside the number is V, and the hint at the top
   reads {{ says("COM+V") }}. DC alone is not enough: the current functions show it too. If any of the three differs, check that
   the red lead is in the V jack, then press {{ key("F1") }} until all three are right. Each press moves to the next voltage
   function, so if the screen shows AC, press {{ key("F1") }} again.
4. Connect the black probe to the negative or ground point first, then touch the red probe to the positive point. On a small
   board, ground is the metal rail or pin the manufacturer labels GND, or the negative end of the battery.
5. Read the large number. Its unit is at the top right. Then lift both probes off the circuit.

{{ shot("dmm-vdc", "DC volts: the top left reads DC, the jack hint reads COM+V, and the reading is in volts. Your reading is your supply's voltage.") }}

Below the reading you see the lowest, highest and average value since you started. They are useful when a
supply wobbles, and {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }} explains them.

{{ shot("dmm-statistics", "The reading with its minimum, maximum and average under it, as on the default screen.") }}

### The measuring range

The meter chooses a measuring range for you. The label {{ says("AUTO") }} at the top right, with a number beside it, is
the largest value that range can show. On the {{ board.label }} the DC voltage ranges are:

{% if board.id == "zt706s" %}
6.6000 V, 66.000 V, 660.00 V and 1000.0 V (manufacturer's manual, page 32).
{% else %}
2.5000 V, 25.000 V, 250.00 V and 1000.0 V (manufacturer's manual, page 32).
{% endif %}

The meter steps up to the next range as the voltage grows, and back down as it falls. You do not need to choose
one yourself. {{ ref("dmm-tools/ranges", "Auto and manual range") }} explains when to choose by hand.

### Polarity

Voltage has a direction. If you put the red probe on the negative end and the black probe on the positive end,
the reading stays the same size but gets a minus sign. The minus sign means the red probe is on the lower
voltage. The sign tells you which end of a supply is which, so you can use it on purpose.

{{ shot("dmm-negative", "A negative reading on DC volts: the minus sign sits in front of the digits, -12.345 V.") }}

::: {.callout .try}
With DC volts selected, as in step 3 above, measure two DC supplies that you know are different: two batteries, such as a new one and an old one from a drawer, or a
battery and a DC adapter whose output is labelled. Unplug the instrument's USB cable before a probe touches the adapter. Check that its case and cable are
undamaged and that you know it is separated from mains; if you do not know that, use a second battery instead. The black lead
goes on the output's negative wire, as the drawing on the label shows; if the label does not show which wire is which, do not
connect. Write down both readings. Then lift both probes, swap their connections on one of them, connect the black probe first, and check that only the minus sign changes.
:::

### What can go wrong

- **A minus sign you did not expect.** The probes are the wrong way round. Swap them.
- **The number jumps about.** The supply is noisy, or the probe is not touching a clean point. Hold the probe
  firmly on the metal, or measure at a different point.
- **{{ says("OL") }} on the screen.** The voltage is more than the range you are on can show. On a range you chose by hand, the
  meter may measure it on a higher range: lift the probes off the circuit, and see
  {{ ref("dmm-tools/ranges", "When the range is overloaded") }} before you change range. Check the limits in
  {{ ref("safety/limits", "What the inputs can take") }} before you measure again.
- **The reading is low even though the battery is new.** A battery that is partly used, or one that is
  connected through a load, reads lower. Compare it with a second battery, and see
  {{ ref("dmm-first/battery#check", "Measure a battery") }}.

For the same measurement with AC supplies, see {{ ref("dmm-functions/ac-voltage", "AC voltage") }}. For small voltages,
below the top of the millivolt range, see {{ ref("dmm-functions/millivolts", "Millivolts") }}. To see what one part of a running circuit takes, read the voltage across just that part: {{ ref("dmm-functions/across", "The voltage across one part") }}.
