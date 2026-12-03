{#! sources: zoyi:safety instructions (PDF p5-6), probe safety (PDF p13), signal generator notes (PDF p25), multimeter input terminals and jack labels (PDF p28), measurement cautions (PDF p29-31), specifications (PDF p36-37, p39); IEC 61010 measurement categories, stated generally !#}
Every input has a highest voltage and current it is built for. Go above it and you can damage the
instrument and be hurt. Look here before you connect anything you have not measured before.

{% if board.id == "zt706s" %}
### The multimeter jacks

The marking beside a jack **is** its limit. How far a measuring range goes is not a rating. Voltage
is measured between the jack and **COM**. These are the markings on the case:

| Jacks | The limit, as printed beside the jack |
|:--------|:------------------|
| **VΩHz** and **COM** | 600V CAT IV, 1000V CAT III |
| **mA** and **COM** | 250V MAX, 250mA MAX, FUSED |
| **10A** and **COM** | 250V MAX, 10A MAX, FUSED |

The jack marked **VΩHz** is the one OpenOSC's screen calls **V**.

The manufacturer disagrees with itself about the **mA** jack. The meter's mA ranges go to 660 mA,
and the jack table in its manual gives 660 mA for this jack, but the marking says 250 mA. Never
exceed what is printed beside the jack on **your** instrument, and use the **10A** jack for more
current.

As ranges, not as ratings: the multimeter's voltage ranges go to 1000.0 V DC and 750.0 V AC.

CAT III and CAT IV are measurement categories from the safety standard for test instruments, IEC
61010. They name the part of a building's electrical system an input is built to be connected to.
CAT II is a wall socket and whatever plugs into it. CAT III is the building's fixed wiring and its
distribution board. CAT IV is where the supply enters the building. The higher the category, the
larger the surges the input must survive, and the voltage printed with a category is the most that
category allows. That marking is beside the multimeter's V jack and applies to that jack only: the
oscilloscope inputs, the current jacks and the USB port have their own, lower limits.

### The oscilloscope inputs

The manufacturer gives the highest voltage by the position of the switch on the probe, and warns
that more than this may damage the instrument. The voltage counted is the DC voltage plus the highest
point of any alternating voltage on top of it.

| Probe switch | Maximum input voltage |
|:------|:-----------|
| **X1** range | <150V (DC+AC peak) |
| **X10** range | <300V (DC+AC peak) |

"<" means "less than". The manufacturer's probe notes call these the specifications of the probe.

::: {.callout .jargon}
**AC peak** is the highest value an alternating voltage reaches in each cycle. It is more than the
number a multimeter normally shows for the same AC voltage.
:::
{% else %}
::: {.callout .safety}
No manufacturer's manual for the {{ board.label }} was available when this manual was written, so
the highest voltage, current and category of its inputs are **not** given here. Do not guess them,
and do not borrow the figures of another model. Read the ratings printed on your instrument and on
the paper that came with it, and never exceed them.
:::
{% endif %}

### Never put a voltage on these

The manufacturer strictly prohibits applying a voltage in these modes:

- **current** (see {{ ref("safety/current-jacks", "The current jacks") }}),
- **resistance**,
- **continuity** and **diode**.

Before you measure resistance, continuity, a diode or capacitance, switch off the power of the
circuit and discharge all its capacitors completely, high-voltage ones above all.

Do not apply any external voltage to the **signal generator output**. It shares its ground with the
oscilloscope inputs, so mind which wire is which.

### Before every measurement

1. Look at the case and the insulation near the input jacks for cracks or damage. Do not use a
   damaged instrument.
2. Check that the front and rear covers are closed.
3. Find out the highest voltage the circuit can have, for example from the label of its power
   supply. If you cannot find out, do not connect.
4. Plug the leads into the right jacks for what you measure, and select the right function and
   range.
5. Keep your fingers behind the protective collar of the probe.
6. Do not touch the unused jacks while the instrument is connected to a circuit.
7. Before you change the function or range, take the probes off the circuit.

Do not use the instrument near explosive gases or vapours, or in damp surroundings. A low battery
can make results less accurate: recharge it promptly.

::: {.callout .safety}
Above 25 V AC or 36 V DC there is a risk of serious harm to your body. When you measure more than
that with an oscilloscope probe, also keep the cover of the USB port firmly closed, so that you
cannot touch its bare metal.
:::

Mains has its own page: {{ ref("safety/mains", "Mains electricity") }}.
