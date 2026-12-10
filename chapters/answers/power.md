{#! sources: course/examples.yml (regulator-loop, led-5v, coil-step, q-leak, ds-1n5817, ohm-loop); this manual: the chapter Power !#}
{% set g = ex("regulator-loop") %}{% set y = ex("led-5v") %}{% set k = ex("coil-step") %}{% set q = ex("q-leak") %}
{% set s = ex("ds-1n5817") %}
The questions are in {{ ref("power/try", "Things to try and to work out") }}.

### Work it out

1. **The battery's own resistance.** The drop is that resistance times the current, so the drop over the current is the
   resistance.
2. **About {{ y.current }}:** the pin's {{ y.volts }} less the LED's typical drop, over {{ y.ohms }}.
3. **{{ g.reg_heat }}:** {{ g.drop_heat }} from the drop across it times the load's current, and {{ g.bias_heat }} from the
   input times its own current. All the energy that does not reach the load is heat.
4. **About {{ k.tau }},** the coil's inductance over the resistance in its path, the resistor and the coil's own wire.
5. **At most {{ q.volts }}:** {{ q.current }} through {{ q.ohms }}. The battery's voltage is then almost all across the
   diode.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. The reading with the load should be a little lower. The difference over the load's current is the battery's own
   resistance; a fresh battery gives a small figure, and a flat one a larger.
7. It should be: the sheet's figure is the most at 0.1 A, and the loop's current is far less, so the drop is lower.
