{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:src/ui/components/function_symbols.cpp; zoyi:continuity; screenshots dmm-continuity, dmm-continuity-open !#}
A wire, a cable or a fuse is either connected from one end to the other, or it is broken somewhere in the
middle. **Continuity** is the quick test that tells you which. The meter sends a very small test signal
through the part, and a beeper sounds when the two ends are joined. You do not need to read a number at
all, so you can keep your eyes on the cable.

**You need:** the {{ board.label }}, the red and the black test lead, and the cable, wire or fuse you want
to check.

::: {.callout .safety}
Only test continuity on a part that is **not powered**. Before you use continuity, disconnect the power
source of the circuit, including the generator: unclip its signal lead first, because switching the output off is not enough.
Discharge all high-voltage capacitors. It is strictly prohibited to apply voltage
in the continuity and diode modes.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get
   the multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the jack for voltage and
   resistance. The screen shows {{ says("COM+V") }} at the top.
3. Press {{ key("F2") }} until the resistance symbol shows. Press {{ key("F2") }} again until the symbol at the
   top left becomes a speaker, and the continuity group at the bottom of the screen is highlighted. Continuity is now
   the function in use.
4. Check the meter on parts you know, before you test the cable:
   - touch the two tips together: it beeps;
   - hold them apart in the air: the screen shows {{ says("OL") }} and the beeper is silent;
   - test one loose wire that you know is good: it beeps;
   - test one resistor from the pack: it stays silent. Switch to the resistance function, as in step 3, and read
     its value in ohms.
5. Touch the red probe to one end of the cable and the black probe to the other end.
6. Listen and look. If the two ends are joined, the beeper sounds and the screen shows a small number in
   ohms. If the cable is broken, nothing sounds and the number is replaced by {{ says("OL") }}.

{{ shot("dmm-continuity", "Continuity mode with its speaker symbol at the top left. The reading shown is 12.298 Ω; yours will show a value for your cable.") }}

{{ shot("dmm-continuity-open", "Continuity mode showing OL and the red OVERLOAD badge: the probes do not find a path between them.") }}

### What the beep means

The buzzer is a quick yes-or-no. It sounds when the meter finds a path between the two probes that is
short enough to count as connected. You do not need the number to know that the cable is whole. The
number is there if you want to know how much resistance the path has, and it is useful only for
comparing one path with another.

### What open looks like on screen

When the path is broken, the meter cannot find a value. The display shows {{ says("OL") }}, the badge at the top left
shows {{ says("OVERLOAD") }}, and the buzzer stays silent. That is what an open path looks like. Silence alone does not prove a
break: a path with a resistance above the threshold also stays silent, and another path between the probes can make the
buzzer sound even when the cable is broken. Check a wire you know is good before you trust a silence.

::: {.callout .jargon}
**Open** means a break: no path for the current to follow. **Short** is the opposite: a path with almost no
resistance, which is what the beep is telling you about.
:::

### Testing a fuse

A fuse is a thin wire inside a small holder, built to break on purpose if too much current flows. Take it
out of its holder before you test it, so the meter does not measure the rest of the circuit as well. A
good fuse makes the beeper sound. A blown fuse does not, because the two ends are no longer joined.

### Testing the leads themselves

Before you trust a silent result, check that the meter and its leads work. Touch the two probe tips
together. The beeper should sound. If it does not, check the leads are fully pushed into their jacks, and
that the black lead is in COM and the red lead in the voltage and resistance jack.

::: {.callout .try}
Touch the two probe tips together, and watch the number while they touch. The beep sounds, and the number is
small: that is the resistance of the leads and the tips. Write it down. Later, in
{{ ref("dmm-tools/relative", "Relative measurement") }}, you will see how the {{ key("REL") }} key takes that number away
from your readings.
:::

### What can go wrong

- **The beep never sounds** on a good cable: the leads are in the wrong jacks, or the probe tips are not
  touching the metal inside the connector. Check the leads first.
- **The beep sounds on a cable you think is broken:** the break may be hidden inside the insulation, with the
  two halves still touching. Bend the cable and test again.
- **The number jumps about:** a probe is resting on a dirty or loose contact. Clean the contact or press the
  probe firmly on the metal.

For the difference between this and a resistance reading, see {{ ref("dmm-first/resistor", "Measure a resistor") }}.
For the diode test, which uses the same {{ key("F2") }} key, see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
Every function and its jack is listed in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
