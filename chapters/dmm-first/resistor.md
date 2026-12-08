{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:include/openosc/measurement/dmm/function.hpp; src:src/measurement/dmm/ranges.cpp; zoyi:resistance; screenshots dmm-ohms, dmm-ohms-mega !#}
A resistor is a small part that makes it harder for electricity to pass. How hard it is, is its
**resistance**. A multimeter reads it as a number in ohms, and it is one of the simplest things to
measure, as long as the part is not connected to anything that has power.

**You need:** the {{ board.label }}, the red and the black test lead, and a loose resistor from a kit or
a drawer. A length of pencil lead also works: graphite conducts a little, so it has a resistance you can
read.

::: {.callout .safety}
Before you measure resistance, make sure that all power sources in the circuit are turned off and all
capacitors are completely discharged. It is strictly prohibited to apply voltage in this range.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to
   get the multimeter.
2. Plug the black lead into the jack marked **COM**. Plug the red lead into the jack for voltage and
   resistance. The screen names the jacks in use at the top: it says {{ says("COM+V") }}.
3. Press {{ key("F2") }}. A zigzag symbol appears at the top left, which is the resistor symbol, and the
   resistance group at the bottom of the screen is highlighted. If the symbol is a speaker, a diode or a
   capacitor, press {{ key("F2") }} again: the key moves through continuity, diode and capacitance in turn,
   and then back to resistance.
4. Touch the red probe to one end of the resistor and the black probe to the other end. A resistor has no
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
before you measure.

### Touching both probes with your fingers

Hold one probe tip in each hand, or press a finger on each tip, with no part between them. The meter now
reads your own body, because the path between its probes runs through your hands. The number is not the
resistance of anything you are holding, and it changes when your skin gets drier or wetter, or when you
press harder. That is what the number is telling you, and it is a useful lesson: a reading only means
something when you know what the meter is connected to.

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
