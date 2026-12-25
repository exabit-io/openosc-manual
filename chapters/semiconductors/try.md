{#! sources: course/examples.yml (diode-1n4148, diode-1n5817, q-base, ds-2n3904, ds-2n7000, ds-1n4733a), circuits.yml (led), worked by tools/course.py and tools/circuits.py; this manual: the sections of this chapter !#}
{% set d1 = ex("diode-1n4148") %}{% set d2 = ex("diode-1n5817") %}{% set b = ex("q-base") %}{% set t = ex("ds-2n3904") %}
{% set f = ex("ds-2n7000") %}{% set z = ex("ds-1n4733a") %}{% set led = circuits["led"].facts %}{% set h = ex("q-vih") %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/semiconductors", "Answers: Semiconductors") }}.

### Work it out

1. The kit's 1N4148 and 1N5817 have typical forward voltages of {{ d1.forward }} and {{ d2.forward }} at a small current.
   Which reads lower on the meter's diode test, and why does that make the second the better choice to waste little
   voltage? ({{ ref("semiconductors/diode-kinds", "Kinds of diode") }})
2. In the circuit of {{ ref("practice/led", "An LED and its resistor") }}, the red LED drops about {{ led.forward }}. What current flows?
   ({{ ref("semiconductors/led", "The light-emitting diode") }})
3. A 2N3904 is to carry {{ b.ic }} into its collector, and its sheet gives it a gain of {{ t.hfe }} at that current.
   What base current is sure to be enough, taking the least gain? ({{ ref("semiconductors/bipolar", "The bipolar transistor") }})
4. The 2N7000's gate threshold is {{ f.vgs_th }} ({{ f.vgs_th_condition }}). An Arduino pin set high on a supply of
   {{ h.supply }} gives close to {{ h.supply }}. Is that above every threshold the sheet allows? ({{ ref("semiconductors/fet", "The field-effect transistor") }})
5. A Zener diode of the kind of {{ z.vz }} is joined the other way round across a supply, through a resistor. What
   voltage does it hold across itself? ({{ ref("semiconductors/diode-kinds", "Kinds of diode") }})

### Try it

6. Put the kit's 2N3904 on the diode test: base to emitter, base to collector, and each pair the other way round.
   Which pairs give a number? ({{ ref("semiconductors/bipolar", "The bipolar transistor") }})
7. Read the 1N4148 and the 1N5817 on the diode test, each both ways round. Does the order agree with question 1?
