{#! sources: src:src/platform/power.cpp (the soft-off comment in powerOff); board:inside (seen, board.revision, case.clip_tool, case.screw_head, case.driver_case, case.driver_inside, case.back_screws, case.board_screws, case.terminal_screws); the owner's account of 2026-12-09, word for word, and its second section (the screw sizes); zoyi:battery and fuse replacement (ZT-706S manual, PDF p33-34, printed page 30); safety/battery (the box on a swollen, hot or leaking cell); photographs 4015, 4016, 4052 and 4214 (read by the project lead, not in this manual) !#}
This part shows how the case opens, and what is inside it. There are three reasons to open it: to replace the cell, to
replace a fuse, and to see the board. The manufacturer's manual gives the steps for replacing the battery and a fuse, and
it does not state the ratings of the fuses (page 30). Each job has its own section. This one says who should stop here,
what you need, and the rule that every procedure follows.

**Stop here** if you are not sure of the steps. If the cell is swollen, hot or leaking, do not open the case: follow the box
in {{ ref("safety/battery", "Battery and charging") }}, which says what to do with such a cell.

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
- Mark 9 is the {{ board.inside.case.terminal_screws }} terminal screws with their washers. By the owner's account they hold the meter's terminal leads to the board.
- Mark 10 is the flat slotted part. What it does is not yet known.
- Mark 11 is the {{ board.inside.case.back_screws }} back screws, {{ board.inside.case.driver_case }}: the longer screws below the washers.

**What you need.**

- Screwdrivers: a {{ board.inside.case.driver_case }} for the {{ board.inside.case.back_screws }} case screws, and a {{ board.inside.case.driver_inside }} for
  the screws inside the case. Check that the bit fits the screw head before you turn it, and stop if it slips.
- {{ board.inside.case.clip_tool | capitalize }}. The owner used a triangular one.
- A tray, a dish or a cloth for the screws, so that none is lost. The back has {{ board.inside.case.back_screws }} screws, the
  board has {{ board.inside.case.board_screws }} black screws, and the meter jacks have {{ board.inside.case.terminal_screws }}
  terminal screws. You need the last two only to take the board out.

{{ photo("inside-tools-and-halves", "The tools the owner used on one ZT-706S, board marked " ~ board.inside.board.revision ~ ": the plastic pick and two small screwdrivers, with the two halves of the case beside them.") }}

Mark 1 is the plastic pick, the one in the list above. Mark 2 is the two small screwdrivers. The owner used a {{ board.inside.case.driver_inside }} for the
screws inside and a {{ board.inside.case.driver_case }} for the case screws; which of the two screwdrivers in the picture is which is not recorded. All the screws are
{{ board.inside.case.screw_head }}, by the owner's word.

**The rule every procedure starts with.** Each procedure in this part begins the same way:

1. Switch the instrument off, as in {{ ref("tour/power", "Switching on and off") }}.
2. Take out the USB cable. With the cable connected, an instrument that you have switched off may still be running, with its
   screen dark.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back.
5. Take the cell out before anything else is touched.

The cell goes back in last, just before the back goes on. No step in this part powers an opened instrument, touches a pad
with a probe, or uses the instrument with a cover off.

**What the manual did.** Everything in this part was seen on {{ board.inside.seen }}. Its board is marked
{{ board.inside.board.revision }}. Your instrument may differ from this one, so check the screws and the clips against what
you find.
