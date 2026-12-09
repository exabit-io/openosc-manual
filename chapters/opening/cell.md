{#! sources: board:inside (the cell, the charger part; the owner's photographs of one ZT-706S with its board marked V2.7); zoyi:battery storage and replacement, fuse replacement (ZT-706S manual, page 30, PDF p34), battery charging (page 29, PDF p33), safety instructions (PDF p6); wiki:Mod-Battery-Charger; wiki:Settings-Menu (Battery display); src:include/openosc/power/battery.hpp; web:US EPA, "Used Lithium-Ion Batteries", https://www.epa.gov/recycle/used-lithium-ion-batteries !#}
{#! open: Replace the cell: how the cell comes out of its holder was not recorded; the owner has been asked again. The photographs show it in place and, in others, the holder empty; the manufacturer's manual gives no steps. The steps say to lift it out with the fingers and to stop if it does not come. No record exists of a replacement cell being fitted. The cap on the plus end is the owner's word ("a cap with vent holes") and one edge-on view; the holes were not counted. !#}
{#! open: Replace the cell, charger: the charge voltage of the cell that is fitted and of any cell a reader chooses, the cell's length, and the regulation voltage of the fitted charger part are not known. The wiki's page on the charger (work in progress) lists 4.35 V and 4.20 V for two parts, says to confirm the fitted part and does not say which board carries which. The text asks the reader to compare and does not say which is right. !#}
**Do not take the cell out if it is swollen, hot or leaking, or shows rust.** The manufacturer's manual says such a
battery should be removed and disposed of at once (page 30). This manual does not tell you how to remove it. What to do
is in the box on {{ ref("safety/battery#damaged", "Battery and charging") }}. If you see such a cell only after the back
is off, touch neither it nor anything else inside, do not switch the instrument on, do not connect a cable, and follow
that box.

What this section says about the cell was read off photographs of {{ board.inside.seen }}. Its board is marked
{{ board.inside.board.revision }}. Another unit, or another revision of the board, may differ. Where yours does, what is
printed on yours counts.

### The cell that is fitted

The instrument takes one {{ board.inside.cell.size }} lithium cell (the manufacturer's manual calls it an 18650 lithium
battery, page 30). The cell in the instrument photographed has a blue sleeve printed
**{{ board.inside.cell.marking }}**, with {{ board.inside.cell.maker_marking }} beside it. The owner says: "There is
{{ board.inside.cell.plus_cap }} on the plus (+) side terminal." In the photographs the plus end of the cell shows a raised
cap, and one view, seen edge-on, shows a dark opening in its side. This manual does not count the holes. Nothing else is
known about the cell beyond that print and that cap. Its length was not measured, so this manual gives none.

The manufacturer's manual says to replace the battery with "the same model of 18650 lithium battery" (page 30). It does
not name a model. The print on the old cell's sleeve is the only description of that model this manual has: read it
before you take the cell out. Hold the new cell next to the old one as well: the same length, the same diameter.

{{ photo("inside-cell-holder", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", with the back off: the cell in its holder, with the meter jacks below it. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the spring at the end of the holder nearest the meter jacks, with the minus end of the cell against it. Mark 2 is the plus end of the cell, {{ board.inside.cell.plus_end }}. Mark 3 is the print on the sleeve.

### Which way round

In the instrument photographed, the minus end of the cell sits against {{ board.inside.cell.negative_end }}. The other
end is the plus end, {{ board.inside.cell.plus_end }}, the top of the instrument. The owner says the plus (+) side faces
up and the negative (-) side faces down. The photographs show {{ board.inside.cell.positive_mark }}. The manufacturer's manual says to pay
attention to the correct polarity when you install the battery (page 30). Fit the new cell the same way round. If the
marks on your instrument or on your cell do not agree with this, or you cannot tell the ends apart, do not fit the cell.

{{ photo("inside-cell-holder-empty", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", taken with the board out of the case: the cell holder with the cell out, the meter jacks below it. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the coil spring at the end of the holder nearest the meter jacks, where the minus end of the cell lies. Mark 2 is the round metal contact at the other end, where the plus end of the cell lies. Mark 3 is the flat metal strip along the floor of the holder. The picture shows the board out of the case; when you change the cell, the board stays in the case.

### The charger

{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
The cell is charged from the USB port, as {{ ref("safety/battery", "Battery and charging") }} says. The board of the instrument
photographed has a part marked **{{ charger.marking }}**. That marking is all that was read.

The wiki's page about the battery charger ("Mod Battery Charger", which calls itself work in progress) lists two charger
parts and gives each a nominal charge voltage: {{ charger.wiki_part }}, {{ charger.wiki_charge_voltage }}, and
{{ charger.wiki_other_part }}, {{ charger.wiki_other_charge_voltage }}. It says that a cell specified for {{ charger.wiki_other_charge_voltage }} requires a
charger with a matching regulation voltage, and that the fitted part is to be confirmed. It does not say which board
carries which part. The firmware's battery display counts {{ charger.wiki_indicator_full }} as full (the same wiki page, and the firmware's own source).

The cell in the instrument photographed is marked {{ board.inside.cell.nominal_marking }}. The part of its sleeve that shows in the photographs gives no
charge voltage.

Before you fit a cell, look up its charge voltage in the data sheet of that cell, and compare it with the two values
above. If you cannot find it, do not fit that cell. This manual does not say which cell is right for your instrument, and
it does not say which of the wiki's two values applies to your board.

### Take the cell out

The photographs show the cell in its holder, an open-topped holder of black plastic with a coil spring at the end nearest
the meter jacks, and, in other photographs, the same holder empty. How the cell was lifted out was not recorded, and the manufacturer's
manual gives no steps for it.

1. Switch the instrument off: hold {{ key("POWER") }} until the bar is full. The instrument saves its settings when it
   switches off, and a battery pull loses every change made since the last save; see
   {{ ref("tour/power", "What is saved when you switch off") }}.
2. Take the USB cable out of the instrument.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Look at the cell before you touch it. If it is swollen, hot or leaking, or shows rust, stop: the rule at the top of
   this section applies.
6. Read the print on the sleeve, and see which end lies against the spring.
7. Lift the cell out of its holder with your fingers. Use no metal tool. If it does not come out under gentle pressure,
   stop, and close the back again as in {{ ref("opening/back", "Open the back, and close it again") }}.
8. Put the cell down where nothing metal can touch it.

While the back is off, do not switch the instrument on, do not connect a cable or a lead, and do not touch a pad with a
probe.

### Fit the cell

The cell goes in last, just before the back goes on. Nothing else inside is touched after it is in.

1. Hold the new cell next to the old one: the same length, the same diameter.
2. Turn the new cell the same way round as the old one lay. The plus end is {{ board.inside.cell.plus_end }}; the minus end
   is against the spring.
3. Lay it into the holder with your fingers. Use no metal tool.
4. Close the back as in {{ ref("opening/back", "Open the back, and close it again") }}.

### Afterwards

With the back closed and the screws in:

1. With no cable connected, hold {{ key("POWER") }} for two seconds to switch on
   ({{ ref("tour/power", "Switching on and off") }}).
2. If it does not switch on, do not connect the USB cable. Open the back in the order of
   {{ ref("opening/cell", "Take the cell out") }}, from its first step to the one that opens the back, and check which way
   round the cell lies. If it lies the right way round, close the back again: a new cell may simply be empty, so connect
   the USB cable, charge it, and switch on again.
3. If it does switch on, connect the USB cable, and check that the indicator shows charging
   ({{ ref("safety/battery", "Battery and charging") }}).

Take the old cell to a battery collection point, never into household waste, as in the box on
{{ ref("safety/battery#damaged", "Battery and charging") }}.
