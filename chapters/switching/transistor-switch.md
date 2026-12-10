{#! sources: physics: a coil's voltage is L times the rate of change of its current, so cutting the current makes the coil's voltage rise until something carries the current on, and a coil's time constant is L over R (the standard relations; no published figure is copied); datasheet:onsemi, "1N5817, 1N5818, 1N5819, 1.0 A Schottky Rectifier", publication 1N5817/D, Rev. 11, August 2021, p1 (maximum ratings) and p2 (maximum instantaneous forward voltage of the 1N5817: 0.32 V at 0.1 A, 0.45 V at 1.0 A), printed through ex("ds-1n5817") from course/datasheets.yml; datasheet:onsemi, "MOSFET, Advanced Small-Signal 2N7000BU / 2N7000TA", 2N7000TA/D, July 2023, Rev. 1, p1 (absolute maximum: 60 V drain to source, 200 mA drain current) and p2 (on-resistance: 5.0 Ω at most, 10 V on the gate, 0.5 A), printed through ex("ds-2n7000") from course/datasheets.yml; circuits/parts.yml (l-1m, the coil's typical resistance; r-1k; d-schottky; q-nfet; bt-9v); circuits/circuits.yml (timer-astable) through tools/circuits.py (astable_facts: the duty of the 555); boards/zt706s.yml (the relay's marking and place); this manual: practice/timer-astable and practice/transistor-switch (the loops), semiconductors/bipolar and semiconductors/fet (the switches on and off), parts/coil (the diode across a coil), practice/tank (the coil's resistance read first), dmm-functions/resistance, scope-first/probe !#}
{% set x = ex("coil-switch") %}
{% set f = ex("ds-2n7000") %}
{% set dd = ex("ds-1n5817") %}
{% set t = circuits["timer-astable"].facts %}
A transistor that is driven hard on is almost a closed switch, and one that is off passes almost no current. The
bipolar transistor and the field-effect transistor do this in the same two states: {{ ref("semiconductors/bipolar", "The bipolar transistor") }}
and {{ ref("semiconductors/fet", "The field-effect transistor") }} measured them on and off. This section switches
something that is not a resistor: a coil.

### Why a coil needs a diode

A coil stores energy in its field. While its current flows, the coil holds that energy. When the current is cut, the
coil's voltage rises, as the rate at which its current falls times its inductance, until something carries the current
on. The coil section warns that this voltage can damage the part that cuts the current. A diode across the coil
carries the current on, and it is the usual way to prevent that damage, as the coil section promised.

### The circuit

The coil is in series with the resistor {{ x.r_series }} from the supply, and its far end goes to the drain of the
2N7000. The source of the 2N7000 goes to the common point. The 1N5817 is across the coil, with its band towards the
supply. The 555 of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} drives the gate of the
2N7000 from its output. The oscilloscope's probe, at X10, is on the drain, and its ground clip is on the common point
(see {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).

The resistor is there because the coil's own wire would not limit the current. With no resistor, the supply would
drive the coil's resistance of {{ x.coil_r }} alone: {{ x.no_resistor_current }}, against the 2N7000's drain-current limit
of {{ f.id_max }} (page {{ f.id_max_page }} of its sheet). The resistor sets the current at {{ x.on_current }}.

{{ figure("coil-switch", "The 555 drives the gate of a 2N7000 that switches a coil from the battery through a resistor. A diode is across the coil. The probe is on the drain. Drawn, not measured.") }}

### What the transistor and the diode do

While the 555's output is high, the 2N7000 is on, and the drain is close to the common point. The coil's current rises
to about {{ x.on_current }}, carried by the resistor. When the output goes low, the transistor is off, but the coil's
current does not stop at once. It goes on through the diode, so the drain is held at the supply plus the diode's drop,
and the current decays with the coil's time constant, its inductance over its resistance: about {{ x.tau_off }} with
the typical resistance of {{ x.coil_r }}. The plateau lasts about five of those time constants, or the whole off time
if that is shorter. The off time of the 555 is {{ x.off_time }}, against {{ x.five_tau_off }} for the typical coil: a
margin of {{ x.margin }}. The coil you measure may differ (see the check below).

{{ figure("coil-switch-trace", "The drain's voltage over two periods of the 555. Expected, drawn from the numbers of the section, not measured: near zero while on, a step a little above the supply at turn-off, falling to the supply, then the supply until the next turn-on.") }}

### What the parts must stand

The series resistor is {{ x.r_series }}, a kit resistor rated at {{ x.heat_rating }}. Its heat, averaged over the 555's
duty of {{ t.duty }}, is {{ x.heat }}. The 2N7000 carries {{ x.on_current }}, against its drain-current limit of
{{ f.id_max }} (page {{ f.id_max_page }} of its sheet). The drain's voltage while on is the current times the on-resistance: at most
{{ x.drain_on }} with the sheet's figure. The sheet gives that figure at 10 V on the gate, and the 555's output is
lower than that, so the true figure is higher; we have not measured it. The diode's drop at the coil's current is
no higher than {{ dd.vf_01 }} (page {{ dd.vf_01_page }} of its sheet: the maximum at 0.1 A; the coil's current is lower,
so its drop is lower). The plateau is therefore no higher than {{ x.clamp }}.

We do not run the coil without the diode. The drain would then rise, at each turn-off, until the 2N7000 breaks down at
its limit of {{ f.vds_max }} (page {{ f.vds_max_page }} of its sheet). The diode prevents that.

### Measure it

You need the 555 circuit of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the 2N7000, the 1N5817,
the kit's coil and resistor, the battery, the meter and the probe. Measure the coil's resistance first, as
{{ ref("practice/tank", "Measure it") }} does, with the coil out of any circuit and the battery off.

1. Measure the coil with the ohms function, as {{ ref("dmm-functions/resistance", "Resistance") }} explains, and write
   down its resistance. It is the coil's own part of the time constant.
2. With the battery off, build the 555 of its section, with its output left free for the next step.
3. Check the diode's band against the drawing, and then build the coil branch: the resistor, the coil and the drain,
   with the 1N5817 across the coil. A diode the wrong way round conducts across the coil while the 2N7000 is on, so the
   coil is bypassed, and the resistor bounds the current through it at {{ x.reversed_current }}, the battery's voltage
   over the resistor.
4. Connect the 2N7000's source to the common point, and its gate to the 555's output, with no resistor between them.
5. Clip the probe to the drain, and its ground clip to the common point. Set the probe to X10 and the channel's probe
   row to 10:1, as {{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }} does, and set the volts per
   division so that the trace fits, as {{ ref("scope-controls/vertical", "Vertical") }} explains. Set the channel to DC coupling, and let the trigger
   follow the drain's fall.
6. Connect the battery last, with its red wire to the supply end of the resistor.
7. Check: while the drain is low, it reads close to 0 V. At each turn-off it rises to a plateau of about the supply plus
   the diode's drop. With the resistance R you measured in step 1, the plateau lasts five times {{ x.coil_l }} divided
   by R, or the whole off time, whichever is shorter. If R is under {{ x.min_coil_r }}, the plateau lasts the whole off
   time, the drain never reads the supply, and the next turn-on finds current still in the coil. That is what such a
   coil does, not a fault. Otherwise the drain reads the supply after the plateau.
8. Check the average. Press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check the three
   things, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to the common point first,
   then the red lead to the drain, and let the statistics settle. The average lies between {{ x.average_low }}, the
   supply for the off share of the period, and {{ x.average_high }}, the same with the diode's drop. A reading in that
   range agrees. Lift both leads, and press {{ key("MODE") }} to go back to the scope.

### In the instrument

{% if board.inside is defined %}On our board, a relay is marked {{ onboard("relay").marking }}, {{ onboard("relay").where }}. A relay has a coil, and something on the board drives it. We have not traced what drives it, or whether a diode sits across its coil.
{% else %}We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}
