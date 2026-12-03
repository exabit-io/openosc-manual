{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:src/ui/components/function_symbols.cpp; src:src/ui/format/meter.hpp; zoyi:continuity; zoyi:diode; screenshots dmm-continuity, dmm-continuity-open, dmm-diode !#}
**Continuity** and the **diode test** share one key, {{ key("F2") }}, and both are for small, low-voltage checks of
parts. Continuity is the quick test of a connection, with a beeper. The diode test tells you which way a diode
conducts and how much voltage it needs to do so. Both are used with the power off.

**You need:** the {{ board.label }}, the red and the black test lead, and the part to test: a cable, a fuse, a
diode or an LED.

::: {.callout .safety}
Before you use continuity or the diode test, disconnect the power source of the circuit and discharge all
high-voltage capacitors. It is strictly prohibited to apply voltage in the continuity and diode modes.
:::

### Continuity

Continuity answers one question: is there a path between the two probes? It sounds a buzzer when there is. The
section {{ ref("dmm-first/continuity", "Find a broken wire") }} walks through it step by step, and the picture below
shows the screen with the continuity symbol.

{{ shot("dmm-continuity", "Continuity: the speaker symbol at the top left, and a reading in ohms.") }}

The buzzer is a yes or no. The manufacturer does not give the resistance at which it sounds, so do not use
the number to judge a cable more finely than the beep does. When the probes touch nothing, the display shows
{{ says("OL") }}, as in the next picture.

{{ shot("dmm-continuity-open", "Continuity with OL and the OVERLOAD badge: there is no path between the probes.") }}

### The diode test

A diode is a part that lets current pass in one direction only. An LED is a diode that also gives light. The diode test
measures the voltage across the diode when it lets current through. That voltage is called the **forward voltage**.

1. Switch on, and make sure the leads are in COM and the voltage and resistance jack, as in
   {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
2. Press {{ key("F2") }} until the top left shows the diode symbol, a triangle with a bar, and the bar at the bottom
   of the screen reads 0 V to 3.3 V. From continuity, one more press of {{ key("F2") }} goes to diode.
3. Touch the **red** probe to the diode's positive lead (the anode) and the **black** probe to its negative lead
   (the cathode).
4. Read the number. It is the forward voltage, in volts.
5. Turn the diode around, so the red probe goes on the negative lead and the black probe on the positive lead.

{{ shot("dmm-diode", "Diode test: a reading of 0.6121 V, with the bar scaled from 0 to 3.3 V. The diode symbol is at the top left.") }}

The screen should show a number with the red probe on the positive lead. With the probes reversed, the manufacturer's
manufacturer's manual says the display shows {{ says("OL") }}, and the same happens when the diode is faulty. A number both ways round is
not the pattern of a working diode. Check the probes first, then treat the part with suspicion. Write down what you see
both ways for each part.

::: {.callout .jargon}
**Anode** and **cathode** are the two leads of a diode. The anode is the positive one; the diode lets current flow from
the anode to the cathode. On an LED, the longer lead is usually the anode, but check the part, as it varies.
:::

### Diode with a beeper

Some diode readings carry a beeper mark. The screen then shows the diode symbol with a small speaker, and the function
name reads **Diode + Beep**. The beeper is controlled by the meter's own chip, and the manufacturer does not say when it sounds.
Do not rely on the beep alone for a diode: read the number too.

### What can go wrong

- **{{ says("OL") }} with the probes the right way round.** The diode may be faulty, or open. Try the other part, or check
  the probes are firmly in their jacks.
- **A number both ways round.** The pattern does not match a working diode. A good diode gives a number one way only.
- **A reading that jumps.** The probes are on a poor contact, or the part is still connected to a circuit. Disconnect the
  part first.
- **OL on continuity.** Nothing joins the probes. This is the picture of a break.

::: {.callout .try}
Test an LED both ways round. Note which way gives a forward voltage, and which way gives {{ says("OL") }}. That tells you
which lead is the anode, even when the LED has no visible marking.
:::

For the other functions, including capacitance, which is the next press of {{ key("F2") }} after diode, see
{{ ref("dmm-functions/capacitance", "Capacitance") }}.
