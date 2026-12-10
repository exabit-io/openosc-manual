{#! sources: physics: a lithium cell is charged in two stages, at a steady current until its end voltage is reached and then at that voltage until the current falls (the general method of charging a lithium cell; no published figure copied); this manual: parts/cell (the example cell's charge: constant current, then constant voltage, to its maker's figure), safety/battery (charging the instrument's own battery), opening/cell-choice (the charge voltage a replacement must match); board: inside.cell and onboard("charger") (our print and the wiki's table, as the wiki gives them: wiki Mod-Battery-Charger, "confirm the fitted part"); circuits/parts.yml (no charger, no lithium cell in the kit: the power bank is not a kit part) !#}
{% set load = ex("load-220") %}
A lithium cell is charged in two stages. First the charger holds the current at a steady value while the cell's voltage
rises. When the voltage reaches the cell's end voltage, the charger holds that voltage, and the current falls. The
charge is done when the current has fallen to a small value. The end voltage is the cell's own, set by its maker.
{{ ref("parts/cell", "Cells and batteries") }} gives the charge of an example cell, from its maker's sheet.

{{ figure("cc-cv", "Current and voltage against time through a charge, in the two stages. The shape only: it is not a measurement, and no figure of any cell is read from it.") }}

### Why no cell is charged on the bench

This section charges no cell: the kit has none, and a charger is made for one chemistry and one charge voltage{% if board.inside is defined %}, as
{{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says{% endif %}.

::: {.callout .safety}
A lithium cell that is overcharged, or charged when it is damaged, can vent and burn. The kit has no lithium cell, and
this section charges none. Leave a power bank closed: its cell is charged inside its case, by the bank's own charger.
:::

### What a power bank supplies

A USB power bank is a supply in one case: a lithium cell, its charger and a converter that gives a steady voltage at the
USB socket. The board runs from that voltage. We measure what the converter gives under the board, with the bank connected
last, and then with a load.

You need the board, the bank and its cable, two jumper wires, two clip leads from the kit, a resistor of {{ load.ohms }}
from the kit, and the meter. Join the board's 5V and GND connections to two rows of the breadboard with the jumper wires:
from the sockets of an Uno, or from the pins of a Nano. The same steps then work for both boards.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select DC volts, and check the three things, as
   in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
2. With the bank off the board, put the board in place, join its 5V and GND connections to the two rows with the jumper
   wires, and hold the meter's tips on those two rows with clip leads, as
   {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains: clip the black lead on the GND
   row first, then the red lead on the 5V row. Check that the two rows read 0 V.
3. Connect the bank to the board with its cable, last. Read the voltage on the two rows. This is the converter's output
   with no load but the board's own.
4. Unplug the bank. Put the resistor between the 5V row and the GND row, with the bank still off. Connect the bank last,
   and read the voltage again. The resistor is the load.
5. Work out the current through the resistor: the second reading divided by its value, {{ load.ohms }}, which is about
   {{ load.current }} if the bank gives the voltage of the first reading. That is the added current only. The bank supplies it together with the board's own draw, which we hold no figure for, so the total the bank supplies is not known from these readings, and the kit has no way to measure it at the bank, since that current runs inside the USB cable and the kit has no breakout to open it. Read the figure printed on the bank for its output: that figure is the limit for the added current and the board's draw together. If the bank cannot hold its output, or switches itself off at this load, the
   board stops and its power light goes out, as {{ ref("practice/sketches", "Load a sketch") }} warns. Write down the
   drop from the first reading to the second. How big a drop a bank may show is for you to judge; we do not name one. If you
   cannot read the figure printed on your bank, you cannot complete this check, and we cannot say what the current should be.

### In the instrument

{% if board.inside is defined %}{% set cell = board.inside.cell %}Our cell is printed {{ cell.marking }}, with the maker's mark {{ cell.maker_marking }} on
its sleeve. We have not found a data sheet for it, and we have not measured its full-charge voltage, so this section
gives no end voltage for it. We read {{ cell.rest_v_seen }} across it once, with a second meter, out of the
instrument; we do not know how full it was, so that reading says nothing about the charger.

The part printed {{ onboard("charger").marking }} is {{ onboard("charger").where }}. The wiki's
Mod-Battery-Charger page, which calls itself work in progress, lists two charger parts: {{ onboard("charger").wiki_part }},
at {{ onboard("charger").wiki_charge_voltage }}, and {{ onboard("charger").wiki_other_part }}, at
{{ onboard("charger").wiki_other_charge_voltage }}. It says "confirm the fitted part", and it does not say which board
carries which. We have not confirmed which part our board carries, and we do not say it is a charger.
{% else %}We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
