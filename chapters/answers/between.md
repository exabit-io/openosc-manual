{#! sources: course/examples.yml (converter-codes, meter-706s, meter-703s, module-sine, dac-200, duty-offset, alias-plan); this manual: the chapter Between voltages and numbers !#}
{% set c = ex("converter-codes") %}{% set a = ex("alias-plan") %}{% set d = ex("duty-offset") %}
{% if board.id == "zt706s" %}{% set m = ex("meter-706s") %}{% set g = ex("module-sine") %}{% else %}{% set m = ex("meter-703s") %}{% set g = ex("dac-200") %}{% endif %}
The questions are in {{ ref("between/try", "Things to try and to work out") }}.

### Work it out

1. **{{ c.codes }} codes, {{ c.bits }} bits,** from {{ c.low }} to {{ c.high }}: two to the power of the bits.
2. **{{ m.step_counts_1 }},** the range's full scale over its counts.
3. **{{ g.step }},** {% if board.id == "zt706s" %}the module's divisor over its clock (nominal), the same as one period over the points.{% else %}one
   period over the steps.{% endif +%}
4. **{{ d.duty }},** {{ d.compare }} over {{ d.counts }}: that share of each cycle at one level and the rest at the
   other, whichever polarity the pin takes.
5. **About {{ a.alias }},** the sine less {% if a.multiple | string != "1" %}{{ a.multiple }} times {% endif %}the rate: {{ a.signal }} less {{ a.rate }}. The sine is
   above half the rate, {{ a.half }}, so it shows as this lower frequency.

### Try it

These are what the firmware's figures lead us to expect, not readings of ours.

6. **{{ m.decimals_1 }} places on the {{ m.range_1 }} range and {{ m.decimals_2 }} on the {{ m.range_2 }} range,**
   from the firmware's figure for each range.
7. **{{ a.signal }} at {{ a.fast }}, and about {{ a.alias }} at {{ a.time }},** as the section's Check says. If
   the readout shows no frequency at the slow setting, read the spectrum's strongest line instead.
