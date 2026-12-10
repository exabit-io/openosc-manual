{#! sources: course/examples.yml (q-current-4k7, q-power-4k7, q-series, q-parallel, ohm-loop, tol-10k), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set a = ex("q-current-4k7") %}{% set b = ex("q-power-4k7") %}{% set s = ex("q-series") %}{% set p = ex("q-parallel") %}
{% set t = ex("tol-10k") %}
Work these out on paper first, then try the ones that need the instrument. Write down your answer and how you got it
before you look at {{ ref("answers/electricity", "Answers: Electricity") }}. Each question names the section to read
again.

### Work it out

1. A meter reads {{ t.value }} on a resistor marked {{ t.value }}, 1 %. Between which two readings would it still be
   within its tolerance? ({{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }})
2. A resistor of {{ a.ohms }} is joined across the {{ a.volts }} battery. What current flows through it?
   ({{ ref("electricity/resistance", "Resistance and Ohm's law") }})
3. How much power does that resistor turn into heat, and what share of its rating of {{ b.rating }} is that?
   ({{ ref("electricity/power", "Power and heat") }})
4. Resistors of {{ s.r1 }} and {{ s.r2 }} are in series across the {{ s.volts }} battery. What is their total
   resistance, what current flows, and what is the voltage across each?
   ({{ ref("electricity/series-parallel", "Series and parallel") }})
5. Two resistors of {{ p.r1 }} are in parallel across the same battery. What is their combined resistance, and what
   current does the battery give? ({{ ref("electricity/series-parallel", "Series and parallel") }})
6. A meter on DC volts reads the whole voltage of the battery across one part of a loop, and close to 0 V across every
   other part. What is wrong with that one part? ({{ ref("electricity/short-open", "A short circuit and an open circuit") }})
7. The red lead is on a point of a circuit and the black lead on its common, and the reading has a minus sign. What
   does the sign tell you? ({{ ref("electricity/voltage", "Voltage: a difference between two points") }})

### Try it

8. Build question 4's chain on the breadboard and measure the voltage across each resistor, with nothing taken out
   ({{ ref("electricity/resistance", "The voltage across one part") }}). Do the two add up to the battery's reading?
9. Measure question 5's pair on resistance, out of any circuit. Is the reading less than either resistor alone?
10. Under the conditions of the one exception that {{ ref("electricity/materials", "Conductors and insulators") }} explains,
    the instrument on {% if board.inside is defined %}its cell{% else %}its own power{% endif %}, the USB cable out and nothing
    else connected to the leads, hold the probe tips in your two hands with the meter on resistance, then wet your fingers
    and hold them again. What changes, and why? ({{ ref("electricity/materials", "Conductors and insulators") }})
