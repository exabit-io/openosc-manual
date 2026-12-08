{#! sources: zoyi (both manuals, on the same PDF pages): safety instructions (p5-6), probe safety (p13), multimeter input terminals and jack labels (p28), measurement cautions (p29-31), specifications (p36-37, p39); zoyi (ZT-706S manual only): signal generator notes (p25); zoyi (ZT-703S manual only): the ground of the serial output (PDF p32, printed page 28); IEC 61010 measurement categories, stated generally; board:markings, board:manual, board:probe (what is printed on the case, what the manuals state, and the probe leaflet) !#}
Every input has a highest voltage and current it is built for. Go above it and you can damage the
instrument and be hurt. Look here before you connect anything you have not measured before.

### The multimeter jacks

The marking beside a jack **is** its limit. How far a measuring range goes is not a rating. Voltage
is measured between the jack and **COM**.
{% if board.markings_seen == "instrument" %}
These are the markings on the case of the {{ board.label }} that was photographed for this manual:
{% else %}
These are the markings as the manufacturer's manual for the {{ board.label }} draws them, and as the
manufacturer's own picture of the instrument shows them:
{% endif %}

| Jacks | The marking beside the jack |
|:--------|:------------------|
| **VΩHz** and **COM** | {{ board.markings.v_jack }} |
| **mA** and **COM** | {{ board.markings.ma_jack }} |
| **10A** and **COM** | {{ board.markings.a_jack }} |

The jack marked **VΩHz** is the one OpenOSC's screen calls **V**.

{% if board.id == "zt706s" %}
Check these against your own instrument. The manufacturer's manual does not agree with the case about
the **mA** jack. Its drawing of the jacks shows {{ board.manual.ma_drawing }}. Its table says the jack
takes up to {{ board.manual.ma_table }}, which is also as far as the meter's mA ranges go. The case
allows less than that. Never exceed what is printed beside the jack on **your** instrument, and use the **10A**
jack for more current.
{% else %}
::: {.callout .safety}
Check these against your own instrument before you rely on them. The authors of this manual have not
had a {{ board.label }} in their hands, and on the ZT-706S the drawing in the manufacturer's manual
does not match the case. What is printed beside the jack on **your** instrument is the limit. Never exceed it.
:::

The manufacturer's table agrees with its drawing: the **mA** jack is for up to
{{ board.manual.ma_table }}. Use the **10A** jack for more current.
{% endif %}

As ranges, not as ratings: the multimeter's voltage ranges go to 1000.0 V DC and 750.0 V AC.

CAT III and CAT IV are measurement categories from the safety standard for test instruments, IEC
61010. They name the part of a building's electrical system an input is built to be connected to.
CAT II is a wall socket and whatever plugs into it. CAT III is the building's fixed wiring and its
distribution board. CAT IV is where the supply enters the building. The higher the category, the
larger the surges the input must survive, and the voltage printed with a category is the most that
category allows. That marking is beside the multimeter's V jack and applies to that jack only: the
oscilloscope inputs, the current jacks and the USB port have their own, lower limits.

A category says what an input is built to survive. It does not make a measurement safe. See
{{ ref("safety/mains", "Mains electricity") }}.

### The oscilloscope inputs

{% if board.markings.scope_inputs is defined %}
The case is marked **{{ board.markings.scope_inputs }}** between the two inputs, with no voltage beside
it.
{% endif %}
The manufacturer's manual gives the highest voltage by the position of the switch on the probe, and
warns that more than this may damage the instrument. The voltage counted is the DC voltage plus the
peak of any alternating voltage on top of it. Count it the same way below zero: when the DC voltage is
negative, the lowest point of the wave is the one that counts.

| Probe switch | Maximum input voltage |
|:------|:-----------|
| **X1** range | {{ board.manual.scope_x1 }} |
| **X10** range | {{ board.manual.scope_x10 }} |

"<" means "less than". The manufacturer's probe notes call these the specifications of the probe. How
far the volts per division reach on the screen is not a rating either.

::: {.callout .jargon}
**AC peak** is the highest value an alternating voltage reaches in each cycle, counted from its middle. For
a sine wave it is more than the number a multimeter shows for the same AC voltage. That number is called **RMS**.
:::

{% if board.probe is defined %}
The probe has a leaflet of its own. The probe in the box of the instrument photographed for this
manual is a {{ board.probe.model }}, and its leaflet gives the maximum input voltage as
"{{ board.probe.max_input }}". The leaflet's curve shows that this holds for slow signals only: from
some tens of kilohertz upward, the voltage the probe may take falls as the frequency rises.

Obey both. For slow signals, a voltage inside the manual's limit is also inside the leaflet's. For
fast signals, the leaflet allows less than the manual: read its curve. If your probe is a different
one, read the leaflet that came with it.
{% endif %}

### Never put a voltage on these

The manufacturer strictly prohibits applying a voltage in these modes:

- **current** (see {{ ref("safety/current-jacks", "The current jacks") }}),
- **resistance**,
- **continuity** and **diode**.

Before you measure resistance, continuity, a diode or capacitance, switch off the power of the
circuit and discharge all its capacitors completely, high-voltage ones above all.

Do not apply any external voltage to the **signal generator output**.
{% if board.manual.generator_caution %}
The manufacturer says so, and says that the output shares its ground with the oscilloscope inputs: mind
which wire is which.
{% else %}
The manufacturer's manual for the {{ board.label }} does not mention it. Its manual for the ZT-706S
does, and an output is not built to have a voltage pushed into it. The {{ board.label }} manual does
say that this port, used as the multimeter's serial output, shares its ground with the oscilloscope
probe (page 28).
{% endif %}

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
