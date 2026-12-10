{#! sources: course/examples.yml (q-vih, q-pullup, ds-ne555, ds-lm358, ds-atmega328p), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set h = ex("q-vih") %}{% set u = ex("q-pullup") %}{% set n = ex("ds-ne555") %}{% set l = ex("ds-lm358") %}{% set b = ex("ohm-loop") %}
Work these out first. The answers are in {{ ref("answers/chips", "Answers: Chips as parts") }}.

### Work it out

1. On a DIP-8 seen from above, lead 1 is at the notch. Which lead is straight across the case from lead 3?
   ({{ ref("chips/pins", "How the leads of a chip are counted") }})
2. Which lead of the NE555 takes the supply, and which is ground? ({{ ref("chips/datasheet", "How a data sheet is read") }})
3. The LM358's sheet gives an absolute maximum supply of {{ l.vs_max }} and a recommended supply of {{ l.vs_rec }}. Is
   the kit's {{ b.volts }} battery inside the recommended range? What is the absolute maximum for?
4. Suppose an ATmega328P runs on {{ h.supply }}. From what input voltage is it sure to read a high?
   ({{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }})
5. With its pull-up of {{ u.r_min }} to {{ u.r_max }} switched on and the pin joined to ground, what current flows from
   a supply of {{ u.supply }}? ({{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }})

### Try it

6. Find lead 1 of the kit's NE555 and LM358 by the mark on each, and count to lead 8.
