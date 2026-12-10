{#! sources: board:inside (cell, the charger part; one ZT-706S with its board marked V2.7); wiki:Mod-Battery-Charger; wiki:Settings-Menu (Battery display); src:include/openosc/power/battery.hpp (FullMv 4200, LowMv 3400; line 62: full is the charger's own status line; line 127: while charging the percentage is held at 99); src:src/ui/components/battery_indicator.cpp (lines 68 to 80: CHG in Volts and in Percent, and no bars, until the charger says full; the wiki's Settings-Menu says Percent can reach 100 % early: the source of both releases says otherwise, and we follow the source); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34); general: the kinds of 18650 cell that makers' data sheets describe (nominal voltage, charge voltage, button top and flat top, protected cells) !#}
{#! open: Choose a cell: the voltage that our board charges its cell to is not measured yet (inside.cell.full_charge_v). The wiki gives 4.35 V for the part that the marking on ours matches, and says to confirm the fitted part. Whether the fitted cell has a protection circuit, and whether the board has one of its own, is not known. We have fitted no other cell. !#}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
The manufacturer's manual says to replace the battery with "the same model of 18650 lithium battery" (page 30), and it
names no model. We found no data sheet and no seller for the marking on ours, {{ board.inside.cell.maker_marking }}. So
choose the new cell by what it has to match, and check one thing on your own instrument: the voltage its charger
charges to.

### What the new cell has to match

**The kind.** A rechargeable lithium-ion cell with a nominal voltage of 3.6 V or 3.7 V. Ours is printed
{{ board.inside.cell.nominal_marking }}. The firmware is written for that kind: its battery display counts
{{ charger.wiki_indicator_full }} as a full cell, and it switches the instrument off at about 3.4 V
({{ ref("safety/battery", "When the battery runs low") }}). A lithium iron phosphate cell, sold as LiFePO4 or IFR with
3.2 V, is the wrong kind: this charger would overcharge it.

**The charge voltage.** The data sheet of every cell gives the voltage it may be charged to: 4.20 V for most cells of
this kind, 4.35 V for some. The charger must not charge higher than that. Which of the two the charger in your
instrument does is the thing to find out: see the two subsections below.

**The size and the ends.** An 18650 with a raised button on its plus end, about {{ board.inside.cell.length_mm }} mm long
like ours. Sellers call that a button top. A flat top has no button and is {{ board.inside.cell.name_length_mm }} mm long.
The spring may take up some difference in length. We have fitted no other cell, so we cannot say how much: measure the
cell you take out, and stay close to it.

**Protection.** Some cells carry a small circuit under the sleeve that cuts the cell off when it is shorted, overcharged
or run flat. Sellers call them protected cells, and they are usually a little longer than a bare cell of the same size
code. Ours is {{ board.inside.cell.length_mm }} mm long, and its length does not tell us whether it has one. We do not
know either whether the board has such a circuit of its own. The firmware switches the instrument off when the cell runs low, but that is a program, and it does nothing
about a short circuit or a charger that does not stop. A protected cell of the right length is the careful choice.

**The capacity.** It sets how long a charge lasts. Ours is printed 3400 mAh, which we have not measured. The data sheet of
a cell also gives the highest current to charge it with, and we do not know what our charger gives: we have not measured
it, and have not found the resistor that sets it. Compare the two figures when you can. A capacity far above what the
known makers print on cells of this size is a reason to choose another seller.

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

The marking on ours ends in B, like the first of the two. Micro One's sheet for the part ("ME4086", version V03,
a distributor's copy reached through the wiki's link, read on 10 December 2026) gives the B version 4.35 V, within
4.307 V to 4.393 V (pages 3 and 6). So the marking 4086B, if it is that ME4086B, means
the {{ charger.wiki_charge_voltage }} kind. We have not confirmed that it is, and no reading of ours shows a
{{ charger.wiki_other_charge_voltage }} part.{% if board.inside.cell.full_charge_v %} We measured the cell straight after a full charge: {{ board.inside.cell.full_charge_v }}.{% else %} We have not yet
measured what our board charges its cell to. The cell that came in it gives only its nominal voltage on the sleeve, so
we do not know its charge voltage either.{% endif +%}

### Measure what your charger does

This takes a second meter. It is worth doing once, with the cell you have, before you buy a new one, and again after
the first full charge of a new cell.

1. Charge the instrument until the indicator no longer shows charging.
2. Take out the USB cable and switch the instrument off.
3. Soon after, take the cell out as in {{ ref("opening/cell", "Take the cell out") }}, and lay it on the table.
4. Lift both leads of the second meter and set it to DC volts. Check on its display that DC volts is selected before
   you connect it.
5. Hold the black lead on the flat end of the cell first, then the red lead on the flat top of the button. Keep both
   tips away from the rim around the button: the rim is the minus side.
6. Read the voltage. We take a reading above {{ board.inside.cell.charger_kind_threshold }} to mean the
   {{ charger.wiki_charge_voltage }} kind: that line is ours, between the two versions' ranges in the sheet (page 6). A reading
   at or below it does not show a {{ charger.wiki_other_charge_voltage }} charger: the sheet has the charger's status line high on a
   temperature fault and in sleep as well as at the end of a charge (page 12, Table 1), so the charge may have ended early,
   and a cell that rested or carried a load reads lower.

Without a second meter, the instrument's own **Volts** display gives a first idea, read just after you take the cable
out ({{ ref("safety/battery", "Reading the indicator") }}). It is an estimate, not a measurement.

**If your charger is known to be the {{ charger.wiki_other_charge_voltage }} kind**, choose a cell whose data sheet gives that
charge voltage. It is the usual one for this kind of cell. We cannot say that ours is, as above.

**If it is the {{ charger.wiki_charge_voltage }} kind**, a cell made for {{ charger.wiki_other_charge_voltage }} would be charged above its rating at every
charge. That wears it out quickly, and overcharging is one of the things that make a lithium cell swell, leak or catch
fire. The indicator does not help here: it shows charging until the charger's status line goes high, and a charger of this
kind ends its charge at its own voltage. There are three ways out:

- Fit a cell whose data sheet allows {{ charger.wiki_charge_voltage }} and the charger part's tolerance on it, up to 4.393 V (page 6
  of its sheet).
- Charge the cell outside the instrument, in a charger made for {{ charger.wiki_other_charge_voltage }} cells. This needs no soldering.
- Change the charger part, as {{ ref("mods/charger", "A charger that stops at 4.2 V") }} describes. That is soldering work on a small part.

In the instrument nothing shows when to stop before the charger's own end. While the cable is in, the battery display reads {{ says("CHG") }} in
Volts and in Percent, and the icon shows no bars, until the charger's status line goes high. So until one of the three is
done, charge a {{ charger.wiki_other_charge_voltage }} cell outside the instrument.
