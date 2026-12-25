{#! sources: wiki:Multimeter; wiki:Controls; src:include/openosc/measurement/dmm/terminals.hpp; src:src/application/instruments/meter_keys.cpp; zoyi:jacks (ZT-703S manual, PDF p28); zoyi:measurement (ZT-703S manual, PDF p27); screenshots dmm-vdc, safety-current-a !#}
Every measurement on the multimeter needs two things: a **function**, which is what the meter measures, and
a **jack**, which is the socket the red lead goes into. The black lead always goes into **COM**. The red
lead goes into a different socket depending on the function. This page puts both in one table, so you can
check them before you touch a circuit.

**You need:** the {{ board.label }} and the two test leads.

### The table

The function keys are {{ key("F1") }} to {{ key("F4") }} under the screen. Each key has a group of functions, and each
press moves on to the next function in its group. Press the key until the function you want shows; do not count presses,
because the count depends on the function you were using before. With Remember function on, a group key
returns to the function you last used in that group, so the same rule holds. The rows that change these keys are in
{{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}. On a current function, {{ key("F4") }} selects
milliamps rather than millivolts, so press {{ key("F1") }} first to get back to a voltage group.

| What you measure | Press until it shows | Red lead in | Hint at the top of the screen |
| --- | --- | --- | --- |
| DC voltage | {{ key("F1") }} until {{ says("DC") }} shows at the top left | V | {{ says("COM+V") }} |
| AC voltage | {{ key("F1") }} until {{ says("AC") }} shows at the top left | V | {{ says("COM+V") }} |
| Resistance | {{ key("F2") }} until the zigzag resistor symbol shows | V | {{ says("COM+V") }} |
| Continuity | {{ key("F2") }} until the speaker symbol shows | V | {{ says("COM+V") }} |
| Diode | {{ key("F2") }} until the diode symbol shows | V | {{ says("COM+V") }} |
| Capacitance | {{ key("F2") }} until the capacitor symbol shows | V | {{ says("COM+V") }} |
| DC millivolts | {{ key("F4") }} until the unit reads mV and {{ says("DC") }} shows | V | {{ says("COM+V") }} |
| AC millivolts | {{ key("F4") }} until the unit reads mV and {{ says("AC") }} shows | V | {{ says("COM+V") }} |
| Temperature (thermocouple) | {{ key("F4") }} past AC millivolts, with F4 Temperature on and the junction set | V | {{ says("COM+V") }} |
| DC current | {{ key("F3") }} until {{ says("DC") }} shows | 10A | {{ says("COM+10A") }} |
| AC current | {{ key("F3") }} until {{ says("AC") }} shows | 10A | {{ says("COM+10A") }} |
| DC milliamps | {{ key("F3") }}, then {{ key("F4") }} until {{ says("DC") }} shows with the unit mA | mA | {{ says("COM+mA") }} |
| AC milliamps | {{ key("F3") }}, then {{ key("F4") }} until {{ says("AC") }} shows with the unit mA | mA | {{ says("COM+mA") }} |

The **V** jack is the one for voltage, resistance, continuity, diode, capacitance and temperature. The
current jacks are marked **10A** and **mA**. The black lead always goes into **COM**. The manufacturer prints the
voltage jack as VΩHz (manufacturer's manual, page 24). On AC volts, frequency is a second readout beside the
reading, when it is available. The oscilloscope has its own frequency counter: see
{{ ref("scope-measure/counter", "The frequency counter") }}.
{% if board.id == "zt706s" %}
On the ZT-706S, {{ key("F1") }} has a third position: the AC anti-interference measurement (VFC). The manufacturer's
manual describes it for this model only, and it is reached with one more press of {{ key("F1") }} after AC voltage.
{% else %}
On the ZT-703S, {{ key("F1") }} goes DC then AC only, as the manufacturer's manual describes it (page 23). There is no
anti-interference position on this model.
{% endif %}

{{ key("F4") }} reaches temperature only after AC millivolts, and only when F4 Temperature is on and the junction is set. Without the junction, the next press of {{ key("F4") }} from AC millivolts goes back to DC millivolts. With F4 4-20 mA on, one more press of {{ key("F4") }} after mA AC gives the 4-20 mA loop, described in {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}.
{{ ref("dmm-functions/temperature", "Temperature") }} explains the probe and the junction setting.

{{ shot("dmm-vdc", "Voltage: the hint at the top reads COM+V, so the red lead goes in the V jack.") }}

{{ shot("safety-current-a", "Direct current: the hint reads COM+10A, so the red lead goes in the 10A jack.") }}

### Read the hint before you connect anything

The line at the top of the multimeter screen names the jacks that the current function uses. It is the
meter telling you where the red lead has to go:

- {{ says("COM+V") }}: the red lead goes in the V jack.
- {{ says("COM+10A") }}: the red lead goes in the 10A jack. Current functions only.
- {{ says("COM+mA") }}: the red lead goes in the mA jack. Current functions only.

If the hint and the lead do not agree, stop and move the lead. Then read the function at the top left, the unit
and the hint again before you connect to a circuit.

::: {.callout .safety}
The current jacks have their own rules, including the limits for each one. Read
{{ ref("safety/current-jacks", "The current jacks") }} before you measure current, and
{{ ref("safety/limits", "What the inputs can take") }} for every input.
:::

### The habit: red back to V

After any current measurement, move the red lead back to the V jack before you do anything else. The reason is in {{ ref("safety/current-jacks", "The current jacks") }}.

### What can go wrong

- **The reading is in the wrong unit or makes no sense.** Check the function first: the top left shows the
  kind of measurement (a large AC or DC, a zigzag for resistance, a speaker for continuity), and the bottom
  row shows which group is active.
- **The hint shows a jack you do not have the lead in.** Take the probes off the circuit first. Then move the lead to the
  jack the hint names, or change the function to match the lead. If the function is to be continuity, resistance, diode or
  capacitance, also disconnect the supply before the probes touch the circuit again, and check with DC volts, with the red
  lead in the V jack by then, as in {{ ref("bench/safe", "Stay safe while you build") }}.
- **{{ says("OL") }} on the screen.** On a range you chose by hand, OL means the input is more than that range can show;
  the function may still measure it on a higher range. Lift the leads before you change the range: see
  {{ ref("dmm-tools/ranges", "When the range is overloaded") }}. For continuity, above the beeper's threshold the meter stays silent.
  An open path shows OL, as the picture in {{ ref("dmm-first/continuity", "What open looks like on screen") }} does; that
  has not been checked on an instrument yet. For a diode, OL is that function's open path, not a range: see
  {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.

::: {.callout .try}
Put the red lead in the V jack and press {{ key("F1") }} until DC shows with the unit V and the hint reads {{ says("COM+V") }}.
Then press {{ key("F1") }} again and watch the top left change to AC. Press {{ key("F4") }} until the unit reads millivolts. Put the lead back on
V when you are done, and check the hint once more.
:::

For each function in detail, see {{ ref("dmm-functions", "Every multimeter function") }}. For the first
steps with a real part, start with {{ ref("dmm-first/battery", "Measure a battery") }}.
