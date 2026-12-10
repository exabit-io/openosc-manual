{#! sources: course/examples.yml (fault-ok, fault-top, bands-1m, ds-sn63pb37, ds-sac305); circuits/circuits.yml (led) and tools/circuits.py (led_facts); course/datasheets.yml (ds-1n4148: vr; ds-tlhg540: vr_max); this manual: the chapter Building for real !#}
{% set ok = ex("fault-ok") %}{% set top = ex("fault-top") %}{% set big = ex("bands-1m") %}
{% set tin = ex("ds-sn63pb37") %}{% set free = ex("ds-sac305") %}{% set c = circuits["led"].facts %}{% set sd = ex("ds-1n4148") %}{% set led = ex("ds-tlhg540") %}
The questions are in {{ ref("building/try", "Things to try and to work out") }}.

### Work it out

1. **Sn63Pb37 at {{ tin.melting }}, SAC305 at {{ free.melting }},** by each maker's sheet (page {{ tin.melting_page }}
   and page {{ free.melting_page }}).
2. **{{ ok.top_volts }} across each,** half of {{ ok.volts }}, since the two resistors are equal and the same current
   passes through both.
3. **Across the {{ top.top_ohms }} resistor, {{ top.top_volts }};** the other reads {{ top.out_volts }}. The larger
   resistance takes the larger share of the supply.
4. **{{ big.bands }}.**

### Try it

This is what the circuit's figures lead us to expect, not a reading of ours.

5. **Nearly the whole battery, {{ c.battery }}, across the diode, and nearly none across the resistor.** Turned round,
   the diode passes no current, so the resistor drops almost nothing and the supply stands across the part that does
   not conduct. That is the reading the chapter gives for a part that should conduct and does not: here it is the
   wrong way round. The diode may take it: its sheet allows {{ sd.vr }} in reverse ({{ sd.vr_condition }}, page
   {{ sd.vr_page }}), far above the battery. The LED would not: its sheet allows {{ led.vr_max }} in reverse
   ({{ led.vr_max_condition }}, page {{ led.vr_max_page }}), below the battery, which is why the question puts the diode in
   its place. The meter's own small current keeps the reading a little below the battery.
