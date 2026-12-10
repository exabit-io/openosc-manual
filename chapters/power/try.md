{#! sources: course/examples.yml (regulator-loop, led-5v, coil-step, q-leak, ds-mc78l05a, ds-1n5817, ohm-loop), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set g = ex("regulator-loop") %}{% set y = ex("led-5v") %}{% set k = ex("coil-step") %}{% set q = ex("q-leak") %}
{% set m = ex("ds-mc78l05a") %}{% set s = ex("ds-1n5817") %}{% set oh = ex("ohm-loop") %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/power", "Answers: Power") }}.

### Work it out

1. A battery reads less with a load on it than with none. What does the difference, divided by the load's current,
   tell you? ({{ ref("power/rails", "A supply rail") }})
2. A red LED and a resistor of {{ y.ohms }} hang on a {{ y.volts }} pin. What current do they take?
   ({{ ref("power/rails", "A supply rail") }})
3. The 78L05 runs from the {{ g.volts }} battery with a {{ g.heavy_ohms }} load. What heat does it make, counting its
   own current to ground, {{ m.iib }} ({{ m.iib_condition }})? ({{ ref("power/regulator", "The linear regulator") }})
4. The kit's {{ k.coil_l }} coil, its {{ k.coil_ohms }} of wire and a {{ k.series_ohms }} resistor are switched on
   together. In what time does the current reach about two thirds of its end? ({{ ref("power/switching", "The switching converter") }})
5. The 1N5817 passes at most {{ s.ir_25 }} backwards ({{ s.ir_25_condition }}). With the battery reversed, at most what
   does the {{ q.ohms }} resistor in series with it read? ({{ ref("power/protection", "Protecting a circuit") }})

### Try it

6. Read the kit's battery with no load, then with the {{ oh.ohms }} resistor across it, and work out its own
   resistance. ({{ ref("power/rails", "A supply rail") }})
7. Read the 1N5817's drop in the loop of {{ ref("power/protection", "Protecting a circuit") }}, forward. Is it under the
   sheet's {{ s.vf_01 }}?
