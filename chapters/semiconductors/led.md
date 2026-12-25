{#! sources: physics: a diode lets current pass in its forward direction only, and in a light-emitting diode the current gives light at the junction, its colour set by the material (the general behaviour of a diode; no published figure copied); datasheet:Vishay Semiconductors, "TLHR540., TLHY540., TLHG540., High Efficiency LED, Ø 5 mm Tinted Diffused Package", document 83012, Rev. 2.6, 09-Sep-2022, p2 (red and yellow: forward voltage, absolute maximum ratings) and p3 (green), printed through ex("ds-tlhg540") from course/datasheets.yml; ex("ohm-loop") (the 9 V battery and the 1 kΩ resistor of the loop); circuits/parts.yml (led-red: the kit's 5 mm red LED, its typical forward voltage at a few milliamperes and at a few microamperes); circuits/circuits.yml (led) through tools/circuits.py (led_facts: the current in the loop from the battery, the resistor and the forward voltage); boards/zt706s.yml (the display's light: not identified); this manual: practice/led (the loop, the current and the drop), bench/kit (the clip leads), , dmm-functions/continuity-diode (the diode test and its forward reading), safety/current-jacks !#}
{% set c = circuits["led"].facts %}
{% set x = ex("ohm-loop") %}
{% set r = ex("led-red") %}
{% set v = ex("ds-tlhg540") %}
A light-emitting diode is a diode that gives light when current passes through it in its forward direction. The kit's LED is a red one, and {{ ref("practice/led", "An LED and its resistor") }} builds it into a loop with a resistor to measure the current.

### What it does

An LED gives light when current flows from its anode to its cathode, and it gives none when the current is reversed. It needs a resistor in series to limit the current, because a small rise in its voltage gives a large rise in current.

### What it looks like

The kit's LED, "{{ r.name }}" in the parts list, is a round package with a domed top. Its two leads differ in length, and the rim of the package has a flat side. {{ figure("led-pair", "A round LED with its longer leg and flat side, beside its symbol. Drawn, not to scale.") }}

On an LED the longer lead is usually the anode, and the flat side of the rim usually marks the cathode. Check the part, because the marks vary, as {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }} says. If the legs have been cut, the diode test tells the two leads apart.

### Its symbol

The symbol is the diode symbol: a triangle with a bar across its point. The triangle points from the anode to the cathode, so current flows in the way the triangle points. Two short arrows leave the symbol to show that it gives light.

### How it is specified, and what may replace it

A replacement LED must be the same colour. Its forward current rating must be no lower than the current the loop passes. Its forward voltage must be known, because the resistor in the loop is worked out from it: the current is the battery's voltage less the forward voltage, divided by the resistor. The brightness, the lens and the size of the package may differ.

The maker's figures for three colours are these, from {{ v.document }}:

| Colour | Forward voltage | Under | Page |
| --- | --- | --- | --- |
| Red | {{ v.vf_red }} | {{ v.vf_red_condition }} | {{ v.vf_red_page }} |
| Yellow | {{ v.vf_yellow }} | {{ v.vf_yellow_condition }} | {{ v.vf_yellow_page }} |
| Green | {{ v.vf_green }} | {{ v.vf_green_condition }} | {{ v.vf_green_page }} |

The sheet's limit on forward current is {{ v.if_max }} ({{ v.if_max_condition }}, page {{ v.if_max_page }}), and its limit on reverse voltage is {{ v.vr_max }} ({{ v.vr_max_condition }}, page {{ v.vr_max_page }}). Above either, the maker promises nothing, and the part may be damaged.

The kit's LED is a generic red one, from the LED assortment in {{ ref("bench/kit", "What to buy") }}. That list gives no figures for it, so we work with typical ones: at a few milliamperes its forward voltage is {{ r.forward }}, and at a few microamperes {{ r.forward_low }}. In the loop of {{ ref("practice/led", "An LED and its resistor") }}, with the battery's {{ x.volts }} and the {{ x.ohms }} resistor, the current is {{ c.current }}. Another colour has its own forward voltage: the table above gives a range.

### How it fails, and how the instrument shows it

On the diode test, a good LED gives a number one way and OL the other. OL both ways: check the contacts first, then suspect the part, since a poor contact also gives OL. A number both ways: it does not match a working diode. An LED put into a circuit the wrong way round does not light and looks like an open one, so check its direction before you blame the part.

### Where it sits in the instrument

The light of the instrument's display is its own backlight. We have not identified the part that makes it.

### Measure it

You need the kit's LED, the breadboard, two jumper wires, the two clip leads from the kit ({{ ref("bench/kit", "What to buy") }}), as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains, the meter, and, for step 6, the resistor and the battery of {{ ref("practice/led", "An LED and its resistor") }}. The LED stays in the same place for every step.

Set up first. Put the LED in the breadboard as {{ ref("practice/led", "An LED and its resistor") }} does: its anode, the longer leg, in row C, and its cathode, the flat side, in row D. Push one jumper wire into row C and one into row D, so that each has a free end. Leave the battery and the resistor out for now.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select the diode test, as in {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}, and check the three things: the diode symbol at the top left, the unit, and the hint, which reads {{ says("COM+V") }}.
2. Clip the black lead on row D, the cathode, first. Then clip the red lead on row C, the anode. Check that neither clip touches the other. Read the forward voltage. Lift both leads.
3. Reverse the leads: clip the black lead on row C first, then the red lead on row D. Read the display. It should show {{ says("OL") }}. Lift both leads.
4. Check: a number one way and OL the other is a working LED. This number is the forward voltage at the meter's own small test current, which no source gives; it need not equal the loop's figure. Step 6 gives the loop's figure.
5. Build the rest of the loop of {{ ref("practice/led", "An LED and its resistor") }} around the LED, without moving it: the resistor from row A to row B, and a jumper wire from row B to row C. The battery stays off. Select DC volts, and check the three things, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
6. Clip the black lead on row D first, then the red lead on row C. Connect the battery last, its red wire to row A and its black wire to row D: the LED lights. Read the voltage across the lit LED. Lift both leads, and disconnect the battery before you take the jumper out, as {{ ref("practice/led", "An LED and its resistor") }} says.
7. Check: the reading is close to {{ c.forward }}, the kit's typical figure at a few milliamperes. It is the second way to the same part.

**Read more.** {{ book() }}.
