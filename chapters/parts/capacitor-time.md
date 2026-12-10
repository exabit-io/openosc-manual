{#! sources: physics: a capacitor charged through a resistor R from a source V follows v = V × (1 − e^(−t ÷ RC)) and emptied through R follows v = V × e^(−t ÷ RC), where e is about 2.718; the time constant is τ = R × C; the current is the voltage across the resistor divided by R; the drops around the loop add up to the source (Kirchhoff's second law, named only); this manual: practice/slow-rc, practice/rc-step, parts/capacitor, electricity/resistance ("The voltage across one part"); circuits/circuits.yml (slow-rc and rc-step facts); course/examples.yml (tau-rc, drain-100u); figures charge-curve and discharge-curve (computed from tau-rc) !#}
{% set x = ex("tau-rc") %}
{% set d = ex("drain-100u") %}
{% set s = circuits["slow-rc"].facts %}
{% set r = circuits["rc-step"].facts %}
A capacitor charged through a resistor does not fill at once: it fills quickly at first and ever more slowly. How slowly is set by one number, the **time constant**, which is the resistance times the capacitance.

### Why it slows down

Put a resistor between a source and an empty capacitor. At the first moment the capacitor has no voltage, so the whole source voltage is across the resistor, and the current is the largest it will be: that voltage divided by the resistance. As the capacitor fills, its own voltage rises, less of the source is left across the resistor, and the current falls. The voltages across the two parts always add up to the source ({{ ref("electricity/resistance", "The voltage across one part") }}), so the capacitor creeps towards the source voltage and never quite arrives.

### The time constant

The **time constant**, written τ (the Greek letter tau), is $\tau = RC$, with R in ohms and C in farads, and the answer in seconds. {{ x.ohms }} and {{ x.farads }} give {{ x.tau }}. In one time constant the capacitor covers {{ x.share_one }} of the way to the source voltage. In five it has covered {{ x.share_five }}, and we call it full.

{{ figure("charge-curve", "A capacitor's voltage rising from zero towards the source voltage over five time constants, computed from the time constant of the example above, with one time constant marked.") }}

The curve is computed, not read from any graph: the capacitor's voltage at the time t after the source is joined is

$$V\left(1 - e^{-t/\tau}\right)$$

where e is the number 2.718…, the one that the $e^x$ key of a calculator uses. A smaller R or a smaller C makes τ shorter, and the capacitor fills faster.

### Emptying the same way

A charged capacitor emptied through a resistor follows the mirror image: its voltage is

$$V e^{-t/\tau}$$

After one time constant {{ x.left_one }} is left, and after five {{ x.left_five }}. That is the reason for emptying a capacitor through a resistor for five time constants: {{ d.farads }} through {{ d.ohms }} has τ of {{ d.tau }}, so it is empty, for any practical purpose, after {{ d.five_tau }} ({{ ref("parts/capacitor", "The capacitor") }}).

{{ figure("discharge-curve", "A capacitor's voltage falling from the source voltage towards zero over five time constants, computed from the time constant of the example above, with one time constant marked.") }}

### Measure it

The time constant is the one number the practice circuits use to predict how a capacitor behaves, and two of them let you read it.

1. Work out τ first. Take R1 and C1 from the parts list of {{ ref("practice/slow-rc", "A capacitor slow enough to watch") }} and multiply them, in ohms and farads. The answer is {{ s.tau }}; if yours differs, check the prefixes ({{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}).
2. Build that circuit and follow its "Measure it" steps with the meter: the button empties the capacitor, and releasing it starts the clock. Note the time at which the reading reaches {{ s.one_tau_voltage }}, which is {{ x.share_one }} of the battery's voltage.
3. Note the time at which the reading reaches {{ s.half }}, half the battery's voltage. It should come at {{ s.half_time }}.

**Check.** The time of step 2 agrees with the τ of step 1, and the time of step 3 with {{ s.half_time }}, within what the parts allow: a ceramic or an electrolytic capacitor can be a fifth from its marking ({{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}), and τ moves with it.

### In the instrument

The same arithmetic runs on every scale. With the parts of {{ ref("practice/rc-step", "A capacitor charging through a resistor") }}, τ is {{ r.tau }}, which the oscilloscope shows across a few divisions; with the parts of the slow circuit above it is {{ s.tau }}, which the meter's trend and the oscilloscope's Roll mode follow. The shape is the same, and only the time axis differs.

**Read more.** {{ book() }}.
