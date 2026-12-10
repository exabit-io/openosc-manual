{#! sources: board:inside (cell, case.lever_tool; our photographs of one ZT-706S with its board marked V2.7; the cell measured with a tape measure, 2026-12-09); our notes of the take-apart, 2026-12-09 (which way round, the button, how the cell came out); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34), battery charging (page 29, PDF p33); src:include/openosc/power/battery.hpp; web:US EPA, "Used Lithium-Ion Batteries", https://www.epa.gov/recycle/used-lithium-ion-batteries !#}
{#! open: Replace the cell: we have fitted no other cell than the one that came in the instrument, so that a cell of another length sits properly in the holder is not tried. What a cell fitted the wrong way round does to the board is not known. !#}
The cell wears out, and it sits in a holder so that it can be changed. This section says what is fitted, how it comes out
and how the new one goes in. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says what the new
cell has to match. If the cell is swollen, leaking, rusty, or got hot, read
{{ ref("opening/cell-damaged", "A damaged cell") }} first.

What we say about the cell comes from {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}. Another
unit, or another revision of the board, may differ. Where yours does, go by what is printed on yours.

### The cell that is fitted

The instrument takes one {{ board.inside.cell.size }} lithium-ion cell (the manufacturer's manual calls it an 18650 lithium
battery, page 30). Ours has a blue sleeve printed **{{ board.inside.cell.marking }}**, with
{{ board.inside.cell.maker_marking }} beside it.

We held it against a tape measure: it is about {{ board.inside.cell.length_mm }} mm long with its button, and
{{ board.inside.cell.diameter_mm }} mm across ({{ board.inside.cell.length_read }}). The name 18650 stands for {{ board.inside.cell.diameter_mm }} mm across and
{{ board.inside.cell.name_length_mm }} mm long, so this cell is about {{ board.inside.cell.length_mm - board.inside.cell.name_length_mm }} mm
longer than its name. Its plus end has {{ board.inside.cell.plus_cap }}; its minus end is {{ board.inside.cell.minus_end_look }}.

{{ photo("inside-cell-holder", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", with the back off: the cell in its holder, with the meter jacks below it. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the spring at the end of the holder nearest the meter jacks, with the minus end of the cell against it. Mark 2 is the plus end of the cell, {{ board.inside.cell.plus_end }}. Mark 3 is the print on the sleeve.

### Which way round

The minus end of the cell, the flat one, sits against {{ board.inside.cell.negative_end }}. The plus end, the one with the
button, is {{ board.inside.cell.plus_end }}, the top of the instrument. The board has
{{ board.inside.cell.positive_mark }}. The manufacturer's manual says to pay attention to the correct polarity when you
install the battery (page 30).

Fit the new cell the same way round. We do not know what a cell fitted the wrong way round does to this board, so
check the two ends before the cell goes in: the flat minus end toward the spring, the button toward the + marks.

{{ photo("inside-cell-holder-empty", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", taken with the board out of the case: the cell holder with the cell out, the meter jacks below it. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the coil spring at the end of the holder nearest the meter jacks, where the minus end of the cell lies. Mark 2 is the round metal contact at the other end, where the plus end of the cell lies. Mark 3 is the flat metal strip along the floor of the holder. The picture shows the board out of the case; when you change the cell, the board stays in the case.

### Take the cell out

1. Switch the instrument off: hold {{ key("POWER") }} until the bar is full. The instrument saves its settings when it
   switches off, and a battery pull loses every change made since the last save; see
   {{ ref("tour/power", "What is saved when you switch off") }}.
2. Take the USB cable out of the instrument.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Look at the cell before you touch it. If it is swollen, leaking, rusty or hot, go on in
   {{ ref("opening/cell-damaged", "A damaged cell") }}. If it is hot now, read
   {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }} first.
6. Read the print on the sleeve, and see which end lies against the spring.
7. Push the cell a little toward the spring with a thumb. Slide {{ board.inside.case.lever_tool }} under the plus end and
   lift that end out of the holder. Then take the cell out with your fingers.
8. Put the cell down where nothing metal can touch both of its ends.

Use a plastic tool for step 7. The metal can of a cell is its minus terminal, right up to the rim around the plus
button, and only the thin sleeve and a ring of insulation keep the two apart. A metal tip that slips there shorts the
cell. We lifted ours with the tip of a screwdriver under the button end, and plastic is what we should have used.

The instrument stays off, and nothing is connected to it, until the back is on again. This job needs no power.

### Fit the cell

The cell goes in last, just before the back goes on.

1. Check the new cell against {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}: the kind, the
   charge voltage, the length and the button.
2. Turn it the right way round: the flat minus end toward the spring, the button toward the + marks.
3. Set the minus end against the spring, push the cell toward the spring, and lower the plus end onto its contact. It
   goes in without force. A cell that has to be forced in is too long for the holder: take it out, and check its length
   and kind against {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}.
4. Check that the cell lies flat in the holder and that each end touches its contact.
5. Close the back as in {{ ref("opening/back", "Open the back, and close it again") }}.

### Afterwards

With the back closed and the screws in:

1. With no cable connected, hold {{ key("POWER") }} for two seconds to switch on
   ({{ ref("tour/power", "Switching on and off") }}).
2. If it does not switch on, do not connect the USB cable yet. Open the back in the order of the steps above and check
   which way round the cell lies. If it lies the right way round, close the back again: a new cell may simply be empty.
   You checked its data sheet's charge voltage against your charger before you fitted it (step 1 of "Fit the cell"). If it
   suits the charger, connect the USB cable, charge it and switch on again; if not, charge it outside the instrument.
3. If it does switch on, connect the USB cable, and check that the indicator shows charging
   ({{ ref("safety/battery", "Battery and charging") }}).
4. After the first full charge, measure what the cell was charged to, once:
   {{ ref("opening/cell-choice", "Measure what your charger does") }}.

### The old cell

A used lithium cell still holds energy. Put tape over both of its ends, put it into a plastic bag by itself, and take it
to a battery collection point or a household hazardous waste site. It never goes into household waste or a recycling
bin, where it can be crushed and start a fire (US EPA, "Used Lithium-Ion Batteries"). A damaged cell needs more care
than that: {{ ref("opening/cell-damaged", "A damaged cell") }}.
