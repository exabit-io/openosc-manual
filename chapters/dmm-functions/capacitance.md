{#! sources: wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:include/openosc/measurement/dmm/display_prefix.hpp; src:src/measurement/dmm/function.cpp; zoyi:capacitance; zoyi:specifications; screenshots dmm-capacitance, dmm-capacitance-pico, dmm-capacitance-micro, dmm-capacitance-milli !#}
**Capacitance** is how much electric charge a part can store. A capacitor is the part that stores it: a small
component that holds charge and gives it back. The multimeter measures how much a capacitor holds, and shows the
answer in farads. A farad is a very large unit, so most capacitors read in picofarads (pF), nanofarads (nF) or
microfarads (µF).

**You need:** the {{ board.label }}, the red and the black test lead, and a capacitor to test. A small ceramic or
film capacitor from a kit is the easiest first part.

::: {.callout .safety}
Before you test a capacitor, do the steps in {{ ref("bench/safe", "Stay safe while you build") }}: unclip the generator's
signal lead first, because switching its output off is not enough, and disconnect the circuit's power, the generator
included. Then check with DC volts that the points you will touch read close to 0 V. The manufacturer's manual asks for the
capacitor to be discharged. Do not touch the terminals of a capacitor that may still hold charge.
:::

::: {.callout .jargon}
**Discharge** means letting the charge a capacitor holds leave it, so it is no longer charged. The manufacturer's manual does not
describe how to discharge a capacitor: for a large one, get the method from a source you trust before you test it.
:::

### When you would use it

Use capacitance to find the value of a capacitor whose marking you cannot read, to check that a capacitor in a board
is the value the design needs, or to see whether an old electrolytic capacitor has lost much of its value.

### How to measure

1. Switch the instrument on, and make sure the power of the circuit is off and the capacitor is discharged.
2. Plug the black lead into **COM** and the red lead into the jack for voltage and resistance. The screen shows
   {{ says("COM+V") }} at the top.
   Before you select capacitance, select DC volts, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}, and connect the black probe to one of the capacitor's leads first, then
   touch the red probe to the other. If a voltage shows, the capacitor is still charged. Do not go on until the voltage reads close to 0 V.
   Then lift both probes off the capacitor.
3. Press {{ key("F2") }} until the top left shows the capacitor symbol: two short parallel plates. From voltage, that
   is the fourth press of {{ key("F2") }}: resistance, continuity, diode, then capacitance. Check the three things: the unit beside
   the number is a farad unit (pF, nF or µF), and the hint at the top reads {{ says("COM+V") }}. The hint also reads COM+V on
   resistance and diode, so check the symbol as well.
4. If the capacitor is polarised, with a + and a − on its body, connect the **black** probe to the − terminal first, then touch
   the **red** probe to the + terminal. A ceramic or film capacitor has no polarity, so either way round works.
5. Wait until the reading settles. The manufacturer's manual says to read the value once it stabilises. Then read the
   large number and its unit at the top right. Then lift both probes off the capacitor.

{{ shot("dmm-capacitance", "Capacitance in nanofarads: 9.999 nF with the capacitor symbol at the top left. The range label reads AUTO 9.999 nF.") }}

### Units

The meter chooses the unit from the size of the value, as it does for resistance. Small values show in picofarads,
and larger values in nanofarads, then microfarads. The top microfarad unit is the largest one the meter shows: above
one millifarad, the reading stays in microfarads, while the range label beside {{ says("AUTO") }} keeps the millifarad range.

{{ shot("dmm-capacitance-pico", "A small capacitor: 38 pF, in picofarads, with the range label beside AUTO reading 9.999 nF.") }}

{{ shot("dmm-capacitance-micro", "A capacitor in microfarads: 8.077 µF, with the range label beside AUTO reading 9.999 µF.") }}

{{ shot("dmm-capacitance-milli", "A large capacitor: 2673 µF, in microfarads, while the range label beside AUTO reads 9.999 mF.") }}

The ranges on the {{ board.label }} are the same kind of range as the other functions: the meter chooses one for you.
For the range label and how the meter chooses, see {{ ref("dmm-tools/ranges", "Auto and manual range") }}.

**Wake on measurement.** When the display has dimmed or switched off, the Wake on measurement setting wakes it as soon as the probes make contact in this function, if that setting is on. A brief overload flicker in the same range does not wake it. The setting is {{ menu("Settings", "Device", "Power", "Wake on measurement") }}.

### What can go wrong

- **The reading settles slowly or keeps moving.** Wait longer, and keep the probes still. The manufacturer's manual
  asks you to read the value once it is steady.
- **{{ says("OL") }} on the screen.** The capacitor is larger than the range you are on. In AUTO the meter climbs by itself, and the largest range is 99.99 mF (manufacturer's manual, page 34). In MANUAL step up as in {{ ref("dmm-tools/ranges", "When the range is overloaded") }}. Check the
  leads and the capacitor's connection before you change anything else.
- **A reading of a live circuit.** Do not measure a capacitor in a circuit that has power. Disconnect it, discharge it,
  then measure.
- **A reading that is too high, or wrong.** Another capacitor across the same two leads adds its capacitance, so the reading is too high. A leakage or semiconductor path can move the reading either way. With the circuit's supply still off, lift one lead of the capacitor, then measure again.

::: {.callout .try}
Measure two capacitors from a kit, a small one and a larger one if you have both. Write both values with their units.
Compare each reading with the value printed on the part, and note whether they agree.
:::

For the diode test, which comes before capacitance on the same key, see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
The probe rule for every function is in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
