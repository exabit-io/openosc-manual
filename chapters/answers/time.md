{#! sources: course/examples.yml (rc-clock, timer-spread, gate-count, resonator-ppm, tol-103, tol-100k); this manual: the chapter Time !#}
{% set r = ex("rc-clock") %}{% set s = ex("timer-spread") %}{% set g = ex("gate-count") %}{% set z = ex("resonator-ppm") %}
{% set tc = ex("tol-103") %}{% set tr = ex("tol-100k") %}
The questions are in {{ ref("time/try", "Things to try and to work out") }}.

### Work it out

1. **{{ r.tau }},** the resistance times the capacitance.
2. **Its tolerance is wider:** the capacitor's is {{ tc.tolerance }} and each resistor's {{ tr.tolerance }}, and the
   frequency follows the product of the two.
3. **{{ s.f_low }} to {{ s.f_high }},** by the sheet's equation at the parts' limits.
4. **{{ g.step }},** one edge over the gate's time: {{ g.relative }} of the signal.
5. **{{ z.off }}** either way: {{ z.ppm }} millionths of {{ z.frequency }}.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. They should agree as far as the readout's digits go, and within one edge of the counter's gate.
