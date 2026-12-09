{#! sources: physics: voltage as the difference of energy per unit of charge between two points (the potential difference); this manual: dmm-functions/dc-voltage ("The measuring range", "Polarity"), dmm-first/battery (the three checks), practice/divider (the chain and its facts), tour/jacks (COM); circuits/circuits.yml (divider); examples ohm-loop and divider (course/examples.yml); circuits/parts.yml (the 9 V battery) !#}
{% set x = ex("ohm-loop") %}
{% set c = circuits["divider"].facts %}
Voltage is the push that drives a current, the flow of charge round a circuit. It is not a property of one point. It exists only between two points, and every voltage reading the meter shows is the difference between the place the red lead touches and the place the black lead touches.

{{ figure("voltage-two-points", "A battery with the meter's two leads across it: the red lead on the plus end, the black lead on the minus end. Drawn, not measured.") }}

### What a voltage is

The battery in the figure has a voltage of {{ x.volts }}. That number belongs to the battery as a whole. It is the push the battery gives between its two ends, and it is measured across them, never from one end alone.

The unit is the volt, written V. The meter does the subtraction for you: the reading is the voltage at the red lead minus the voltage at the black lead. {{ ref("dmm-functions/dc-voltage", "DC voltage") }} gives the rule for the same meter.

### Polarity

A difference has a direction. With the red lead on the plus end of the battery, the reading is positive. Swap the leads, and the same number comes back with a minus sign. The sign tells you which of the two points is the higher one, and nothing more.

The symbol of a battery carries the same information. Its long line is the plus end and its short line the minus end. The symbols of a circuit drawing are read in {{ ref("electricity/drawings", "How a circuit drawing is read") }}.

### The common point

To take a difference, both points must be measured from somewhere. In a circuit one point is chosen as the common point, and every voltage in that circuit is counted from it. It is also called ground, or 0 V. Ground is not earth: earth is the protective wire of a building's mains wiring, and {{ ref("safety/mains", "Mains electricity") }} explains why the two must never be taken for one another. On the meter the jack for the black lead is labelled COM, for common, and the black lead is the one that stays on the common point.

Keep the black lead on the common point and move the red lead from point to point. Each reading is then the voltage of that point, counted from the common. That is why one lead stays put and the other moves. A reading taken with both leads on points other than the common is the difference of two readings, and the next exercise uses that as its check.

### Measure it

{{ figure("voltage-from-common", "Two resistors in a chain on the battery. The black lead stays on the minus end, and the red lead visits the top point and the middle point. Drawn, not measured.") }}

1. Plug the black lead into the jack marked **COM** and the red lead into the jack marked **VΩHz**. Then select DC volts, and check the three things before the probes touch anything: {{ says("DC") }} at the top left, {{ says("V") }} beside the number, and {{ says("COM+V") }} in the hint at the top. If one differs, press {{ key("F1") }} until all three are right, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
2. Touch the black lead to the minus end of the battery first, then the red lead to its plus end. The reading is close to {{ x.volts }}. A battery is rarely exactly its rated voltage, so use the reading you take. Lift both leads.
3. Build the chain of {{ ref("practice/divider", "A voltage divider") }}, with the battery disconnected. Connect the battery last, as in {{ ref("bench/supply", "The order") }}.
4. Keep the black lead on the minus end, the common point. Touch the red lead to the middle point of the chain. The reading is close to {{ c.out }}. That figure is worked out from the parts; we have not measured it.
5. Keep the black lead on the minus end. Touch the red lead to the top point. The reading is close to the battery's voltage from step 2.
6. Check the arithmetic a second way. Lift both leads. Put the black lead on the middle point first, then the red lead on the top point. This reading is the voltage across the upper resistor. It equals the top reading of step 5 minus the middle reading of step 4, within a digit or two of the last place. Lift both leads.

If the readings have a minus sign, the leads are the wrong way round. If the middle point reads the whole battery voltage, the red lead is on the battery's end and not on the chain. Lift the leads, check the connection, and measure again.

### In the instrument

The meter's COM jack is its common for every voltage it reads. The oscilloscope has no COM jack. Each of its channels is read against the ground clip of its probe, and the two clips are joined inside the instrument. So every clip goes to one point of the circuit: {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} sets out the rule.

{% if board.inside is defined %}
We have one reading of the instrument's own common, taken on the open case with the cell out. A second meter's continuity test, on its beeper, from the minus of the cell holder's spring: it {% if board.inside.measured.spring_to_scope_ground %}beeped{% else %}did not beep{% endif %} to the ground of the oscilloscope's sockets, {% if board.inside.measured.spring_to_shield %}beeped{% else %}did not beep{% endif %} to the metal shield, and {% if board.inside.measured.spring_to_com_tab %}beeped{% else %}did not beep{% endif %} to the COM jack's own tab. The generator's ground terminal {% if board.inside.measured.spring_to_generator_ground %}beeped{% else %}did not beep{% endif %} to the same spring, and the metal shell of the USB socket {% if board.inside.measured.usb_shell_to_generator_ground %}beeped{% else %}did not beep{% endif %} to the generator's ground. That is one ZT-706S: {{ board.inside.measured.continuity_how }}.

A beep means the resistance between the two tips is below that meter's threshold, and no beep means it is above the threshold. Neither result says that two points are isolated from each other. Treat every input as part of one instrument, and never connect the meter's leads and a probe to two circuits at different potentials. {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} sets out the rule.
{% endif %}

**Read more.** {{ book() }}
