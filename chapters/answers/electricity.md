{#! sources: course/examples.yml (q-current-4k7, q-power-4k7, q-series, q-parallel, tol-10k), worked by tools/course.py; this manual: the chapter Electricity !#}
{% set a = ex("q-current-4k7") %}{% set b = ex("q-power-4k7") %}{% set s = ex("q-series") %}{% set p = ex("q-parallel") %}
{% set t = ex("tol-10k") %}
The questions are in {{ ref("electricity/try", "Things to try and to work out") }}.

### Work it out

1. **From {{ t.low }} to {{ t.high }}.** One per cent of {{ t.value }} either way. The meter's own accuracy widens the
   band a little more.
2. **{{ a.current }}.** The current is the voltage divided by the resistance.
3. **{{ b.power }}, {{ b.share }} of its rating.** The power is the voltage times the current.
4. **{{ s.total }}; {{ s.current }}; {{ s.v1 }} across the {{ s.r1 }} and {{ s.v2 }} across the {{ s.r2 }}.** In series
   the resistances add, the one current is the voltage over the total, and each voltage is that current times its
   resistance. The two add up to {{ s.volts }}.
5. **{{ p.total }}, and {{ p.current }}.** Two equal resistors in parallel make half of one. Each carries {{ p.i1 }},
   and the battery gives the two added together.
6. **It is open.** No current flows round the loop, so no other part has a voltage across it, and the whole voltage
   stands across the break.
7. **The point is lower than the common.** The size of the reading is the voltage between the two points; the sign
   says which of them is the higher.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

8. They should, within a digit or two: that is the second law of {{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }},
   met here before its chapter.
9. It should: two resistors in parallel always make less than the smaller of them. Two equal ones make half.
10. The reading should fall when the fingers are wet. Skin conducts a little, and water on it conducts more. That is
    why the fingers stay off the tips when a resistance is read.
