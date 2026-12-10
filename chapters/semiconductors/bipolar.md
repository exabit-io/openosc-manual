{#! sources: physics: a bipolar transistor is two junctions back to back with a thin middle region, the base; a small base current lets a larger collector current pass, and with far more base current than the gain needs the transistor is fully on, saturated; datasheet:onsemi, NPN General-Purpose Amplifier 2N3904, 2N3904/D, Rev. 3, October 2024, p1 (the legs, the absolute maximum ratings), p2 (gain, saturation voltages, collector cut-off current), printed through ex("ds-2n3904"); circuits/parts.yml (q-npn: a typical saturation voltage; led-red; r-10k; r-1k; bt-9v) and circuits/circuits.yml (transistor-switch: the same parts, driven by the generator) through ex("bjt-switch"); this manual: practice/transistor-switch (the legs of the 2N3904), electricity/resistance ("The voltage across one part"), dmm-functions/continuity-diode (the diode test), dmm-first/battery (the three checks), bench/safe, semiconductors/what (the junction); board:inside (no transistor identified by its marking); figures bjt-pair, bjt-junctions, bjt-switch !#}
{% set q = ex("ds-2n3904") %}
{% set s = ex("bjt-switch") %}
### What it does

A **bipolar transistor** has three legs: the **base**, the **collector** and the **emitter**. A small current into the base lets a much larger current pass from the collector to the emitter. The ratio of the two is the **gain**. The 2N3904's is {{ q.hfe }} ({{ q.hfe_condition }}, page {{ q.hfe_page }}).

It is used in two ways. As an amplifier, the collector current follows the base current times the gain. As a switch, the base gets far more current than the gain needs, and the transistor is **on**: the voltage from collector to emitter falls to {{ q.vce_sat }} ({{ q.vce_sat_condition }}, page {{ q.vce_sat_page }}). **Off**, it passes almost none. The sheet's figure for off is {{ q.icex }}, for {{ q.icex_condition }} (page {{ q.icex_page }}): a base held below the emitter turns it off harder than a base joined to the emitter, as in the loop below.

An **NPN** transistor, the kit's kind, turns on when its base is more positive than its emitter, by about the forward voltage of a junction. A **PNP** is the mirror: its emitter is the most positive leg, and the base current leaves the base. The kit has no PNP.

### What it looks like

{{ figure("bjt-pair", "A transistor in a TO-92 case, flat face towards you, its legs named E, B and C as for the 2N3904, beside the symbols of an NPN and a PNP transistor.") }}

The 2N3904 is a small black case with a flat face and three legs. With the flat face towards you and the legs down they are the emitter, the base and the collector, from left to right, as the steps of {{ ref("practice/transistor-switch", "Build it") }} say. The sheet numbers them {{ q.pins }} ({{ q.pins_condition }}, page {{ q.pins_page }}). Other transistors have another order: read the sheet of yours.

### Its symbol

A base line, and two slanted lines that meet it: the collector and the emitter. The emitter carries an arrow. It points away from the base for an NPN, and towards the base for a PNP.

### How it is specified, and what may replace it

A transistor is specified by its kind, NPN or PNP, the voltage and current it may take, its power and its gain. The 2N3904's figures are onsemi's; our kit's part names no maker, so another maker's may differ.

- Collector to emitter voltage: {{ q.vceo_max }}, {{ q.vceo_max_condition }} (page {{ q.vceo_max_page }}).
- Collector current: {{ q.ic_max }}, {{ q.ic_max_condition }} (page {{ q.ic_max_page }}).
- Power: {{ q.pd_max }}, {{ q.pd_max_condition }} (page {{ q.pd_max_page }}).

A replacement is the same kind, with ratings no lower than the circuit needs and gain no lower at the circuit's current. Its legs may come in another order, and then the wiring changes.

### How it fails, and how the instrument shows it

A transistor that takes more than its ratings fails **open**, passing no collector current whatever the base does, or **short**, with the collector and the emitter joined. The diode test on its two junctions, below, shows both.

### Where it sits in the instrument

{% if board.inside is defined %}We have not identified a bipolar transistor on our board by its marking. We do not know what the small parts that carry only a short code are.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

### Measure it

You need the test leads, the {{ s.volts }} battery with its clip, the 2N3904, a {{ s.base_ohms }} and a {{ s.collector_ohms }} resistor, the red LED, a jumper wire and the breadboard ({{ ref("bench/kit", "What to buy") }}). It is the loop of {{ ref("practice/transistor-switch", "A transistor as a switch") }}, with a wire in place of the generator.

{{ figure("bjt-switch", "The " ~ s.volts ~ " battery feeding a " ~ s.collector_ohms ~ " resistor and the red LED down to the collector of a 2N3904, its emitter to ground, and its base through a " ~ s.base_ohms ~ " resistor to the drive point, which a wire joins to plus or to ground. Open circles mark where the meter's leads go: the red lead on the base or the collector, the black lead on the emitter.") }}

The wire to plus gives the base {{ s.base_current }}, and the collector {{ s.collector_current }}: {{ s.ratio }} times the base current, far below the sheet's gain. The transistor is driven hard on.

1. With the battery off, put the transistor in with its legs in three rows, flat face towards you. Join the emitter's row to the ground row. Put the {{ s.collector_ohms }} resistor between the +9 V rail and the LED's longer leg, and the LED's shorter leg in the collector's row.
2. Put the {{ s.base_ohms }} resistor between the base's row and a free row. Join that row to the ground row with the jumper wire: the transistor is off. Check every wire against the figure.
3. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Clip the battery on last. Touch the black lead to the emitter's row first, then the red lead to the base's row, and write the reading down. Move the red lead to the collector's row, and write that down. Lift both leads, and clip the battery off.
4. Move the jumper wire from the ground row to the +9 V rail: the transistor is on. Clip the battery on last, and read the two voltages as in step 3. The LED lights. Lift both leads, and clip the battery off.

| Drive wire | Base to emitter | Collector to emitter |
| --- | --- | --- |
| to ground, off | close to 0 V | the battery's voltage less the LED's drop at a tiny current, about {{ s.vce_off }} |
| to plus, on | within {{ q.vbe_sat }} | about {{ s.vce_on }}, within the sheet's {{ q.vce_sat }} |

**Check.** Our readings are not the sheet's: it states its figures for {{ q.vbe_sat_condition }}, and the loop's currents are near those, not equal. The second way is the diode test, with the battery off and the transistor out of the breadboard. Select the diode test, as {{ ref("dmm-functions/continuity-diode", "The diode test") }} says. The transistor reads as two diodes with their anodes joined at the base:

{{ figure("bjt-junctions", "An NPN transistor drawn as two diodes: from the base, one diode points to the collector and one to the emitter.") }}

Black lead on the emitter first, then red on the base: a number. Reversed: {{ says("OL") }}. The same between the base and the collector. Between the collector and the emitter: OL both ways. A number where the pattern gives OL, or OL where it gives a number, does not match a working transistor: check the contacts first. Lift both leads.

**Read more.** {{ book() }}.
