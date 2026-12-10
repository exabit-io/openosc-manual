{#! sources: physics: a diode conducts one way, and the voltage a silicon junction needs in order to conduct is its forward voltage; datasheet:Vishay Semiconductors, Small Signal Fast Switching Diodes, 1N4148, document 81857, Rev. 1.6, 07-Nov-2024, p1 (case DO-35 with a black cathode band; absolute maximum ratings), p2 (forward voltage, reverse current); board:inside.measured.ss34_diode_test (one reading, seen once, with the cell out, and its leads and reversed reading); board:inside.parts (ss34: its marking and place); circuits/parts.yml (d-signal: a typical forward voltage and the current it is given at, both typical values); course/examples.yml (diode-1n4148, ds-1n4148, ohm-loop); this manual: dmm-functions/continuity-diode (the diode test), practice/rectifier (a diode's drop in a running circuit), electricity/resistance ("The voltage across one part"), analysis/kirchhoff ("Kirchhoff's two laws") !#}
{% set d = ex("ds-1n4148") %}
{% set k = ex("diode-1n4148") %}
{% set oh = ex("ohm-loop") %}
{% if board.inside is defined %}{% set ss = onboard("ss34") %}{% endif +%}

### What it does

A **diode** passes current in one direction. Current goes in at the **anode** and out at the **cathode**, and very little passes the other way. While a diode conducts, a voltage is across it: the **forward voltage**, which the current needs in order to pass.

### What it looks like

{{ figure("diode-pair", "A diode with a band near one end, the cathode, beside the diode's symbol, with the anode and cathode named.") }}

The kit's 1N4148 is {{ d.case }} (Vishay, page {{ d.case_page }}). Its band is at the cathode end, and the other end is the anode.

{% if board.inside is defined %}
{{ photo("part-charger", "The part printed " ~ ss.marking ~ " on one ZT-706S, board " ~ board.inside.board.revision ~ ", in the picture of the charger area.") }}
{% endif +%}

### Its symbol

The symbol is a triangle with a bar across its tip. The triangle is the anode and the bar is the cathode, so the current flows the way the triangle points. The symbol is drawn beside the picture above. {{ ref("electricity/drawings", "How a circuit drawing is read") }} says how drawings are read.

### How it is specified, and what may replace it

A diode is specified by its forward voltage, its reverse voltage, the current it may carry, and its speed. The kit's 1N4148 has these figures from its maker:

- Forward voltage: {{ d.vf }}, at {{ d.vf_condition }} (Vishay, page {{ d.vf_page }}).
- Reverse voltage: {{ d.vr }}, {{ d.vr_condition }} (page {{ d.vr_page }}).
- Continuous forward current: {{ d.if_max }}, {{ d.if_max_condition }} (page {{ d.if_max_page }}).

The kit's parts list gives a typical forward voltage of {{ k.forward }} at {{ k.forward_current }}, a typical value and not a promise; the maker states only a maximum, {{ d.vf }}, at {{ d.vf_condition }}. The curve below shows the shape of the diode equation, through that typical point; the maker's maximum is marked beside it.

{{ figure("diode-curve", "The shape only: the diode equation through the kit's typical point, with the maker's maximum marked beside it.") }}

A replacement must be the same kind of diode, with a reverse voltage at least as high and a continuous current at least as high, because the circuit may need both. It may have a lower forward voltage, which wastes less power, because the power a conducting diode takes as heat is its forward voltage times the current. Speed matters only where the diode switches quickly.

### How it fails, and how the instrument shows it

A diode fails **open**, when no current passes either way, or **short**, when it passes current both ways. The diode test shows which. A diode that reads {{ says("OL") }} both ways round may have poor contacts, or a test voltage too low for it: check the contacts first, and only then suspect the part. A number both ways round is not the pattern of a working diode. {{ ref("dmm-functions/continuity-diode", "The diode test") }} gives the steps.

A diode that carries more current than its rating heats, and it can fail. Take the supply off ({{ ref("bench/safe", "Stay safe while you build") }}) and find the cause before the part is powered again.

### Where it sits in the instrument

{% if board.inside is defined %}
The instrument has one part printed {{ ss.marking }}, {{ ss.where }}. We read its diode test once, with the cell out and a second meter: {{ board.inside.measured.ss34_diode_test }}, with {{ board.inside.measured.ss34_diode_test_leads }}. With the leads the other way round the reading was {{ board.inside.measured.ss34_diode_test_reversed }}. In that reading it behaves as a diode. We do not know what the part is: its print is all we know.
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

### Measure it

You need the test leads, a battery of {{ oh.volts }} with its clip, a resistor of {{ oh.ohms }}, the diode, and the breadboard ({{ ref("bench/kit", "What to buy") }}). With the same battery and resistor and no diode, the current would be {{ oh.current }}. With the diode in the loop it is a little less.

1. With the battery off, push the resistor into the breadboard with one leg in row A and the other in row B. Push the diode in with its anode (the end without the band) in row B and its cathode (the band end) in row C. Clip the battery on last: its red wire to row A and its black wire to row C.
2. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, select DC volts, and check the three things. Read three voltages in the running loop, each with the black lead on the row at the lower voltage: across the battery, from row C to row A; across the resistor, from row B to row A; and across the diode, from row C to row B. Write all three down. Each is a voltage across one part, as {{ ref("electricity/resistance", "The voltage across one part") }} says.
3. Clip the battery off, and check as {{ ref("bench/safe", "Stay safe while you build") }} says. Lift both leads. Select the diode test, as {{ ref("dmm-functions/continuity-diode", "The diode test") }} says, and check the symbol and the hint {{ says("COM+V") }}. With the battery still off, touch the black lead to row C, then the red lead to row B, and write the reading down.

**Check.** The three voltages of step 2 add up round the loop: the battery's is the resistor's and the diode's added together, within the meter's accuracy ({{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}). The diode's voltage in step 2 is below the maker's maximum, {{ d.vf }}, at {{ d.vf_condition }} (Vishay, page {{ d.vf_page }}), because the loop's current is a little below {{ oh.current }}, which is below the current at which that maximum is stated. Compare the diode test of step 3 with the diode's voltage in step 2. A diode's voltage falls as its current falls, so if the diode test reads lower, the meter's test current is smaller than the loop's.

**Read more.** {{ book() }}.
