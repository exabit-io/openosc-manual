{#! sources: physics: a field-effect transistor has an insulated gate, and a voltage on the gate relative to the source makes a channel between the drain and the source conduct, with no current held in the gate; datasheet:onsemi, MOSFET - Advanced Small-Signal 2N7000BU / 2N7000TA, 2N7000TA/D, July 2023, Rev. 1, p1 (the legs, the absolute maximum ratings), p2 (threshold voltage, gate leakage, on-resistance), printed through ex("ds-2n7000"); circuits/parts.yml (the 2N7000, led-red, r-1k, r-100k, bt-9v) through ex("fet-switch"); this manual: chips/inputs-outputs (an input takes almost no current), dmm-functions/resistance, dmm-first/battery (the three checks), electricity/resistance ("The voltage across one part"), bench/safe, semiconductors/bipolar (the same loop with a bipolar transistor); the handling of a gate against static is general knowledge: onsemi's sheet gives only the gate-to-source limit; board:inside (no field-effect transistor identified by its marking); figures fet-pair, fet-switch !#}
{% set q = ex("ds-2n7000") %}
{% set s = ex("fet-switch") %}
### What it does

A **field-effect transistor**, a FET, has three legs: the **gate**, the **drain** and the **source**. The gate is a plate with a very thin layer of insulation between it and the rest of the part. A voltage on the gate, measured from the source, makes a channel between the drain and the source, and current can pass through the channel. The 2N7000 is an **N-channel** FET of the kind called a **MOSFET**: with 0 V on the gate it is off.

A voltage switches it, not a current. The gate takes almost none: the sheet allows {{ q.igss }} ({{ q.igss_condition }}, page {{ q.igss_page }}). The gate is an input of the kind described in {{ ref("chips/inputs-outputs", "An input reads a level") }}.

Below the **threshold voltage** the channel is closed. Well above it the part is on. The 2N7000's threshold is {{ q.vgs_th }} ({{ q.vgs_th_condition }}, page {{ q.vgs_th_page }}), a range because parts differ. On, the channel is a small resistance, {{ q.rds_on }} for {{ q.rds_on_condition }} (page {{ q.rds_on_page }}). The sheet states no figure for a lower gate voltage.

### What it looks like

{{ figure("fet-pair", "A 2N7000 in a TO-92 case, flat face towards you, its legs named S, G and D, beside the symbol of an N-channel MOSFET.") }}

The 2N7000's sheet numbers its legs {{ q.pins }} ({{ q.pins_condition }}, page {{ q.pins_page }}): with the flat face towards you and the legs down, source, gate and drain from left to right. The order matches the 2N3904's: emitter, base and collector. Another part in the same case may have another order, so read the sheet of yours.

### Its symbol

The channel is a line with two leads, the drain at the top and the source at the bottom. The gate is a second line set apart from it: the gap is the insulation.

### How it is specified, and what may replace it

A FET is specified by its channel type, its ratings, its threshold and its on-resistance. The 2N7000's figures are onsemi's:

- Drain to source voltage: {{ q.vds_max }}, {{ q.vds_max_condition }} (page {{ q.vds_max_page }}).
- Drain current: {{ q.id_max }}, {{ q.id_max_condition }} (page {{ q.id_max_page }}).
- Gate to source voltage: {{ q.vgs_max }}, {{ q.vgs_max_condition }} (page {{ q.vgs_max_page }}).
- Power: {{ q.pd_max }}, {{ q.pd_max_condition }} (page {{ q.pd_max_page }}).

A replacement has the same channel type and ratings no lower than the circuit needs. Its threshold must be below the gate voltage the circuit gives, and its on-resistance must be stated at about that voltage.

### How it fails, and how the instrument shows it

The gate is the weak point. A punctured gate conducts to the channel, which the meter on resistance can show, as the Check says.

::: {.callout .safety}
Static from our body can ruin the gate with no mark to see. Keep the 2N7000 in its pack until you build. Touch a bare metal object before you pick it up, hold it by its case, and put it in the board before the battery is clipped on. Join the gate leg to a level through a resistor, as the build does.
:::

### Where it sits in the instrument

{% if board.inside is defined %}We have not identified a field-effect transistor on our board by its marking.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

### Measure it

You need the test leads, the {{ s.volts }} battery with its clip, the 2N7000, a {{ s.drain_ohms }} and a {{ s.gate_ohms }} resistor, the red LED, a jumper wire and the breadboard ({{ ref("bench/kit", "What to buy") }}). It is the loop of {{ ref("semiconductors/bipolar", "The bipolar transistor") }}, with the 2N7000.

{{ figure("fet-switch", "The " ~ s.volts ~ " battery feeding a " ~ s.drain_ohms ~ " resistor and the red LED down to the drain of a 2N7000; its source goes to the battery's minus side, and its gate goes through a " ~ s.gate_ohms ~ " resistor to an open circle marked gate, to plus or to minus.") }}

With the gate wire on plus, the loop passes {{ s.led_current }}. The sheet's on-resistance would drop {{ s.vds_on }} across the FET at that current, but it is stated for {{ q.rds_on_condition }}, and ours gets the battery's {{ s.volts }}, a little less: the figure is a guide, not a limit.

1. With the battery off, put the transistor in with its legs in three rows, flat face towards you: source, gate, drain. Join the source's row to the ground row. Put the {{ s.drain_ohms }} resistor between the +9 V rail and the LED's longer leg, and the LED's shorter leg in the drain's row.
2. Put the {{ s.gate_ohms }} resistor between the gate's row and a free row. Join that row to the ground row with the jumper wire: the gate is low. Check every wire against the figure.
3. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Clip the battery on last. Read the battery first: the black lead on the ground row, then the red lead on the +9 V rail.
4. Touch the red lead to the drain's row, and write the voltage down: drain to source. Touch the black lead to the drain's row and the red lead to the +9 V rail, and write that down: across the resistor and the LED. Lift both leads, and clip the battery off.
5. Move the jumper wire from the ground row to the +9 V rail: the gate is high. Clip the battery on last, and read the two as in step 4. The LED lights. Lift both leads, and clip the battery off.

| Gate wire | Drain to source | Across the resistor and the LED |
| --- | --- | --- |
| to ground, low | near the battery's voltage, less the LED's drop at a tiny current: about {{ s.vds_off }} | the rest of the battery's voltage |
| to plus, high | close to 0 V, about {{ s.vds_on }} by the sheet's on-resistance | near the battery's voltage |

**Check.** In each state the two readings add up to the battery's, within a digit or two. The second way is the gate itself. With the battery off and the transistor out of the breadboard, touch a bare metal object first. Select resistance, and check the three things as in {{ ref("dmm-functions/resistance", "Resistance") }}. Between the gate and the source, and the gate and the drain, the meter shows {{ says("OL") }}, which means above its highest range ({{ ref("dmm-functions/resistance", "Resistance") }} lists the ranges): an intact gate passes almost nothing. That does not prove the gate sound. The sheet's leakage, {{ q.igss }}, is stated at {{ q.igss_condition }}, far above the voltage the meter tests with, so it cannot be turned into a resistance for the meter to show. A number on the display shows a path through the gate that {{ says("OL") }} does not: a gross fault, or damp fingers on the legs. If the LED stays lit with the gate low, check the gate wire, then the legs' order, then the part. Lift both leads.

**Read more.** {{ book() }}.
