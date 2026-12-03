{#! sources: wiki:Multimeter; wiki:Controls; src:include/openosc/measurement/dmm/terminals.hpp; src:src/application/instruments/meter_keys.cpp; zoyi:jacks (ZT-703S manual, PDF p28); zoyi:measurement (ZT-703S manual, PDF p27); screenshots dmm-vdc, safety-current-a !#}
Every measurement on the multimeter needs two things: a **function**, which is what the meter measures, and
a **jack**, which is the socket the red lead goes into. The black lead always goes into **COM**. The red
lead goes into a different socket depending on the function. This page puts both in one table, so you can
check them before you touch a circuit.

**You need:** the {{ board.label }} and the two test leads.

### The table

The function keys are {{ key("F1") }} to {{ key("F4") }} under the screen. Each key has a group of functions, and each
press of a key moves on to the next function in its group. The presses in the table count from a function in another
group. If the meter is already in the group, press the key until the function you want shows. For example, on DC volts
{{ key("F1") }} once gives AC. On a current function, {{ key("F4") }} selects milliamps rather than millivolts, so press
{{ key("F1") }} first to get back to voltage.

| What you measure | Press | Red lead in | Hint at the top of the screen |
| --- | --- | --- | --- |
| DC voltage | {{ key("F1") }} once | V | {{ says("COM+V") }} |
| AC voltage | {{ key("F1") }} twice | V | {{ says("COM+V") }} |
| Resistance | {{ key("F2") }} once | V | {{ says("COM+V") }} |
| Continuity | {{ key("F2") }} twice | V | {{ says("COM+V") }} |
| Diode | {{ key("F2") }} three times | V | {{ says("COM+V") }} |
| Capacitance | {{ key("F2") }} four times | V | {{ says("COM+V") }} |
| DC millivolts | {{ key("F4") }} once | V | {{ says("COM+V") }} |
| AC millivolts | {{ key("F4") }} twice | V | {{ says("COM+V") }} |
| Temperature (thermocouple) | {{ key("F4") }} three times | V | {{ says("COM+V") }} |
| DC current | {{ key("F3") }} once | 10A | {{ says("COM+10A") }} |
| AC current | {{ key("F3") }} twice | 10A | {{ says("COM+10A") }} |
| DC milliamps | {{ key("F3") }} once, then {{ key("F4") }} | mA | {{ says("COM+mA") }} |
| AC milliamps | {{ key("F3") }} once, then {{ key("F4") }} twice | mA | {{ says("COM+mA") }} |

The **V** jack is the one for voltage, resistance, continuity, diode, capacitance and temperature. The
current jacks are marked **10A** and **mA**. The black lead always goes into **COM**. The manufacturer prints the
voltage jack as VΩHz (manufacturer's manual, page 24).
{% if board.id == "zt706s" %}
On the ZT-706S, {{ key("F1") }} has a third position: the AC anti-interference measurement (VFC). The manufacturer's
manual describes it for this model only, and it is reached with one more press of {{ key("F1") }} after AC voltage.
{% else %}
On the ZT-703S, {{ key("F1") }} goes DC then AC only, as the manufacturer's manual describes it (page 23). There is no
anti-interference position on this model.
{% endif %}

The third press of {{ key("F4") }} takes you to temperature, for a thermocouple plugged into COM and V.
{{ ref("dmm-functions/temperature", "Temperature") }} explains the probe and the junction setting.

{{ shot("dmm-vdc", "Voltage: the hint at the top reads COM+V, so the red lead goes in the V jack.") }}

{{ shot("safety-current-a", "Direct current: the hint reads COM+10A, so the red lead goes in the 10A jack.") }}

### Read the hint before you connect anything

The line at the top of the multimeter screen names the jacks that the current function uses. It is the
meter telling you where the red lead has to go:

- {{ says("COM+V") }}: the red lead goes in the V jack.
- {{ says("COM+10A") }}: the red lead goes in the 10A jack. Current functions only.
- {{ says("COM+mA") }}: the red lead goes in the mA jack. Current functions only.

If the hint and the lead do not agree, stop and move the lead. Then read the function at the top left and in
the bottom row again before you connect to a circuit.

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
- **The hint shows a jack you do not have the lead in.** Take the probes off the circuit first. Then move the lead to
  the jack the hint names, or change the function to match the lead.
- **{{ says("OL") }} on the screen.** The value is beyond what the meter can measure in this function. This is
  not a fault by itself; see {{ ref("dmm-tools/ranges", "Auto and manual range") }}.

::: {.callout .try}
Put the red lead in the V jack and press {{ key("F1") }} once. Then press {{ key("F1") }} again and watch the
top left change from DC to AC. Press {{ key("F4") }} once and read the unit: millivolts. Put the lead back on
V when you are done, and check the hint once more.
:::

For each function in detail, see {{ ref("dmm-functions", "Every multimeter function") }}. For the first
steps with a real part, start with {{ ref("dmm-first/battery", "Measure a battery") }}.
