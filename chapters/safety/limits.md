{#! sources: zoyi (both manuals, on the same PDF pages): safety instructions (p5-6), probe safety (p13), multimeter input terminals and jack labels (p28), measurement cautions (p29-31), specifications (p36-37, p39); zoyi (ZT-706S manual only): signal generator notes (p25); zoyi (ZT-703S manual only): the ground of the serial output (PDF p32, printed page 28); IEC 61010 measurement categories, stated generally; board:markings, board:manual, board:probe (what is printed on the case, what the manuals state, and the probe leaflet) !#}
Every input has a highest voltage and current it is built for. Go above it and you can damage the
instrument and be hurt. Look here before you connect anything you have not measured before.

### The multimeter jacks

The marking beside a jack **is** its limit. How far a measuring range goes is not a rating. Voltage
is measured between the jack and **COM**.
{% if board.markings_seen == "instrument" %}
These are the markings on the case of the {{ board.label }} we photographed for this manual:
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
allows less than that. Never exceed what is printed beside the jack on **your** instrument. Before you choose
either jack, work out the largest current the circuit could draw, including the moment it is switched on; if you
cannot, do not measure current. Use the **10A** jack when that current is more than the **mA** jack takes, and only if
it stays below the marking beside the **10A** jack. See {{ ref("safety/current-jacks", "The current jacks") }}.
{% else %}
::: {.callout .safety}
Check these against your own instrument before you rely on them. The authors of this manual have not
had a {{ board.label }} in their hands, and on the ZT-706S the drawing in the manufacturer's manual
does not match the case. What is printed beside the jack on **your** instrument is the limit. Never exceed it.
:::

The manufacturer's table agrees with its drawing: the **mA** jack is for up to
{{ board.manual.ma_table }}. Before you choose either jack, work out the largest current the circuit could draw,
including the moment it is switched on; if you cannot, do not measure current. Use the **10A** jack when that current is
more than the **mA** jack takes, and only if it stays below the marking beside the **10A** jack. See
{{ ref("safety/current-jacks", "The current jacks") }}.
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
warns that more than this may damage the instrument. The figures are peak figures: DC plus AC peak, which is the
voltage at its farthest from zero, at any instant. Take the highest and the lowest voltage the signal can reach,
spikes and switching jumps included, leave off any minus sign, and compare the larger of the two with the figure in
the table. An average, a multimeter's reading and the peak-to-peak height are not that number. If you do not know how
far the signal can go, do not connect: the readouts tell you only after the voltage is already on the input.

| Probe switch | Maximum input voltage |
|:------|:-----------|
| **X1** range | {{ board.manual.scope_x1 }} |
| **X10** range | {{ board.manual.scope_x10 }} |

"<" means "less than". The manufacturer's probe notes call these the specifications of the probe. How
far the volts per division reach on the screen is not a rating either.

::: {.callout .jargon}
**RMS** is the kind of number a multimeter shows for an AC voltage. It is not a peak: a sine wave's peak is larger
than its RMS value.
:::

{% if board.probe is defined %}
The probe has a leaflet of its own. The probe in the box of the {{ board.label }} we photographed for
this manual is a {{ board.probe.model }}, and its leaflet gives its limit in another measure:
"{{ board.probe.max_input }}". That is an RMS figure, not a peak. Compare the signal's RMS value with it, and the
signal's peak with the manual's figure above. Both apply, and neither raises the other.
{% if board.probe.derating is defined %}The leaflet's curve, "{{ board.probe.derating.title }}", shows that its
figure holds for slow signals only. Read from that small graph, the full figure holds up to
{{ board.probe.derating.level_up_to }}; at 1 MHz the curve is down to {{ board.probe.derating.at_1_mhz }}, and at the
highest frequencies to {{ board.probe.derating.lowest }}, all RMS. These are readings of a small graph: the curve in
the leaflet is the authority.{% else %}The leaflet's curve shows that its figure holds for slow signals only: the
voltage the probe may take falls as the frequency rises.{% endif %} If your probe is a different one, read the
leaflet that came with it.

The leaflet also says: "{{ board.probe.combination }}"
{% else %}
The probe has a leaflet of its own. It gives the probe's limit and a curve of how that limit falls as the frequency
rises. Read it, and obey both the leaflet and the table above.
{% endif %}
The same holds for the whole chain from the circuit to the instrument: the input, the probe, and any lead, clip or
adapter between them. The lowest rating among them is the one that applies.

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
3. Find out how far from zero the circuit's voltage can get, either way, spikes included, from the documents of the
   circuit or the equipment it belongs to. A multimeter's reading shows a steady level, not the spikes, and the
   oscilloscope shows them only once they are on its input. The label of its power supply says what the supply is
   meant to give, not that the circuit is separated from mains. If you cannot find out, do not connect.
4. Find the point that is the circuit's common, and put every ground clip on it, as in
   {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. If you do not know which point it is, do not
   connect.
5. Plug the leads into the right jacks for what you measure, and select the right function and
   range. On the multimeter, check the function, the unit and the hint at the top, as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}.
6. Keep your fingers behind the protective collar of the probe.
7. Do not touch the unused jacks while the instrument is connected to a circuit.
8. Before you change the function or range, take the probes off the circuit.

Do not use the instrument near explosive gases or vapours, or in damp surroundings. A low battery
can make results less accurate: recharge it promptly.

::: {.callout .safety}
Above {{ board.manual.caution_ac }} AC or {{ board.manual.caution_dc }} DC, the manufacturer warns, there is a risk of serious harm to your body. When you measure more than
that with an oscilloscope probe, also keep the cover of the USB port firmly closed, so that you
cannot touch its bare metal.
:::

Mains has its own page: {{ ref("safety/mains", "Mains electricity") }}.
