{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:include/openosc/measurement/dmm/function.hpp; src:src/measurement/dmm/ranges.cpp; zoyi:resistance; screenshots dmm-ohms, dmm-ohms-mega !#}
A resistor is a small part that makes it harder for electricity to pass. How hard it is, is its
**resistance**. A multimeter reads it as a number in ohms, and it is one of the simplest things to
measure, as long as the part is not connected to anything that has power.

**You need:** the {{ board.label }}, the red and the black test lead, and a loose resistor from a kit or
a drawer. A length of pencil lead also works: graphite conducts a little, so it has a resistance you can
read.

::: {.callout .safety}
{{ place("supply") }}Before you select resistance, disconnect the supply first: every source the circuit uses, the battery, the USB cable of a
computer board, and the generator's signal lead, unclipped (switching the output off is not enough). Then select DC volts
and check that the points you will touch read close to 0 V, and only then select resistance. See
{{ ref("practice/building#safe", "Stay safe while you build") }}. It is strictly prohibited to apply voltage in this range.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to
   get the multimeter.
2. Plug the black lead into the jack marked **COM**. Plug the red lead into the jack for voltage and
   resistance. The hint at the top of the screen names the jacks of the function now selected; step 3 checks it.
3. Press {{ key("F2") }}. A zigzag symbol appears at the top left, which is the resistor symbol, and the
   resistance group at the bottom of the screen is highlighted. If the symbol is a speaker, a diode or a
   capacitor, press {{ key("F2") }} again: the key moves through continuity, diode and capacitance in turn,
   and then back to resistance. Check the three things before you touch the part: the resistor symbol at the top left, the
   unit (Ω, kΩ or MΩ) and the hint, {{ says("COM+V") }}.
4. Lay the resistor on the bench. Touch the red probe to one end and the black probe to the other end, so that both hands are on the probes and none is needed for the resistor. A resistor has no
   polarity, so either way round gives the same number.
5. Read the large number. Its unit is at the top right: Ω, kΩ or MΩ.

{{ shot("dmm-ohms", "Resistance in kilohms. The reading here is 10.602 kΩ; yours will differ.") }}

### Kilo and mega

The unit changes as the number grows, so you do not have to convert anything. The letters in front of
the ohm are prefixes:

- **k** means a thousand. 10.602 kΩ is 10 602 Ω.
- **M** means a million. The next picture is about 2.8 MΩ, which is about 2 800 000 Ω.

{{ shot("dmm-ohms-mega", "Resistance in megohms: about 2.8 MΩ.") }}

::: {.callout .jargon}
**Ohm** is the unit of resistance, written Ω (the Greek letter omega). **Prefix** is the small letter
put in front of a unit to multiply it: k for a thousand, M for a million.
:::

### Why the part must be out of the circuit

The meter reads everything that is connected between its two probes at the same time. A resistor that is
still soldered or wired into a board shares the path with the rest of that circuit, so the number you see
is not the resistor's own value. Lift one end of the part out of the circuit, or take it out completely,
before you measure. Before you lift it, disconnect the supply and check with DC volts that its points read close to 0 V, as in
the safety note of {{ ref("dmm-first/resistor#supply", "Measure a resistor") }}.

### Keep your fingers off the tips

Hold each probe by its handle, with your fingers behind the protective collar. If you hold the bare tips, the meter
reads your own body, because the path between its probes runs through your hands. The number is not the resistance of
anything you are holding. A reading only means something when you know what the meter is connected to.

### What can go wrong

If the probes touch nothing, or the path between them is broken, the value is beyond what the meter can
measure. The screen then shows {{ says("OL") }} and the red {{ says("OVERLOAD") }} badge at the top left.
Move the probes onto the part, or check that the leads are fully pushed into their jacks.

::: {.callout .try}
Draw a short, thick line with a soft pencil on a piece of paper and touch the probes to its two ends.
Then draw a longer line of the same thickness and measure again. The longer line reads higher. Write both
numbers down, then compare what each one tells you about the line.
:::

For the other ways to measure a part, see {{ ref("dmm-first/continuity", "Find a broken wire") }} for a quick
check of a connection, and {{ ref("dmm-functions/resistance", "Resistance") }} for the ranges and the relative
function. If you are not sure which jack or function to use, {{ ref("dmm-first/which-jack", "Which jack, which function") }}
lists every one.
