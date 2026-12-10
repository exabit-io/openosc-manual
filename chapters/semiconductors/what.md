{#! sources: physics: a semiconductor conducts less than a conductor and more than an insulator, and what it is doped with sets how it conducts; n-type silicon carries current by electrons and p-type by holes; a p-n junction passes current when the p side is the more positive and almost none the other way, and breaks down at a large enough reverse voltage; this manual: electricity/materials (conductor and insulator), dmm-functions/continuity-diode (the diode test, its steps and its OL), bench/kit; course/examples.yml (diode-1n4148: the kit's typical forward voltage for the 1N4148 in circuits/parts.yml; ds-1n4148: Vishay 81857, p1 case, p2 the stated maximum); board:inside.measured.ss34_diode_test (one ZT-706S, seen once); figure pn-junction !#}
{% set d = ex("diode-1n4148") %}
{% set m = ex("ds-1n4148") %}
Metals conduct, and glass and plastic insulate ({{ ref("electricity/materials", "Metals, plastics and carbon") }}). A **semiconductor** sits between them. Pure, it carries little current. A trace of another element in it changes that a great deal, and a voltage can then control how much current it carries. Diodes, transistors and chips all use this, and nearly all of them are made of one semiconductor, silicon.

### Silicon with something added

Pure silicon holds its electrons tightly, and it is nearly an insulator. Adding a trace of another element, called **doping**, gives it a way to carry current, in one of two ways.

One kind of doping gives the crystal spare electrons that move freely. That is **n-type** silicon: n for negative, the sign of the carriers. The other kind leaves gaps where an electron is missing. A gap is a **hole**. A neighbouring electron can step into it, and the hole moves the other way, as if it were a positive carrier. That is **p-type** silicon. A piece of either kind is neutral as a whole: doping adds carriers that can move, not net charge.

### Where they meet

A **junction** is where a p region meets an n region in one crystal.

{{ figure("pn-junction", "A block of p-type silicon meeting a block of n-type silicon at a dashed line, the junction. An arrow below shows that current passes from p to n when p is the more positive.") }}

Near the line, electrons from the n side fall into holes on the p side. That leaves a thin layer with no free carriers, and a layer with none passes no current.

Join the p side to the more positive point and the n side to the more negative one, and the voltage pushes carriers towards the line. The layer thins and current passes. This is **forward**. It does not start at once: the junction needs its **forward voltage** first, and the kit's typical figure for the 1N4148 is {{ d.forward }}. It depends on the current. Join them the other way, **reverse**, and the layer widens. Almost no current passes. A large enough reverse voltage breaks the junction down, and then current passes again; a part's data sheet states where.

So one junction passes current from p to n once its forward voltage is reached, and almost none from n to p.

### What is made of it

A **diode** is one junction in a case ({{ ref("semiconductors/diode", "The diode") }}). A **bipolar transistor** is two junctions back to back, with a thin middle region that a small current controls ({{ ref("semiconductors/bipolar", "The bipolar transistor") }}). A **field-effect transistor** works another way: a voltage on its gate controls a channel ({{ ref("semiconductors/fet", "The field-effect transistor") }}). A chip is a great many of these, with resistors and small capacitors, made in one piece of silicon ({{ ref("chips/inside", "What is inside a chip") }}).

### How the instrument shows it

The diode test sends a small current from the red lead through the part and shows the voltage across it. With the red lead on the p side, the junction conducts, and the screen shows its forward voltage. With the leads reversed, nothing passes, and the screen shows {{ says("OL") }} ({{ ref("dmm-functions/continuity-diode", "The diode test") }}).

### Measure it

You need the test leads and the 1N4148 diode ({{ ref("bench/kit", "What to buy") }}): its case is {{ m.case }} (page {{ m.case_page }} of {{ m.document }}). The band marks the cathode, the n side. The other end is the anode, the p side.

1. With both leads lifted, plug the black lead into COM and the red lead into VΩHz, and select the diode test as {{ ref("dmm-functions/continuity-diode", "The diode test") }} says. Check the diode symbol at the top left, and the hint {{ says("COM+V") }}.
2. Touch the black lead to the banded end first, then the red lead to the other end. Write the reading down, and lift both leads.
3. Reverse the diode. Touch the black lead to the unbanded end first, then the red lead to the banded end. Write the reading down, and lift both leads.

**Check.** One way round the screen shows a number, the way with the red lead on the anode. The other way it shows {{ says("OL") }}. The number is of the order of the kit's typical figure for the 1N4148, {{ d.forward }}, though not equal to it. The meter's test current is not the one a figure is given for, and the maker states only a maximum: {{ m.vf }}, for {{ m.vf_condition }} (page {{ m.vf_page }}). OL both ways is most often a poor contact: press the tips onto the bare wire ends, not the body, and repeat. A number both ways is not a working diode.

### In the instrument

The chips on the board, and the diodes and transistors beside them, are made of silicon.{% if board.inside is defined %} One part on our board, printed {{ onboard("ss34").marking }}, behaved like a diode once: with {{ board.inside.measured.ss34_diode_test_leads }}, the diode test read {{ board.inside.measured.ss34_diode_test }}, and with the leads the other way, {{ board.inside.measured.ss34_diode_test_reversed }}. We name it by its print, and what it is we have not established ({{ ref("semiconductors/diode", "The diode") }}).{% endif +%}

**Read more.** {{ book() }}.
