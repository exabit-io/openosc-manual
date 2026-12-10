{#! sources: course/examples.yml (diode-1n4148, diode-1n5817, q-base, ds-2n3904, ds-2n7000, ds-1n4733a), circuits.yml (led); this manual: the chapter Semiconductors !#}
{% set d1 = ex("diode-1n4148") %}{% set d2 = ex("diode-1n5817") %}{% set b = ex("q-base") %}{% set t = ex("ds-2n3904") %}
{% set f = ex("ds-2n7000") %}{% set z = ex("ds-1n4733a") %}{% set led = circuits["led"].facts %}{% set h = ex("q-vih") %}
The questions are in {{ ref("semiconductors/try", "Things to try and to work out") }}.

### Work it out

1. **The 1N5817.** A Schottky diode drops less than a silicon one when it conducts, so less of the supply is lost
   across it, and less heat is made in it.
2. **{{ led.current }}.** The battery's voltage less the LED's drop, divided by the resistor: Ohm's law for what is
   left across the resistor.
3. **{{ b.ib }}.** The collector current divided by the least gain, {{ b.hfe }}. More gain only means the transistor
   needs less; the least gain is the one a design rests on.
4. **Yes.** {{ h.supply }} is above the highest threshold the sheet gives, so every 2N7000 of that sheet starts to
   conduct. How far on is another matter: the sheet states its on-resistance only for {{ f.rds_on_condition }}.
5. **About {{ z.vz }}.** Reverse-biased past its Zener voltage, it holds that voltage and the resistor takes the rest.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. Base to emitter and base to collector should give a number, each about a diode's drop. The other way round, and
   between collector and emitter either way, the meter should show {{ says("OL") }}. That is the two diodes of an NPN
   transistor.
7. It should: the 1N5817 should read the lower number, and each should read {{ says("OL") }} the other way round.
