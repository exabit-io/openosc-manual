{#! sources: physics: Ohm's law, the voltage across a resistor is the current through it times its resistance (V = I × R), and the heat in it is voltage times current; Kirchhoff's voltage law (named only); this manual: dmm-first/resistor, dmm-functions/resistance, dmm-first/continuity, dmm-functions/current, dmm-tools/relative, practice/divider, safety/usb-not-isolated, safety/limits, reference/specifications; board:inside.fuses.a_jack.resistance_seen, board:inside.fuses.ma_jack.resistance_seen (each read once, with a second meter); course/examples.yml (ohm-loop, ohm-loop-10k); figures ohm-loop, ohm-line !#}
{% set ohm = ex("ohm-loop") %}
{% set ohm10 = ex("ohm-loop-10k") %}
**Resistance** is how hard a path makes it for current to flow. Its unit is the **ohm**, written Ω. A wire has a little,
a resistor is a part made to have a chosen amount ({{ ref("parts/resistor", "The resistor") }}), and air has so much that no
current flows.

### Ohm's law

{{ figure("ohm-loop", "A battery, a resistor and the multimeter in one loop, drawn first as the parts and then as a drawing.") }}

In the figure a battery drives current through a resistor, and the meter in the loop reads it. For a resistor, the voltage
across it is the current through it times its resistance:

$$V = IR$$

The same law reads

$$I = \frac{V}{R} \quad\text{and}\quad R = \frac{V}{I}$$

With {{ ohm.volts }} across {{ ohm.ohms }} the current is {{ ohm.current }}. Ten times the resistance, {{ ohm10.ohms }},
gives a tenth of the current, {{ ohm10.current }}. The next figure draws both: each line is straight, because twice the
current takes twice the voltage, and the steeper line is the larger resistance.

{{ figure("ohm-line", "The voltage across a resistor of each value against the current through it, computed from V = I × R. The steeper line is the larger resistance.") }}

The resistor turns voltage times current into heat: {{ ohm.power }} here, {{ ohm10.power }} with the larger one.

### Continuity

Continuity asks one question: is there a path? The meter beeps when the resistance between its tips is below a threshold
the manufacturer does not give. A beep means a low resistance, in an intact wire or a short. Silence and
{{ says("OL") }} mean a break ({{ ref("dmm-first/continuity", "Find a broken wire") }},
{{ ref("electricity/short-open", "A short circuit and an open circuit") }}).

### Why the meter needs the power off

To read a resistance the meter sends a small current of its own through the part, reads the voltage that makes, and
divides: $R = \frac{V}{I}$, done for you. Any other source in the circuit adds a current and a voltage of its own, and the answer
is wrong. The manufacturer forbids applying voltage in the resistance, continuity and diode functions, so the supplies
come off first ({{ ref("bench/safe", "Stay safe while you build") }}).

### The voltage across one part

Put the meter's two leads on the two ends of one part, with the circuit running and nothing taken out of it. The meter
reads the voltage across that part alone. It tells you:

- **Across a resistor of known value, the current through it,** with no wire opened: the reading divided by the
  resistance. Close to {{ ohm.volts }} across {{ ohm.ohms }} means about {{ ohm.current }}.
- **Across a part that should conduct and does not,** the whole voltage of the source, because no current passes
  ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}).
- **Across a shorted part,** none.
- **Around a loop,** the voltages across the parts add up to the source's voltage. That is Kirchhoff's second law, and
  "Working a circuit out" teaches it. It is also a check on your readings.

It stops where the meter's own input draws a current that is no longer small beside the circuit's, which happens in
circuits of very large resistances. The manufacturer gives no input resistance for the volts functions, so we give no
figure ({{ ref("practice/divider", "A voltage divider") }} meets it). And an oscilloscope's ground clip may not go where a
meter lead may: both probes' clips and the generator's ground are joined, and through USB to a computer
({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }},
{{ ref("safety/limits", "What the inputs can take") }}).

### Measure it

You need the test leads, a 9 V battery, a resistor of {{ ohm.ohms }}, a short jumper wire and a
breadboard ({{ ref("bench/kit", "What to buy") }}).

1. Read the resistor alone, out of any circuit: select resistance as in
   {{ ref("dmm-first/resistor", "Measure a resistor") }} (the zigzag symbol, a kΩ unit, the hint {{ says("COM+V") }}). It
   should be within a hundredth of its marking. Write it down.
2. Build the loop of the figure with the jumper wire where the meter will go: the battery's red wire, the resistor, the
   jumper wire, the battery's black wire. Connect the battery last.
3. Take the voltage across the resistor. With both leads lifted, select DC volts, black lead in COM, red lead in VΩHz,
   and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Put the black lead on the end of the resistor that
   leads to the battery's black wire, then the red lead on the other end. Write the reading down, and work out
   $I = \frac{V}{R}$. Then read across the jumper wire: close to 0 V. Lift both leads.
4. Disconnect the battery and check as in {{ ref("bench/safe", "Stay safe while you build") }}, and take the jumper wire out.
   With both leads lifted, move the red lead to mA, select current as in {{ ref("dmm-functions/current", "Current") }}, and
   check {{ says("DC") }}, {{ says("mA") }} and {{ says("COM+mA") }}. Touch the black lead to the battery side of the gap
   first, then the red lead to the resistor side: the current then goes in at the red lead, and the reading has no minus sign. Connect the battery, read, disconnect it, lift both leads, and put the red
   lead back in VΩHz.
5. Work out

   $$R = \frac{V}{I}$$

   from the voltage of step 3 and the current of step 4.

**Check.** The R of step 5 agrees with the ohms reading of step 1, and the current of step 3 with the milliamps of step 4,
to within the accuracy of the readings ({{ ref("reference/specifications", "Reading an accuracy figure") }}). Three readings of one resistor, three ways.

::: {.callout .try}
Predict first: with the {{ ohm10.ohms }} resistor the current should be {{ ohm10.current }}. Change the resistor as in
{{ ref("bench/safe", "Stay safe while you build") }}, take the voltage across it, and work out the current.
:::

### In the instrument

The leads add a resistance of their own, which matters for a small one: touch the tips together on resistance, press
{{ key("REL") }}, and it is taken away ({{ ref("dmm-tools/relative", "Relative measurement") }}). {% if board.inside is defined %}{% set m = board.inside.measured %}The current jacks put a fuse into the loop. On the one instrument where we read them, with a second meter, the 10A fuse showed {{ board.inside.fuses.a_jack.resistance_seen }} and the mA jack's fuse {{ board.inside.fuses.ma_jack.resistance_seen }}. These were seen once, and they are not a specification.

A small resistance is read beside the leads' own. With the cell out, a second meter read {{ m.ma_fuse_to_com_ohms }} between the upper clip of the fuse at the right edge and the COM jack's tab; its leads read {{ m.leads_shorted_ohms }} touched together. That is about an ohm more: something of about an ohm lies between those two points, and we have not found what. Between two other pairs of points it read {{ m.a_tab_to_fuse_clip_ohms }} and {{ m.wire_end_to_com_tab_ohms }}, within hundredths of an ohm of the leads, which a hand-held meter's tips can add on their own: those points are joined, and no more. Each was read once.{% endif +%}

**Read more.** {{ book() }}.
