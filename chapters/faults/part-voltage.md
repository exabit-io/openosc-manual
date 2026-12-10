{#! sources: board:inside (parts: the diode printed SS34, its place and its ends; measured.ss34_diode_test, which is a diode test with the cell out and not a reading of this kind); opening/live (the method, the one place); dmm-functions/across (a voltage is taken across one part, between its two ends) !#}
{#! open: The voltage across the SS34 diode with the cell in: not measured on our instrument, so no figure is printed. The circuit the diode sits in is not established, so the reading does not yet say which state it is in. !#}
A voltage is a difference between two points, so the leads go on the two ends of one part, and the reading is the voltage that
part takes for itself while the circuit runs ({{ ref("dmm-functions/across", "The voltage across one part") }}). Here the part
is the diode printed **SS34**, above and to the left of the charger part printed 4086B
({{ ref("mods/charger", "A charger that stops at 4.2 V") }}). It has a flat body with a stripe at one end.

The method is in {{ ref("opening/live", "Measure on the open board while it runs") }}. Follow it; this section adds only what is particular to this part.

### Which end is which

The end with the printed lines across it is the stripe end. Our diode test, made with the cell out, read {{ board.inside.measured.ss34_diode_test }}
with {{ board.inside.measured.ss34_diode_test_leads }}, and {{ board.inside.measured.ss34_diode_test_reversed }} with the leads the other way round.
That is a diode test, with the meter's own small current and the cell out. It is not the reading this section asks for, and it is
not a value to compare with it.

### Set-up for this reading

The black lead is the exception here. {{ ref("opening/live-ground", "Where the black lead goes") }} puts the black lead on the board's
ground and keeps it there. This reading is across one part, so the black lead goes on the part's end instead. That is in order: the board
runs only on its cell, with the USB cable out and nothing in its jacks ({{ ref("opening/live", "Measure on the open board while it runs") }},
rules 1 and 2), so the meter reads the difference between its two leads wherever its common sits.

:::: {.callout .safety}
A metal bridge across the two ends of the cell shorts it, and a lithium cell that is shorted can heat and catch fire. The black lead's
clip and any bare metal on it can make that bridge if they touch the cell, its holder or the spring. Route the lead so that they cannot.
That is why the cell goes in last.
:::

The particular steps, in order. The rest of the sequence, with the back open, is in {{ ref("opening/live", "Measure on the open board while it runs") }}.

1. Clip the black lead on the end with the printed lines across it, the stripe end, with a crocodile clip, before the cell goes in.
2. Route the black lead as the caution above says, and leave it there.
3. With the cell in, touch the red lead, as the sleeved tip, to the other end of the diode, the one without the printed lines, and
   read the voltage. The other hand works the instrument's switch while the tip hand stays still.
4. Then take the cell out, lift the tip and unclip the lead, as the method says.

### What the reading shows

A forward-conducting diode reads a small positive figure. In our diode test the red lead was on the end nearer the oscilloscope
sockets, and the reading was positive. A negative figure means the diode is reverse-biased in its circuit, or the leads are the other
way round. A positive figure alone does not show conduction. We have not established the states this diode can be in, and we have not
measured this voltage with the cell in, so we print no figure for it.

### The checks

- **The good instrument.** Read the same two ends on the good instrument, set up the same way, one instrument after the other, with the
  first one's leads off and the cell out between. Two readings that match mean the set-up agrees. A difference is a reason to read again,
  set up the same way, before the diode is suspected.
- **The meter.** Swap the clip and the tip (cell out first, as the method says) and read again. The figure should change sign and keep
  about the same size. If the size changes, first check that both leads are on the diode's two ends, then that the cell went back in as before.
- **The supply.** If the figure is larger than the cell's own (read under {{ menu("Display", "Battery") }}, set to volts), check the
  set-up first. We have not established what feeds this diode, so a large figure is not on its own a fault.
