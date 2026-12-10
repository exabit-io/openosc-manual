{#! sources: circuits/circuits.yml (pwm) and tools/circuits.py (pwm_facts: the PWM frequency and the ripple at half duty, from R1 and C1); course/firmware.yml (offset_pwm_start and offset_pwm_top from src/acquisition/frontend.cpp, gen_pwm_compare, gen_pwm_top and reference_hz from include/openosc/generator/waveform.hpp), worked by tools/course.py duty (duty-offset, duty-reference); this manual: practice/pwm (the build and its checks), generator/waveforms, scope-measure/readouts, dmm-tools/statistics, inside/blocks (the block diagram); book citations are printed by book() from the manual's data !#}
{% set c = circuits["pwm"].facts %}
{% set o = ex("duty-offset") %}
{% set rf = ex("duty-reference") %}
{% set fw = ex("firmware") %}
A square wave is high for part of each cycle and low for the rest. The share of the cycle spent high is its duty.
A resistor and a capacitor average the pulses: the voltage on the capacitor settles at the low level plus the duty times
the gap between the high and the low level. So a train of pulses makes a steady voltage, and the duty sets where that
voltage sits.

The instrument uses the same idea. Its front end sets its offsets from pulses averaged into a level{% if board.id == "zt703s" %}, and its 1 kHz reference is a pulse train of its own{% endif %}.

{{ figure("pulses-duties", "Two square waves, each with three cycles: one with a short high part, one with a long one. A dashed line marks each one's average, the low level plus the duty times the gap between the levels.") }}

### The duties the firmware sets

The front end's offset PWM starts with a compare value of {{ o.compare }}, in a period of {{ o.counts }} counts. The output
is high for that many counts of each period, so its duty is {{ o.duty }}. The counter runs from zero to the top of the period,
and the period is the top plus one.

The frequency of that PWM is not printed. Its timer clock is not read by the firmware, so the firmware gives us no figure for
the rate of the pulses, and we do not work one out.
{% if board.id == "zt703s" %}
On the ZT-703S the 1 kHz reference is a pulse train as well: its compare value is {{ rf.compare }} of {{ rf.counts }} counts, so its
duty is {{ rf.duty }}, at {{ fw.reference_hz }}.
{% endif %}

### Measure it

You need the board, the generator, the resistor R1 and the capacitor C1 of the build, the meter and both probes. Build the
circuit as {{ ref("practice/pwm", "A voltage made from pulses") }} says, with its wiring and its checks. This section adds one
thing to that build: the readings at two duties.

1. Set the generator to a square wave at {{ c.pwm_hz }}, with its output on, as {{ ref("generator/waveforms", "Waveform and frequency") }}
   shows. Check that the output reads {{ says("On") }}.
2. Set the duty near one end of its range, using the same steps.
3. Read the high level and the low level on channel 1 with the automatic measurements, and read channel 1's duty, as
   {{ ref("scope-measure/readouts", "Automatic measurements") }} and {{ ref("scope-measure/readouts", "Choose the readouts") }} explain.
   Write the three numbers down.
4. Wait {{ c.five_tau }} for channel 2 to settle. Then read the average on C1 with the meter on DC volts, the leads as step 5 of
   {{ ref("practice/pwm", "A voltage made from pulses") }} gives them, and the statistics on, as
   {{ ref("dmm-tools/statistics", "Statistics") }} shows. Read the average once it settles, then lift the meter leads.
5. Set the duty near the other end of its range, and repeat steps 3 and 4.
6. Write the two duties, the two averages and the two sets of levels down together.

**Check.** Each average is the low level plus the duty times the difference between the high and the low level you read on
channel 1, within the ripple: about {{ c.ripple }} of that difference at half duty, from the resistor and the capacitor at
this frequency. A reading outside that is a fault to look for first in the duty setting and in the wiring.

### In the instrument

{% if board.inside is defined %}The front end sets its offsets by pulses averaged into a level, as the circuit above does. At its
start value the offset PWM's duty is {{ o.duty }}. {{ ref("inside/blocks", "the block diagram") }} names the front end. The frequency of that
PWM is not printed here, as above.{% else %}We have not examined the board of the ZT-703S for its front end, so we do not say how its offsets are set.{% endif +%}

**Read more.** {{ book() }}.
