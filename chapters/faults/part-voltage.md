{#! sources: board:inside (parts: the diode printed SS34, its place and its ends; measured.ss34_diode_test_leads, the two ends by their printed words, and the diode test, which is a reading with the cell out and not of this kind); opening/live (the method, the one place); opening/live-ground (where the black lead goes); dmm-functions/across (a voltage is taken across one part, between its two ends); faults/order (the good instrument is the second instrument); opening/live rule 1 (nothing in the jacks while the back is off); faults/meter, One function reads wrong (the DC volts row, the agreement a meter is checked by) !#}
{#! open: Nobody has made this reading on our board: the voltage across the SS34 diode with the cell in, by two readings to ground, as this section sets out. No figure is printed, and the circuit the diode sits in is not established, so the reading does not yet say which state the diode is in. !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

A voltage is a difference between two points, and the voltage across one part is the difference between its two ends. The part here
is the diode printed **SS34**, above and to the left of the part printed 4086B
({{ ref("mods/charger", "A charger that stops at 4.2 V") }}). It has a flat body with a stripe at one end: a group of lines printed across that end, as the picture in that section shows.

The method is in {{ ref("opening/live", "Measure on the open board while it runs") }}. Follow it; this section adds only what is particular to this part.

### Which end is which

Our diode test, made with the cell out, read {{ board.inside.measured.ss34_diode_test }}
with {{ board.inside.measured.ss34_diode_test_leads }}, and {{ board.inside.measured.ss34_diode_test_reversed }} with the leads the other way round.
So the diode conducts from the end nearer the oscilloscope sockets to the end with the printed lines: the first is its anode, the second its
cathode. That is a diode test, with the meter's own small current and the cell out. It is not the reading this section asks for, and it is
not a value to compare with it.

### Two readings to the same ground

Neither lead is clipped to the diode. The black lead stays where {{ ref("opening/live-ground", "Where the black lead goes") }} puts it, on the board's
ground. The voltage across the diode comes from two readings, each taken from the sleeved tip to that same ground: first on the end nearer
the oscilloscope sockets, then on the end with the printed lines across it. The voltage across the diode is the reading on the end nearer the
oscilloscope sockets less the reading on the end with the printed lines, whichever you take first.

Why it is done this way: on a breadboard both leads go on the part ({{ ref("dmm-functions/across", "The voltage across one part") }}); on a
crowded board, with one lead fixed and one hand free, two readings to the same ground give the same figure, as near as the meter's own load on the board allows.

1. Switch off, take out the USB cable, take off the test leads, the probes and the generator's leads, open the back as {{ ref("opening/back", "Open the back, and close it again") }} says, and take the cell out.
2. Clip the black lead on the ground point that {{ ref("opening/live-ground", "Where the black lead goes") }} gives, before the cell goes in,
   and leave it there. Its first choice, where its continuity check found it joined to the spring, is the generator's ground terminal, outside
   the case, away from the cell. Its second is the edge of
   the metal shield on the battery side, which lies by the cell holder: with the clip there, the caution below applies. Set the second
   instrument to DC volts with the red lead in the VΩHz jack, and check its three things, before the cell goes in.
3. If the clip is on the shield by the cell holder, read the caution below before the cell goes in. Put the cell in last, switch on, and check
   the three things once more, as the method says. With the sleeved red tip, touch the end
   nearer the oscilloscope sockets and read the voltage: that is the first reading. The other hand works the instrument's switch
   while the tip hand stays still.
4. Lift the tip, touch the end with the printed lines across it, and read again: that is the second reading. Keep the instrument in the same
   state for both readings: the same function and range, and the cell in throughout. The board must not change between them either: let
   each reading settle before you lift the tip. A reading that keeps moving means the board is changing, and the difference then means little.
5. Then lift the tip, switch off and take the cell out. Only then unclip the lead, as the method says.

:::: {.callout .safety}
A metal bridge across the two ends of the cell shorts it, and a lithium cell that is shorted can heat and catch fire. The black lead's
clip and any bare metal on it can make that bridge if they touch the cell, its holder or the spring. Route the lead so that they cannot.
That is why the cell goes in last.
:::

### What the reading shows

Nobody has yet made this reading on our board, with the cell in, so we print no figure for it.

A forward-conducting diode, with the end nearer the oscilloscope sockets at the higher voltage, gives a small positive difference. A negative
difference means the diode is reverse-biased in its circuit, or the difference was taken the other way round. A positive difference does not
by itself show conduction. We have not established the states this diode can be in.

### The checks {.checks}

- **The good instrument.** Read the same two ends, with the same two readings to ground, on the good instrument, set up the same way, one
  instrument after the other, with the first one's leads off and the cell out between. The good instrument is the meter that read the unit,
  and it cannot read its own open board, so another meter reads it: the unit's own, after the unit is closed again, because nothing goes in
  its jacks while its back is off ({{ ref("opening/live", "Measure on the open board while it runs") }}), or a third meter. Before you open
  the good instrument, check that this meter's DC volts agree with the good instrument's on a battery, as
  {{ ref("faults/meter", "One function reads wrong, and the rest are right") }} sets out. If you have no such meter, this check is not
  available; the other two are. If the good instrument's figure matches the unit's, with each board settled, the set-up agrees. A
  difference is a reason to read again, set up the same way, before the diode is suspected.
- **The order.** Read the two ends again, the end with the printed lines first this time, with the set-up unchanged, and take the same
  difference: the end nearer the oscilloscope sockets less the end with the printed lines. It should come out the same. If it does not, the board may have changed between the readings, so read
  again, and check that the clip is on the ground point and the tip is on the end you meant.
- **The supply.** If the figure is larger than the cell's own (read under {{ menu("Settings", "Display", "Status bar", "Battery") }}, set to volts), check the
  set-up first. We have not established what feeds this diode, so a large figure is not on its own a fault.
