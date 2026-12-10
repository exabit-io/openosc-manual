{#! sources: course/examples.yml (converter-codes, meter-706s, meter-703s, module-sine, dac-200, duty-reference, duty-offset, alias-plan), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set c = ex("converter-codes") %}{% set a = ex("alias-plan") %}{% set d = ex("duty-offset") %}
{% if board.id == "zt706s" %}{% set m = ex("meter-706s") %}{% set g = ex("module-sine") %}{% else %}{% set m = ex("meter-703s") %}{% set g = ex("dac-200") %}{% endif %}
Work these out first, then try the ones that need the instrument. The answers are in
{{ ref("answers/between", "Answers: Between voltages and numbers") }}.

### Work it out

1. The oscilloscope's converter gives each sample one code from a fixed list. How many codes are there, and how many
   bits is that? ({{ ref("between/to-number", "A voltage becomes a number") }})
2. The meter's display counts up to {{ m.counts }}. On its {{ m.range_1 }} range, what is the step of the last digit?
   ({{ ref("between/meter", "The meter's counts") }})
{% if board.id == "zt706s" %}3. The generator's module plays a {{ g.hz }} sine as {{ g.points }} points a period. How long is each point held?
   ({{ ref("between/to-voltage", "A number becomes a voltage") }}){% else %}3. On the 200 MHz run mode the converter plays a {{ g.hz }} sine as {{ g.steps }} steps a period. How long is each
   step? ({{ ref("between/to-voltage", "A number becomes a voltage") }}){% endif +%}
4. The front end's offset PWM starts with a compare value of {{ d.compare }} in a period of {{ d.counts }} counts. What
   share of the period is that? ({{ ref("between/pulses", "Pulses as a voltage") }})
5. At {{ a.time }} per division the oscilloscope takes {{ a.rate }}. What frequency does a {{ a.signal }} sine
   appear at? ({{ ref("between/limits", "What steps and rates do to a reading") }})

### Try it

6. Read a 1.5 V cell, an AA or an AAA (none is in the kit), on the meter's two lowest DC ranges, choosing each by
   hand and lifting the leads before each change of range. How many places after the point does each show? ({{ ref("between/meter", "The meter's counts") }}, {{ ref("dmm-tools/ranges", "Auto and manual range") }})
7. Set the generator to a sine of {{ a.signal }} and read the frequency readout at {{ a.fast }} and at {{ a.time }}
   per division. ({{ ref("between/limits", "What steps and rates do to a reading") }})
