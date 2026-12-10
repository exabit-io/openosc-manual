{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:src/ui/components/function_symbols.cpp; zoyi:continuity; screenshots dmm-continuity, dmm-continuity-open !#}
A wire, a cable or a fuse is either connected from one end to the other, or it is broken somewhere in the
middle. **Continuity** is the quick test for that. The meter sends a very small test signal through the part,
and a beeper sounds when the resistance between the two ends is below the meter's threshold. You do not need to
read a number at all, so you can keep your eyes on the cable.

**You need:** the {{ board.label }}, the red and the black test lead, and the cable, wire or fuse you want
to check.

::: {.callout .safety}
Only test continuity on a part that is **not powered**. Before you select continuity, disconnect the supply first:
every source the circuit uses, the battery, the USB cable of a computer board, and the generator's signal lead, unclipped
(switching the output off is not enough). Then select DC volts and check that the points you will touch read close to
0 V, and only then select continuity. See {{ ref("practice/building#safe", "Stay safe while you build") }}. It is strictly
prohibited to apply voltage in the continuity and diode modes.
:::

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get
   the multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the jack for voltage and
   resistance. The hint at the top of the screen names the jacks of the function now selected; step 3 checks it.
3. Press {{ key("F2") }} until the resistance symbol shows. Press {{ key("F2") }} again until the symbol at the
   top left becomes a speaker, and the continuity group at the bottom of the screen is highlighted. Continuity is now
   the function in use: the top left shows the speaker, the unit is {{ says("Ω") }}, and the hint reads {{ says("COM+V") }}.
4. Check the meter on parts you know, before you test the cable:
   - touch the two tips together: it beeps;
   - hold them apart in the air: the screen shows {{ says("OL") }} and the beeper is silent;
   - test one loose wire that you know is good: it beeps;
   - lay a known high-value resistor from the pack, such as 10 kΩ, on the bench and touch the two tips to its two ends, one after the other: it stays silent. Lift both tips. Before you switch to the
     resistance function, read the note at {{ ref("dmm-first/resistor#supply", "Measure a resistor") }}. Then switch as in step 3, and check
     the resistor symbol at the top left, the unit and the hint {{ says("COM+V") }} before you read its value in ohms.
   Lift both tips. Press {{ key("F2") }} until the speaker symbol shows again. Check the speaker symbol at the top left, the
   unit {{ says("Ω") }} and the hint {{ says("COM+V") }}, then touch the tips together and check the beep before you test the cable.
5. Touch the red probe to one end of the cable and the black probe to the other end.
6. Listen and look. If the resistance between the tips is below the threshold, the beeper sounds and the screen
   shows a small number in ohms. Above the beeper's threshold the meter stays silent. Use the resistance function if you
   need the value. An open path shows {{ says("OL") }}, as the picture above does; that has not been checked on an
   instrument yet.

{{ shot("dmm-continuity", "Continuity mode with its speaker symbol at the top left. The reading shown is 12.298 Ω; yours will show a value for your cable.") }}

{{ shot("dmm-continuity-open", "Continuity mode showing OL and the red OVERLOAD badge: the probes do not find a path between them.") }}

### What the beep means

{{ place("beep") }}The buzzer is a quick yes-or-no. A beep means the resistance between the two tips is below the meter's
threshold. It does not mean the cable is good, and it does not name a short. No number is given for the threshold.
The number on the screen shows the resistance between the tips, and it is useful only for comparing one path with
another.

### What open looks like on screen

When the path is broken, expect what the picture above shows: {{ says("OL") }} in place of the number, the
{{ says("OVERLOAD") }} badge at the top left, and no beep. That picture was made on a computer from an overload reading;
what the instrument shows for an open path has not been checked on one. Silence alone does not prove a
break: a path with a resistance above the threshold also stays silent, and another path between the probes can make the
buzzer sound even when the cable is broken. Check a wire you know is good before you trust a silence.

::: {.callout .jargon}
**Open** means a break: no path for the current to follow. **Short** means a path with almost no resistance. A beep
tells you the resistance is below the threshold; it does not name a short.
:::

### Testing a fuse

A fuse is a thin wire inside a small holder, built to break on purpose if too much current flows. Take it
out of its holder before you test it, so the meter does not measure the rest of the circuit as well. An
intact fuse makes the beeper sound: its resistance between the two ends is below the threshold. A blown fuse does
not, because the two ends are no longer joined.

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

- **The beep never sounds** on a cable that should read through: the leads are in the wrong jacks, or the probe tips are not
  touching the metal inside the connector. Check the leads first.
- **The beep sounds on a cable you think is broken:** the break may be hidden inside the insulation, with the
  two halves still touching. Bend the cable and test again.
- **The number jumps about:** a probe is resting on a dirty or loose contact. Clean the contact or press the
  probe firmly on the metal.

For the difference between this and a resistance reading, see {{ ref("dmm-first/resistor", "Measure a resistor") }}.
For the diode test, which uses the same {{ key("F2") }} key, see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
Every function and its jack is listed in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
