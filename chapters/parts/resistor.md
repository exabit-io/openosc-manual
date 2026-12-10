{#! sources: physics: Ohm's law and power, P = V × I, with P = V² / R for a resistor; circuits/parts.yml (the kit's resistors: their values, the pack note "metal film, 1 %, a quarter watt"); examples ohm-loop (volts, ohms, current, power) and ohm-loop-10k and tol-10k (course/examples.yml); this manual: dmm-first/resistor (the parts out of a circuit), dmm-functions/resistance (the three checks and OL), electricity/resistance and electricity/numbers; board:inside (the networks, by their shape and marking, and the parts "printed with a value code and some blank"); photograph part-networks !#}
{% set x = ex("ohm-loop") %}
{% set k = ex("ohm-loop-10k") %}
{% set t = ex("tol-10k") %}
### What it does

A resistor makes it harder for current to pass. A voltage across it drives a smaller current than the same voltage would drive through a plain wire. In a chain of resistors it also takes a share of the voltage.

In the loop of {{ ref("electricity/resistance", "Resistance and Ohm's law") }}, a resistor of {{ x.ohms }} limits the current to {{ x.current }} from the {{ x.volts }} battery. The resistor is the part that sets the current; the battery only supplies the push.

### What it looks like

A leaded resistor is a small body with a wire lead at each end, and its value is printed on it as coloured bands or as a code. The bands are taught in {{ ref("parts/resistor-codes", "Reading a resistor's value") }}. A chip resistor is a small rectangle with a metal end at each side, and it carries a short printed code or nothing at all.

{{ figure("resistor-pair", "A resistor with its leads, and a chip resistor, drawn beside the resistor symbol. Drawn, not measured.") }}

### Its symbol

The resistor's symbol is a zigzag line with a lead at each end. It is the symbol the meter shows at the top left when it is set to resistance, as in {{ ref("dmm-first/resistor", "Measure a resistor") }}. The zigzag is the same whatever the value, and the value is written beside the symbol in a drawing.

### How it is specified, and what may replace it

A resistor is specified by three things. Its **value**, in ohms, is what it does to the current. Its **tolerance**, the allowed distance from that value, is explained in {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}: the kit's note gives a tolerance of {{ t.tolerance }}, and the band of the {{ t.value }} one runs from {{ t.low }} to {{ t.high }}. Its **power rating** is the most power it can turn into heat for long without damage. Power is the voltage across the part times the current through it, measured in watts (W). In the loop with the {{ x.volts }} battery, a {{ k.ohms }} resistor dissipates {{ k.power }}, and a {{ x.ohms }} resistor dissipates {{ x.power }}. Both are well under the quarter watt that the kit's note gives for its resistors.

A replacement must have the same value. It may have a smaller tolerance, which is more exact, and a larger power rating, which takes more heat. It must not have a larger tolerance or a smaller power rating, because it would then be less exact or would overheat. A replacement network must match the old one element by element.

### How it fails, and how the instrument shows it

A resistor can burn open. Its path is then broken, and on resistance the meter shows {{ says("OL") }} with the overload badge, as in {{ ref("dmm-functions/resistance", "Resistance") }}. It can also drift away from its marking, and then the reading lies outside its tolerance band. An overheated resistor goes dark, or cracks, or its body changes colour.

If a resistor is warm, or smells, take the supply off at once and let it cool before you touch it. Then measure it with the supply off, as the steps of {{ ref("bench/safe", "Stay safe while you build") }} say, because a resistor in a powered circuit shares its path with the rest of the circuit.

{% if board.inside is defined %}
### Where it sits in the instrument

{% set p = onboard("networks") %}
Our board has resistor networks on the display side, below the part printed {{ onboard("chip-by-tx-rx").marking }}: two rows of small parts with four terminals on each long side, printed {{ p.marking }}. We know them by their shape and their marking: {{ p.what }}.

{{ photo("part-networks", "The resistor networks printed " ~ p.marking ~ ", on one ZT-706S with board " ~ board.inside.board.revision ~ ", read from a photograph of the board.") }}

Besides these, the board carries many small parts, some printed with a value code and some blank. Our photographs do not give a full list of them, so we do not count them. Two tube-shaped parts with coloured bands beside the VΩHz jack have nothing printed on them that we could read. We do not call them resistors.
{% endif %}

### Measure it

You need the three resistors that {{ ref("bench/kit", "Check the pack when it arrives") }} names, {{ ex("bands-1k").ohms }}, {{ ex("bands-10k").ohms }} and {{ ex("bands-100k").ohms }}, out of any circuit.

1. Disconnect every supply first, and check the points you will touch with DC volts, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then lift the part out of its circuit, if it is in one.
2. Put the black lead in COM and the red lead in the VΩHz jack. Select resistance as in {{ ref("dmm-first/resistor", "Measure a resistor") }}, and check the three things: the zigzag symbol at the top left, the unit beside the number, and the hint, which reads {{ says("COM+V") }}.
3. Touch the black lead to one end of the resistor, then the red lead to the other end. Read the number and its unit. Lift both leads.
4. Check the resistor of {{ t.value }}. Its reading should lie inside the band from {{ t.low }} to {{ t.high }}, widened by the meter's own figure for its range, as in {{ ref("reference/specifications", "Reading an accuracy figure") }}. A value inside its tolerance is the check that the part and the meter both agree.

**Read more.** {{ book() }}.
