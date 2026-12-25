{#! sources: physics: power is voltage times current (P = V × I), the watt is one joule each second; with Ohm's law (V = I × R) a resistor's power is I² × R or V² ÷ R; the heat in a resistor is its power; circuits/parts.yml (the kit's resistors and their quarter-watt rating); parts/resistor (power rating); electricity/resistance (Ohm's law; "The voltage across one part"); electricity/current (the loop and the mA meter in series); course/examples.yml (heat-1k, heat-100, ohm-loop); figure power-curve; board:inside.cell.marking (the cell's printed energy, one ZT-706S, board V2.7); board:inside.cell.capacity_measured (not measured) !#}
{% set heat = ex("heat-1k") %}
{% set hot = ex("heat-100") %}
{% set ohm = ex("ohm-loop") %}
**Power** is how fast energy is used, or turned into another form. Its unit is the **watt**, written W: one watt is one joule of energy each second. A joule is written J.

### Power in a resistor

{{ figure("power-curve", "The heat in one resistor against the current through it, computed from $P = I^2 R$. The curve rises with the square of the current.") }}

A resistor turns electrical power into heat. Its power is the voltage across it times the current through it: **$P = VI$**. Ohm's law ($V = IR$) gives the same power as $I^2 R$, or as this:

$$\frac{V^2}{R}$$

The figure draws the first form for one resistor, so the heat rises faster than the current does.

### Worked with the kit

The loop of {{ ref("electricity/current", "Charge and current") }} has a battery of {{ ohm.volts }} and a resistor of {{ ohm.ohms }}. The current is {{ ohm.current }}, so the resistor takes {{ heat.power }} as heat.

A resistor is rated for the power it can take as heat without overheating ({{ ref("parts/resistor", "How it is specified, and what may replace it") }}). The kit's resistors each may take {{ heat.rating }}, as the kit's parts list says. The loop's {{ heat.power }} is {{ heat.share }} of that. The {{ heat.ohms }} resistor is well within its rating.

The {{ hot.ohms }} resistor is in the kit too. Across the same battery it takes {{ hot.power }}, which is {{ hot.times }} times its rating. A resistor that takes more heat than its rating gets hot, and it can burn out. Across the battery it is above its rating. Instead, lower the voltage across it, because the power falls with the square of the voltage:

$$P = \frac{V^2}{R}$$

So a lower voltage gives much less heat. Or use the {{ heat.ohms }} resistor, which is within its rating across this battery.

A part that is hotter than its neighbours may be taking more power than its rating, or it may be fed by a short. Take the supply off ({{ ref("bench/safe", "Stay safe while you build") }}) and find the cause before the part is powered again.

### Measure it

You need the loop of {{ ref("electricity/current", "Charge and current") }} with the {{ heat.ohms }} resistor, a battery of {{ heat.volts }}, and the meter.

Take the two readings that the steps of {{ ref("electricity/resistance", "Resistance and Ohm's law") }} take: the voltage across the resistor, and the current through it, with a jumper wire in the gap while the voltage is taken. Multiply the voltage by the current.

The check: the product should agree with {{ heat.power }}, within the accuracy of the meter. If it is far out, one of the two readings was taken with the meter in the wrong place, or with the wrong function selected. Check the jacks, the function and the three things again, and take both readings a second time.

{% if board.inside is defined %}
### In the instrument

The sleeve of the cell is printed {{ board.inside.cell.marking }}. Watt-hours are power times time: the energy a cell stores is its nominal voltage times its capacity in ampere-hours, as the print gives it. We have not measured the capacity of this cell, so the watt-hours are the maker's print and not our reading. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says what a replacement must match.
{% endif +%}

**Read more.** {{ book() }}.
