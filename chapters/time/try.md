{#! sources: course/examples.yml (rc-clock, timer-spread, gate-count, reciprocal, clock-scale, resonator-ppm), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set r = ex("rc-clock") %}{% set s = ex("timer-spread") %}{% set g = ex("gate-count") %}{% set p = ex("reciprocal") %}
{% set k = ex("clock-scale") %}{% set z = ex("resonator-ppm") %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/time", "Answers: Time") }}.

### Work it out

1. A {{ r.resistor }} resistor and a {{ r.capacitor }} capacitor: what is their time constant?
   ({{ ref("time/rc-clock", "A resistor and a capacitor as a clock") }})
2. Why does the RC clock's frequency spread more from its capacitor than from its resistors?
   ({{ ref("time/rc-clock", "A resistor and a capacitor as a clock") }})
3. The 555 of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} should run at {{ circuits["timer-astable"].facts.frequency }}. Between what limits do its parts' tolerances
   put it? ({{ ref("time/timer", "The 555 timer") }})
4. A counter counts a {{ g.frequency }} signal for {{ g.gate }}. By how much does one edge change its reading?
   ({{ ref("time/counting", "Counting and dividing") }})
5. A {{ z.frequency }} resonator is {{ z.ppm }} parts per million off. How many hertz is that?
   ({{ ref("time/crystal", "The crystal and the ceramic resonator") }})

### Try it

6. Read the 555 of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} on the oscilloscope's readout and on the counter. Do they agree within the
   counter's resolution? ({{ ref("time/counting", "Counting and dividing") }})
