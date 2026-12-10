{#! sources: web:US EPA, "Used Lithium-Ion Batteries", https://www.epa.gov/recycle/used-lithium-ion-batteries; web:US EPA, "Tip Sheet: End-of-Life Household Small Format Damaged and Defective Batteries" (EPA 530-F-26-004, June 2026), https://www.epa.gov/system/files/documents/2026-05/collecting_household_small_format_damaged_and_defective_batteries.pdf (the signs of damage, gloves, tape over the terminals, one battery to a bag, sand or cat litter in a plastic container, the household hazardous waste site, no air transport); zoyi:battery storage and replacement (ZT-706S manual, page 30, PDF p34); board:inside (case.lever_tool); general practice for handling a damaged lithium cell !#}
{#! open: A damaged cell: we have not had a damaged cell in this instrument. The steps are the ordinary change of the cell, with the care that the US EPA's two sheets ask for and general practice. Rules for waste differ between countries and towns; the text names the kinds of place and tells the reader to ask. !#}
A cell is damaged if it is swollen, leaks, shows rust or a crust at its ends, smells, or gets hot when nothing is asking
much of it. A damaged cell is not charged again and not used again, because it can vent or catch fire when it is
charged. It comes out, a new one goes in, and the old one goes to a place that takes damaged lithium batteries. The manufacturer's manual says it in one sentence: such a battery
should be removed at once and disposed of (page 30).

The job is the ordinary change of the cell in {{ ref("opening/cell", "Replace the cell") }}, with the differences below.

### If it is hot, smoking or hissing, wait first

This is the one case in which you do not open the case at once.

1. Take out the USB cable.
2. Carry the instrument outdoors, to a place where nothing can burn: stone, concrete or bare ground, away from
   buildings and cars. If it is too hot to hold, carry it on a shovel or a metal tray.
3. Keep away from it and from its smoke, which is poisonous. If it burns, call the fire service.
4. Leave it until it is cold to the touch and stays cold. Then go on below.

### What to have ready

- Safety glasses and nitrile gloves. The liquid inside a cell irritates the skin and the eyes.
- {{ board.inside.case.lever_tool | capitalize }}.
- Tape that does not conduct, such as electrical tape, and a plastic bag that closes.
- A plastic tub or bucket with dry sand or cat litter in it. Plastic, not metal: a metal container can short a cell
  whose end touches it.
- Paper towels and isopropyl alcohol, if the cell has leaked.

Work outdoors or at an open window, on a surface that does not burn.

### Take it out

1. Switch the instrument off, take out the USB cable, take off every lead and open the back: steps 1 to 4 of
   {{ ref("opening/cell", "Take the cell out") }}.
2. Lift the cell out at its plus end, with the plastic tool only. It may sit tight. Push it toward the spring to free
   the button end, and lift a little at a time.
3. Do not squeeze it with pliers, do not bend it, and never pierce it or cut its sleeve. A lithium cell that is pierced
   or shorted can catch fire at once.
4. Put tape over both ends of the cell, put it into the bag by itself, and set the bag into the sand.
5. If the cell has leaked, wipe the holder, its two contacts and the board around it with a dry paper towel, and then
   with one moistened with isopropyl alcohol. The contacts must be bright metal again: a crust left on a contact makes
   a poor connection. Let everything dry. The towels and the gloves go into a second bag, to the same place as the cell.
6. Wash your hands.

### Get rid of it

- Take the cell to a household hazardous waste site, or to a collection point that says it accepts damaged lithium
  batteries. Ask before you go: some collection points take only undamaged batteries.
- It never goes into household waste or a recycling bin. There it gets crushed, and a crushed lithium cell starts fires.
- Until you take it away, keep it in the sand, in the plastic container, away from other batteries and from anything
  that burns. Outdoors under cover is a good place.
- Do not send it by post. The US EPA's sheet says that damaged lithium batteries may not be carried by aircraft, and
  that shipping them at all takes packaging made for it.

### Before the new cell goes in

Something damaged the cell: a charger that charges too high, a long time left empty, heat, a hard knock, or age.
The charger is the one you can check, but only in part. Before the new cell is charged in the instrument, its data sheet
has to give a charge voltage that suits the charger. The wiki lists two versions of the charger part, with different charge
voltages, and the marking on ours ends in B, like the version for the higher voltage, 4.35 V. We have not confirmed that it
is that part, and no reading of ours shows the other one ({{ ref("opening/cell-choice", "What our charger part is") }}). A
cell made for 4.20 V is charged outside the instrument, and so is any cell whose data sheet you cannot match to the
charger: {{ ref("opening/cell-choice", "Measure what your charger does") }} gives the three ways out. Stay with the
instrument during the first full charge, so that you notice at once if the cell gets hot. What the cell was charged to,
measured afterwards, is a later check and not the first one.
