{#! sources: course/examples.yml (amp-gain, feedback, comparator-levels, attenuator-divider, probe-split, ds-2n7000), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set a = ex("amp-gain") %}{% set f = ex("feedback") %}{% set c = ex("comparator-levels") %}
{% set d = ex("attenuator-divider") %}{% set n = ex("ds-2n7000") %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/switching", "Answers: Switching and amplifying") }}.

### Work it out

1. Why does a diode go across a coil that a transistor switches off? What would the drain reach without it?
   ({{ ref("switching/transistor-switch", "Switching a coil") }})
2. An amplifier's gain is {{ a.gain }}. What is that in decibels? ({{ ref("switching/amplifier", "What gain is") }})
3. A stage has R2 of {{ f.r2 }} from the output to the minus input and R1 of {{ f.r1 }} from there to the common. What gain does
   it set, and between what limits with 1 % resistors? ({{ ref("switching/opamp", "Feedback") }})
4. At {{ f.f_high }}, how tall can the LM358's output be before its slew rate turns a sine into a triangle?
   ({{ ref("switching/opamp", "Feedback") }})
5. Why does the comparator of {{ ref("switching/comparator", "Switching levels, and hysteresis") }} switch at two levels
   instead of one, and how far apart are they?
6. A {{ d.volts }} battery across {{ d.top_ohms }} over {{ d.bottom_ohms }}: what does the lower resistor have across it?
   ({{ ref("switching/attenuator", "Bringing a large voltage down") }})

### Try it

7. Read the reference signal with the probe at X10 and the channel at 1:1, then at 10:1. What changes, and why?
   ({{ ref("switching/attenuator", "Bringing a large voltage down") }})
