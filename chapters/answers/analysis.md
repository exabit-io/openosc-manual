{#! sources: course/examples.yml (q-joint, q-thevenin, q-source, q-ladder, q-series), worked by tools/course.py; this manual: the chapter Working a circuit out !#}
{% set j = ex("q-joint") %}{% set h = ex("q-thevenin") %}{% set o = ex("q-source") %}{% set l = ex("q-ladder") %}
{% set s = ex("q-series") %}
The questions are in {{ ref("analysis/try", "Things to try and to work out") }}.

### Work it out

1. **{{ j.i_in }} in; {{ j.i_a }} and {{ j.i_b }} out.** The two branches in parallel and the first resistor in series
   give the current in. The joint sits at {{ j.v_joint }}, and each branch carries that voltage over its resistance.
   The two out add up to the one in.
2. **{{ s.share1 }} and {{ s.share2 }}.** Each takes its own share of the two resistances added together:
   {{ s.v1 }} and {{ s.v2 }} of {{ s.volts }}.
3. **{{ o.v_4k7 }}, and {{ o.drop_4k7 }} lost inside.** The current, {{ o.i_4k7 }}, is the source's voltage over the
   two resistances in series; the load's voltage is that current times the load.
4. **A source of {{ h.thevenin_v }} with {{ h.thevenin_r }} in series; a load of {{ h.load_47k }} reads {{ h.loaded_47k }}.**
   The source is the divider's output with nothing on it; the resistance is the two halves in parallel.
5. **A at {{ l.v_a }}, B at {{ l.v_b }}.** The two branches from A, the one through B and the one straight down, are
   one resistance in parallel; with the first resistor that gives {{ l.i1 }}, and A's voltage. B takes its share of A
   through its own pair. The currents down the two branches are {{ l.i2 }} and {{ l.i3 }}, and they add up to the
   current in.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. They should agree, within the tolerance of the resistors and the accuracy of the meter. A reading far off points to
   a resistor in the wrong row, or a value read wrongly from its bands.
7. It should: the unloaded reading is the single source's voltage, and the loaded one is what that source gives through
   its single resistance into the load.
