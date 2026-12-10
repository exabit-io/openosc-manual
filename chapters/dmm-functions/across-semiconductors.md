{#! sources: circuits/circuits.yml (led, rectifier, transistor-switch); circuits/parts.yml (led-red, d-signal, d-schottky, q-npn: typical values from data sheets at small currents); tools/circuits.py (led_facts: battery, forward; rectifier_facts: diode_drop, schottky_drop; switch_facts: base_emitter, collector_on, collector_off); board:inside (parts[ss34]; measured.ss34_diode_test, ss34_diode_test_leads, ss34_diode_test_reversed); this manual: dmm-functions/across, dmm-functions/dc-voltage (the three checks before the leads touch), practice/led, practice/rectifier, practice/transistor-switch, dmm-functions/continuity-diode; book: The Art of Electronics, third edition, the sections of the rectifier and transistor-switch circuits (read for the citation; nothing is copied) !#}
{#! open: The voltage across a diode or a transistor: no figure yet. Every figure is worked out from the practice data (typical values from data sheets at small currents), none was read on an instrument. The transistor's base-to-emitter and collector-to-emitter pairs were not tried with the meter. The part printed SS34 on our board was read once, with the diode test across it in the board and the cell out; it is called a diode and nothing more, and the text does not call it a Schottky diode (the project lead's ruling, until a maker's document for that print is cited). We have not read the voltage across it with the instrument running. !#}
{% set c = circuits["led"].facts %}
{% set r = circuits["rectifier"].facts %}
{% set t = circuits["transistor-switch"].facts %}
The method of {{ ref("dmm-functions/across", "The voltage across one part") }} works on a diode and on a transistor too. Select DC volts and check its three signs first, with both leads lifted, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, steps 2 and 3. The limit on where the leads and the probes may go is the last part of {{ ref("dmm-functions/across", "The voltage across one part") }}.

### A diode

A diode passes current one way. In a running circuit, read DC volts across it, with the red lead on its anode end and the black on its cathode end. For the LED of {{ ref("practice/led", "An LED and its resistor") }}, with its loop closed by the jumper wire, that is red on row C and black on row D.

- **Conducting.** The diode stands at its forward drop. The practice kit's figures are typical values from data sheets, at small currents: {{ c.forward }} for the red LED, {{ r.diode_drop }} for the 1N4148 silicon diode and {{ r.schottky_drop }} for the 1N5817 Schottky diode ({{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }} uses the last two). A Schottky diode stands lower than a silicon one, and any diode stands higher at a larger current.
- **Not conducting.** A diode fitted backwards, or one with no current to pass, is an open part, and the whole voltage stands across it while the part's reverse rating is not exceeded. With the red lead on its anode end, that reading has a minus sign. Above the rating the part can break down, and the reading is then not the supply voltage. We give no figure for the rating here; it is on the part's own data sheet.

The check is the diode test ({{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}), which belongs to a part with the sources off ({{ ref("practice/led", "What the numbers mean") }}). So first disconnect the battery and unclip the generator's signal lead if the circuit has one: with its output off, that lead can still carry the 1 kHz reference. With DC volts, check that the diode's two ends read close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. Only then select the diode test. It shows a forward voltage at the meter's own small current, which should be near the figure you read in the circuit. Afterwards lift both leads, select DC volts again and check its three signs.

{% if board.inside is defined %}
{% set m = board.inside.measured %}
{% set ss = board.inside.parts | selectattr("id", "equalto", "ss34") | first %}
**A diode on our board.** The battery side of the board has a part printed {{ ss.marking }}, {{ ss.where }}. We took it for {{ ss.what }} by a diode test across it in the board, with the cell out. With {{ m.ss34_diode_test_leads }}, it read {{ m.ss34_diode_test }}, and with the leads the other way, {{ m.ss34_diode_test_reversed }}. We read it once. The diode test uses the meter's own small current, so {{ m.ss34_diode_test }} is not the figure the part would stand at in a running circuit. It is a low one beside the 1N4148's {{ r.diode_drop }}. We have not read the voltage across it with the instrument running.
{% endif +%}

### A transistor

A transistor in a switching circuit is either on or off. Read DC volts base to emitter, red lead on the base, and collector to emitter, red lead on the collector. For the NPN 2N3904 of {{ ref("practice/transistor-switch", "A transistor as a switch") }}, with the emitter on the ground row:

| State | Base to emitter | Collector to emitter |
|:------|:------------|:------------|
| On | about {{ t.base_emitter }} | about {{ t.collector_on }} |
| Off | close to 0 V | about {{ t.collector_off }} |

These are the kit's typical figures. A collector reading well above {{ t.collector_on }} while the base reads about {{ t.base_emitter }} says the transistor is not fully on. With the battery connected and the generator's lead lifted off the point marked GEN, nothing drives the base: the transistor is off, and the second row is the one to read. We have not read these pairs with the meter. That section's oscilloscope levels are worked out from the same figures.

**Read more.** {{ book("rectifier") }}. {{ book("transistor-switch") }}.
