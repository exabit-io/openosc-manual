{#! sources: course/examples.yml (q-joint, q-thevenin, q-source, q-ladder, q-series), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set j = ex("q-joint") %}{% set h = ex("q-thevenin") %}{% set o = ex("q-source") %}{% set l = ex("q-ladder") %}
{% set s = ex("q-series") %}
Work each on paper first. Then build the ones you can from the kit, and let the meter check your working. The answers
are in {{ ref("answers/analysis", "Answers: Working a circuit out") }}.

### Work it out

1. The {{ j.volts }} battery feeds a joint through {{ ex("q-current-4k7").ohms }}; from the joint, {{ ex("bands-10k").ohms }}
   and {{ ex("q-bands-47k").ohms }} go to minus. What current comes into the joint, and what current leaves through
   each branch? ({{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }})
2. In question 4 of {{ ref("electricity/try", "Electricity's questions") }}, {{ s.r1 }} and {{ s.r2 }} share the
   battery. What share of the voltage does each take? ({{ ref("analysis/dividers", "The divider for voltage and for current") }})
3. A source of {{ o.open }} has a resistance of its own of {{ o.rs }}. What voltage does a load of {{ o.ohms_4k7 }}
   get, and how much is lost inside the source? ({{ ref("analysis/source", "A source and its load") }})
4. Two resistors of {{ h.r1 }} divide the {{ h.volts }} battery. What single source and single resistance does the
   divider behave as, and what does a load of {{ h.load_47k }} read?
   ({{ ref("analysis/thevenin", "One source and one resistance in place of a network") }})
5. The battery feeds node A through {{ l.r1 }}; {{ l.r2 }} goes from A to ground; {{ l.r3 }} from A to node B; and
   {{ l.r4 }} from B to ground. Work out the voltages of A and B, step by step.
   ({{ ref("analysis/method", "Working out any circuit, step by step") }})

### Try it

6. Build question 5's circuit, and measure A and B against ground. Do they agree with your working, within the
   resistors' tolerance?
7. Build question 4's divider, and measure its output with nothing on it, then with the {{ h.load_47k }} load. Does the
   loaded reading agree with your single source and single resistance?
