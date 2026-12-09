{#! sources: board:inside (cell, the charger part; one ZT-706S with its board marked V2.7); wiki:Mod-Battery-Charger; wiki:Settings-Menu (Battery display); src:include/openosc/power/battery.hpp (FullMv 4200, LowMv 3400); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34); general: the kinds of 18650 cell that makers' data sheets describe (nominal voltage, charge voltage, button top and flat top, protected cells) !#}
{#! open: Choose a cell: the voltage that our board charges its cell to is not measured yet (inside.cell.full_charge_v). The wiki gives 4.35 V for the part that the marking on ours matches, and says to confirm the fitted part. Whether the fitted cell has a protection circuit, and whether the board has one of its own, is not known. We have fitted no other cell. !#}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
The manufacturer's manual says to replace the battery with "the same model of 18650 lithium battery" (page 30), and it
names no model. We found no data sheet and no seller for the marking on ours, {{ board.inside.cell.maker_marking }}. So
choose the new cell by what it has to match, and check one thing on your own instrument: the voltage its charger
charges to.

### What the new cell has to match

**The kind.** A rechargeable lithium-ion cell with a nominal voltage of 3.6 V or 3.7 V. Ours is printed
{{ board.inside.cell.nominal_marking }}. The firmware is written for that kind: its battery display counts
{{ charger.wiki_indicator_full }} as full, and it switches the instrument off at about 3.4 V
({{ ref("safety/battery", "When the battery runs low") }}). A lithium iron phosphate cell, sold as LiFePO4 or IFR with
3.2 V, is the wrong kind: this charger would overcharge it.

**The charge voltage.** The data sheet of every cell gives the voltage it may be charged to: 4.20 V for most cells of
this kind, 4.35 V for some. The charger must not charge higher than that. Which of the two the charger in your
instrument does is the thing to find out: see the two subsections below.

**The size and the ends.** An 18650 with a raised button on its plus end, about {{ board.inside.cell.length_mm }} mm long
like ours. Sellers call that a button top. A flat top has no button and is {{ board.inside.cell.name_length_mm }} mm long.
The spring takes up some difference in length. We have fitted no other cell, so we cannot say how much: measure the cell
you take out, and stay close to it.

**Protection.** Some cells carry a small circuit under the sleeve that cuts the cell off when it is shorted, overcharged
or run flat. Sellers call them protected cells, and they are a few millimetres longer than a bare cell. We do not know
whether ours has one: its length would fit either. We do not know either whether the board has such a circuit of its
own. The firmware switches the instrument off when the cell runs low, but that is a program, and it does nothing
about a short circuit or a charger that does not stop. A protected cell of the right length is the careful choice.

**The capacity.** It sets how long a charge lasts, and nothing else. Ours is printed 3400 mAh, which we have not
measured. Any capacity will do. An 18650 printed with 5000 mAh or more is not what it says: the best cells of this size
hold between 3500 and 4000 mAh.

**The seller.** Buy from a seller that names the maker of the cell and has its data sheet. The charge voltage, the
protection and the true capacity are in it.

### What our charger part is

The cell is charged from the USB port, as {{ ref("safety/battery", "Battery and charging") }} says. On our board the
charger is a part marked **{{ charger.marking }}**, {{ charger.where }}.

The OpenOSC wiki has a page about this part ("Mod Battery Charger", which calls itself work in progress). It lists two
versions and gives each a nominal charge voltage: {{ charger.wiki_part }}, {{ charger.wiki_charge_voltage }}, and
{{ charger.wiki_other_part }}, {{ charger.wiki_other_charge_voltage }}. It says that a cell specified for
{{ charger.wiki_other_charge_voltage }} requires a charger with a matching regulation voltage, that the fitted part is to
be confirmed on your board, and how the one part is changed for the other, which is soldering work.

The marking on ours ends in B, like the first of the two.{% if board.inside.cell.full_charge_v %} We measured the cell straight after a full charge: {{ board.inside.cell.full_charge_v }}.{% else %} We have not yet
measured what our board charges its cell to. The cell that came in it gives only its nominal voltage on the sleeve, so
we do not know its charge voltage either.{% endif +%}

### Measure what your charger does

This takes a second meter. It is worth doing once, with the cell you have, before you buy a new one, and again after
the first full charge of a new cell.

1. Charge the instrument until the indicator no longer shows charging.
2. Take out the USB cable and switch the instrument off.
3. Within a few minutes, take the cell out as in {{ ref("opening/cell", "Take the cell out") }}.
4. Set the second meter to DC volts. Hold its red lead on the button of the cell and its black lead on the flat end.
5. Read the voltage. A cell that was charged to 4.20 V reads a little under 4.20 V. A reading above 4.25 V says that
   the charger is the 4.35 V kind.

Without a second meter, the instrument's own **Volts** display gives a first idea, read just after you take the cable
out ({{ ref("safety/battery", "Reading the indicator") }}). It is an estimate, not a measurement.

**If your charger is the 4.20 V kind**, nearly every cell of the right kind is made for it.

**If it is the 4.35 V kind**, the match is a cell whose data sheet allows 4.35 V. A cell made for 4.20 V would be
charged above its rating at every charge. That wears it out quickly, and overcharging is one of the things that make a
lithium cell swell, leak or catch fire. The other way out is the wiki's change of the charger part. Until you have done
one of the two, take the cable out when the indicator shows full, and do not leave the instrument charging where
nobody is.
