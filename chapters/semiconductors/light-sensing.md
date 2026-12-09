{#! sources: physics: light falling on the junction of a photodiode releases charge that gives a current which rises with the light, and a phototransistor amplifies such a current (the general behaviour of the two devices; no published figure copied); datasheet:Vishay Semiconductors, "BPW34, BPW34S, Silicon PIN Photodiode", document 81521, Rev. 2.1, 23-Aug-11, printed through ex("ds-bpw34") from course/datasheets.yml (p1 and p2); datasheet:Vishay Semiconductors, "BPW77NA, BPW77NB, Silicon NPN Phototransistor", document 81527, Rev. 1.5, 08-Sep-08, printed through ex("ds-bpw77n") (p1 and p2); datasheet:Vishay Semiconductors, "TSOP382.., TSOP384.., IR Receiver Modules for Remote Control Systems", document 82491, Rev. 2.1, 27-May-2025, printed through ex("ds-tsop382") (p1 and p2: the photodiode, the preamplifier and the demodulator in one package; the pins; the supply); circuits/parts.yml (u-irrx, the kit's 38 kHz receiver); circuits/circuits.yml (infrared) through tools/circuits.py (infrared_facts: the carrier and the supply the receiver is run from); boards/zt706s.yml (no light sensor named); this manual: practice/infrared (the receiver on a board's 5 V pin), electricity/current (the clip leads hold the meter's tips to the rows), dmm-functions/millivolts (the millivolt function), dmm-functions/continuity-diode (the diode test), semiconductors/led (the LED's diode test); ex("ohm-loop") (the 9 V battery of the kit) !#}
{% set p = ex("ds-bpw34") %}
{% set q = ex("ds-bpw77n") %}
{% set t = ex("ds-tsop382") %}
{% set c = circuits["infrared"].facts %}
{% set x = ex("ohm-loop") %}
A photodiode passes a current that is set by the light falling on it. A phototransistor does the same and amplifies that current. An infrared receiver module puts a photodiode, an amplifier and a demodulator in one case, so that a remote control's signal comes out as one a microprocessor can read.

### What it does

A photodiode is a diode whose junction is open to the light. The light releases charge there, and the current that results rises with the light. The current is small, so it is usually amplified or measured with care. A phototransistor is a transistor with a light-sensitive junction at its base: the light gives a base current, and the transistor passes a larger collector current for it. The infrared receiver adds an amplifier and a demodulator. Its output follows the bursts of a remote control's carrier: it is low while a burst arrives and high between bursts, as {{ ref("practice/infrared", "Signals from a remote control") }} shows.

### What it looks like

The BPW34 is an example of a photodiode, not a part of the kit. It is a miniature, flat, top-view package in clear plastic (page 1 of its sheet). The BPW77N is an example of a phototransistor, also not in the kit: a hermetically sealed TO-18 package with a glass lens and a base terminal (page 1). The kit's infrared receiver has a case of its own with three legs, and {{ ref("practice/infrared", "Signals from a remote control") }} uses it. {{ figure("light-sensing-pair", "A photodiode and a three-leg infrared receiver, drawn, beside the symbols of a photodiode and a phototransistor. Drawn, not measured.") }}

### Its symbol

A photodiode is drawn as a diode with arrows coming in towards it, to show that light is what makes it work. A phototransistor is drawn as a transistor with the same arrows. The infrared receiver is drawn as a box with its three legs named.

### How it is specified, and what may replace it

For a photodiode, the light it responds to must fall within its range, and its reverse voltage must not be exceeded. The BPW34 responds from {{ p.spectral_range }} ({{ p.spectral_range_condition }}, page {{ p.spectral_range_page }}), and its reverse voltage is limited to {{ p.vr_max }} ({{ p.vr_max_condition }}, page {{ p.vr_max_page }}).

For a phototransistor, the collector current it gives at a stated light is the figure that matters. The BPW77NA gives at least {{ q.ica_a }} ({{ q.ica_a_condition }}), and the BPW77NB at least {{ q.ica_b }} (page {{ q.ica_a_page }}). The sheet's collector to emitter limit is {{ q.vceo_max }} (page {{ q.vceo_max_page }}), and its angle of half sensitivity is {{ q.angle }} (page {{ q.angle_page }}).

For the infrared receiver, the carrier it listens for must match the remote control: the kit's receiver listens for a carrier of {{ c.carrier }}. The legs are, in order, {{ t.pins }} (page {{ t.pins_page }}). The sheet's supply range is {{ t.vs_rec }} (page {{ t.vs_rec_page }}).

::: {.callout .safety}
The {{ x.volts }} battery of the kit is above the absolute maximum supply of the receiver, {{ t.vs_max }} (page {{ t.vs_max_page }}), and can damage it. Run the receiver from the board's 5 V pin, as {{ ref("practice/infrared", "Signals from a remote control") }} does; that section gives the supply as {{ c.supply }}.
:::

### How it fails, and how the instrument shows it

A photodiode is a diode, so the diode test reads it as {{ ref("semiconductors/led", "The light-emitting diode") }} describes for an LED: a number one way and OL the other is a working diode. OL both ways: check the contacts first, then suspect the part. A number both ways does not match a working diode.

A receiver whose output never drops low is not powered, as the troubleshooting list in {{ ref("practice/infrared", "Signals from a remote control") }} says. With no burst to receive, its output stays high, near the supply, as that section shows. We have not measured a phototransistor's junctions with the diode test.

### Where it sits in the instrument

We have not identified a light sensor on our board.

### Measure it

The kit has no photodiode or phototransistor. The only part of the kit that might respond to light is the red LED, and we have not measured whether it does. Its legs may give a small voltage in light: we have not measured it. We can try it with the meter alone.

You need the kit's LED, the breadboard, two jumper wires, the two clip leads from the kit, and the meter. Keep the LED out of any circuit, with the battery disconnected.

1. Put the LED in the breadboard, its cathode, the flat side, in one row and its anode, the longer leg, in another row. Push a jumper wire into each of the two rows, so that each has a free end.
2. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select the millivolt function, as {{ ref("dmm-functions/millivolts", "Millivolts") }} explains: the top left reads {{ says("DC") }}, the unit is {{ says("mV") }}, and the hint reads {{ says("COM+V") }}. The voltage may be small, and the millivolt function shows smaller steps than the volts range.
3. Let the two clip leads hold the meter's tips to the jumpers, as {{ ref("electricity/current", "Measure it") }} does. Clip the black tip to the free end of the cathode's jumper first, then the red tip to the free end of the anode's jumper. Check that neither clip touches the other. With both clips fixed, both hands are free.
4. Cover the LED so that no light reaches it, and read the display. Uncover it in a bright room, and read again. While you cover and uncover it, do not touch the LED or the jumpers: a hand's warmth and a moved clip change the reading. Lift both clips.
5. Check: the two readings should differ if the LED gives a voltage in light. If they are the same, the LED gives no voltage this meter can show, and that is also a result. We have not measured it, so this section gives neither number.

The meter's own input resistance is not stated by any source we have read, so a small voltage from the LED may read lower than it really is. For the infrared receiver, the reading that matters is its output, and {{ ref("practice/infrared", "Signals from a remote control") }} is where that is measured.

**Read more.** {{ book() }}
