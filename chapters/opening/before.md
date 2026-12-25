{#! sources: src:src/platform/power.cpp (the soft-off comment in powerOff); board:inside (seen, board.revision, case.clip_tool, case.lever_tool, case.powered_while_open, case.screw_head, case.driver_case, case.driver_inside, case.back_screws, case.board_screws, case.terminal_screws); our notes of the take-apart, 2026-12-09 (the screws, their sizes, the tools); zoyi:battery and fuse replacement (ZT-706S manual, PDF p33-34, printed page 30); photographs 4015, 4016, 4052, 4127 and 4214 (ours; the manual prints cuts of them) !#}
{#! open: Mark 10, the flat slotted part, is the insert of the opening for the USB socket and the generator terminals (the owner's answer). No picture we took shows it seated in that opening; it is loose in every one. Whether it is held in place when the case is closed is not established. !#}
This part shows how the case opens, and what is inside it. There are three reasons to open it: to replace the cell, to
replace a fuse, and to see the board. The cell sits in a holder and the fuses sit in clips, so that they can be
changed, and the manufacturer's manual gives steps for both (page 30). It names no cell and gives no ratings for the
fuses. This part does: each job has its own section, with what the new part has to match and what to do with the old one.

{{ place("when") }}**When the board is worth opening.** Changing the cell or a fuse is work the manufacturer expects the owner to do, and its manual gives the steps (page 30). Working on the board is something else. It is for an instrument that does not work, when the seller, the warranty and anyone who knows these instruments have been tried, or you do not want them. It is also for a change you have decided to make, such as fitting the Wireless Module. It is not for an instrument that works. Taking readings inside a working meter out of curiosity can upset its calibration, and a slip can add a fault that was not there. The manufacturer's manual says not to use the instrument with a cover open (page 2): the sections that run the board open say how they keep that risk small, and why they break that advice.

It is written for the people who do this work: someone who owns the instrument, studies electronics, teaches it, or
looks after instruments for others. This section says what you need and the rule that every procedure follows.

**If the cell is damaged**, it has to come out, and that is a job for you as well. Swollen, leaking, rusty, or hot
without a reason: read {{ ref("opening/cell-damaged", "A damaged cell") }} before you open the case. It says what to
wait for and what to have ready.

{{ photo("inside-parts-laid-out", "Parts of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", laid out on white paper, without the front half and the keypad.") }}

The marks:

- Mark 1 is the circuit board, battery side, with the cell holder empty.
- Mark 2 is the back half of the case, inside up.
- Mark 3 is the black frame with two lugs on one long edge, the frame that holds the clear window.
- Mark 4 is the clear window.
- Mark 5 is the tilt stand, which comes off the back.
- Mark 6 is the rubber cover of the USB socket and the generator's terminals. Its printed symbols are upside down in the picture.
- Mark 7 is the {{ board.inside.case.board_screws }} black board screws, {{ board.inside.case.driver_inside }}, in {{ board.inside.case.board_screw_pairs | length }} pairs.
- Mark 8 is the frame around the two oscilloscope sockets.
- Mark 9 is the {{ board.inside.case.terminal_screws }} terminal screws with their washers. They hold the metal tabs of the meter jacks to the board.
- Mark 10 is the flat slotted part, the insert of the opening for the USB socket and the generator terminals. In every photograph we took of the opened case it lies loose, out of its opening, so it can fall out when the case comes apart: set it aside with the other loose parts.
- Mark 11 is the {{ board.inside.case.back_screws }} back screws, {{ board.inside.case.driver_case }}: the longer screws below the washers.

**What you need.**

- Screwdrivers: a {{ board.inside.case.driver_case }} for the {{ board.inside.case.back_screws }} case screws, and a {{ board.inside.case.driver_inside }} for
  the screws inside the case. All the screws are {{ board.inside.case.screw_head }}. Check that the bit fits the screw
  head before you turn it: a bit that slips rounds the head off.
- {{ board.inside.case.clip_tool | capitalize }}, for the two clips of the case. We used a triangular one.
- {{ board.inside.case.lever_tool | capitalize }}, a flat lever of plastic, for lifting the cell and a fuse out. Plastic,
  because a metal tip that slips at the plus end of a lithium cell can short it:
  {{ ref("opening/cell", "Take the cell out") }} says why.
- A tray, a dish or a cloth for the screws, so that none is lost. The back has {{ board.inside.case.back_screws }} screws, the
  board has {{ board.inside.case.board_screws }} black screws, and the meter jacks have {{ board.inside.case.terminal_screws }}
  terminal screws. You need the last two only to take the board out.

{{ photo("inside-tools-and-halves", "The tools we used on one ZT-706S, board marked " ~ board.inside.board.revision ~ ": the plastic pick and two small screwdrivers, with the two halves of the case beside them.") }}

Mark 1 is the plastic pick, the one in the list above. Mark 2 is the two small screwdrivers: a {{ board.inside.case.driver_inside }} for the
screws inside and a {{ board.inside.case.driver_case }} for the case screws. We did not note which of the two in the picture is which.

**The rule every procedure starts with.** Each procedure in this part begins the same way:

1. Switch the instrument off, as in {{ ref("tour/power", "Switching on and off") }}.
2. Take out the USB cable. With the cable connected, an instrument that you have switched off may still be running, with its
   screen dark.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back.
5. Take the cell out before you change any part.

The cell goes back in last, just before the back goes on. The reason is the cell: with it out, nothing inside the case can short it.
With it in, a metal tool that touches two points at once can short a lithium cell, and the tool, the board and the cell
heat up.

Nothing is connected to the meter jacks or the oscilloscope sockets while a cover is off. The case is what keeps your
fingers away from whatever a jack is connected to.

The jobs in this part are done with the power off, with one exception. Taking a reading on a board that is running is a
different job with rules of its own: {{ ref("opening/live", "Measure on the open board while it runs") }}.

**What this part rests on.** Everything in this part comes from {{ board.inside.seen }}. We photographed it as we
went; its board is marked {{ board.inside.board.revision }}.{% if not board.inside.case.powered_while_open %} It stayed switched off the whole time it was open.{% endif %} Your
instrument may differ from ours, so check the screws and the clips against what you find.
