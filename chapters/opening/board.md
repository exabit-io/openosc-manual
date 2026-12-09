{#! sources: board:inside; the owner's account of the take-apart (2026-12-09), both sections: the three pairs of black screws, the PH1 and PH2 screws, the washers of the terminal screws; photographs of one ZT-706S, both sets, read by the lead editor and editor-2, not in this manual; this manual: safety/battery !#}
This section is for the reader who needs the display side of the board. One ZT-706S, board marked {{ board.inside.board.revision }}, was taken apart for this manual to reach that side. Another board revision may be laid out differently. To replace the cell, see {{ ref("opening/cell", "Replace the cell") }}. To replace a fuse, see {{ ref("opening/fuse", "Replace a fuse") }}. The parts on the display side are described in {{ ref("inside/parts", "What is on the board") }}.

### Start every time

Do these steps first, in this order. No step after them powers the instrument, touches a pad with a probe, or uses the instrument with a cover off.

1. Switch the instrument off.
2. Take out the USB cable.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back, as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Take the cell out, as in {{ ref("opening/cell", "Replace the cell") }}. Do not touch anything else before the cell is out.

If the cell is swollen, hot or leaking, do not take it out yourself. The warnings in {{ ref("safety/battery", "Putting it away") }} and in {{ ref("opening/cell", "Replace the cell") }} say what to do instead.

### What you need

Have the tools listed in {{ ref("opening/before", "Before you open it") }} ready. {% set case = board.inside.case %}Use a {{ case.driver_inside }} screwdriver for the board screws and the terminal screws. The case screws are {{ case.driver_case }}.

### Take the board out

{% set places = case.board_screw_places %}
{% set rev = board.inside.board.revision %}
1. Undo the {{ case.board_screws }} black screws that hold the board to the front half of the case. They come in {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}.
2. Undo the {{ case.terminal_screws }} terminal screws. Each one goes through the tab of one meter jack, and each has a washer. Keep each washer with its screw.
3. Lift the board out of the front half. The display is on the other side of the board, in its frames, and it is joined to the board by a flat cable. The display can come out with the board. Do not pull on the flat cable, and do not bend it sharply.
4. Keep the loose parts together. These parts are loose once the board is out:

{% for part in case.loose_parts +%}
- {{ part }}
{% endfor %}

#### Where the black screws are

The middle pair sits {{ places.middle }}.

The bottom pair sits {{ places.bottom }}.

The top pair sits {{ places.top }}.{% if case.top_pair_hidden_straight_on %} The top pair cannot be seen straight on, so it has its own picture.{% endif +%}

{{ photo("inside-board-in-place", "One ZT-706S, board marked " ~ rev ~ ", with the board in place and no screw out yet. Numbers 1 to 8 are explained below the picture.") }}

In this picture, marks 1 and 2 are on the middle pair. Marks 3 and 4 are on the bottom pair: 3 beside the VΩHz jack, 4 between the mA and 10A jacks. Marks 5 to 8 are beside the screw in each jack's tab: 5 for the VΩHz jack, 6 for COM, 7 for mA and 8 for 10A.

{{ photo("inside-top-screw", "One ZT-706S, board marked " ~ rev ~ ", the top corner of the board, close up. Numbers 1 and 2 are explained below the picture.") }}

In this picture, mark 1 is the black screw at the corner of the metal shield, and mark 2 is the brass insert in the case beside it.

#### The terminal screws

The {{ case.terminal_screws }} terminal screws each have a flange under the head and a separate flat washer, so there are {{ case.terminal_washers }} washers in all.

{{ photo("inside-terminal-screws", "One ZT-706S, board marked " ~ rev ~ ", the four terminal screws and their washers, laid out on white paper. Numbers 1 and 2 are explained below the picture.") }}

In this picture, mark 1 is one of the terminal screws, with a flange under its head, and mark 2 is one of the four flat washers.

#### Where the loose parts sit

- **The rubber keypad** goes in the front half, below the window opening. Its key legends are on one face, and its domes are on the other. Put it back the same way round as it came out.
- **The clear window** is a separate clear piece. It sits in its own black frame, which has two lugs with holes on one of its long edges. The window is seated in the frame, and the frame sits in the top opening of the front half.
- **The two black frames**: one holds the clear window, the other holds the display (the owner's account says the screen mounts in both and one of them also holds the window). The photographs show which is which: the frame with two lugs holds the clear window, and the frame with a notch in its top edge holds the display. The photographs do not settle which frame is in front of the display, or whether the display goes in before or after the board.
- **The frame around the two oscilloscope sockets** sits at the top end of the case, around the two sockets. The photographs do not settle whether it goes on before or after the board.
- **The rubber cover** of the USB socket and the generator terminals. Put it back where it came from.

{{ photo("inside-small-case-parts", "One ZT-706S, board marked " ~ rev ~ ", three small case parts, laid out on white paper. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the rubber cover, lying on its side. Mark 2 is a flat black part with slots; its place in the instrument is not known. Mark 3 is the frame around the two oscilloscope sockets, with the holes marked CH1 and CH2.

On the instrument photographed for this manual, the clear window and its frame fell out of the case when the front half was turned over with the board out. Do not turn the front half over while the window and its frame are loose. The frame has orientation holes that point towards {{ case.window_frame_holes_toward }}. Once the frame has come out it can end up reversed, and some of the owner's photographs show it so: check the direction before you fit it.

### Put it back

The photographs show where each loose part sits, not the order in which they go back. The steps below put the keypad
and the window in first, because both sit in the front half itself; for the other parts, see above.

1. Put the rubber keypad in the front half, below the window opening, the same way round as it came out.
2. Put the clear window into its frame, and the frame into the top opening of the front half. The orientation holes point towards {{ case.window_frame_holes_toward }}. The frame lies flat.
3. Put the frame that holds the display, the frame around the two sockets and the rubber cover back where they came from. If the board will not sit flat in the next step, lift it out again and look at these parts before you go on.
4. Lay the board in place, with the display joined to it by its flat cable. Check that the flat cable is in its connector on the board.
5. Put back the {{ case.terminal_screws }} terminal screws, each with its washer, one through the tab of each meter jack. That is {{ case.terminal_washers }} washers in all.
6. Put back the {{ case.board_screws }} black screws, in their {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}. Do not force a screw.
7. Check before the back goes on:
   - every key moves;
   - the window and the display's frame lie flat;
   - the rubber cover of the USB socket and the generator terminals is in place;
   - no screw is left over. All {{ case.board_screws }} black screws and all {{ case.terminal_screws }} terminal screws are back in place, and no washer is left over.
8. Fit the cell last, just before the back goes on, as in {{ ref("opening/cell", "Replace the cell") }}.
9. Close the back, as in {{ ref("opening/back", "Open the back, and close it again") }}.

### Afterwards

The {{ case.terminal_screws }} terminal screws carry what the meter jacks measure, and the display and every key were
apart. With the back closed and the screws in, check the instrument before you rely on it:

1. With no cable connected, switch on ({{ ref("tour/power", "Switching on and off") }}). Look at the whole screen, and
   press every key once.
2. Measure a battery you know, as in {{ ref("dmm-first/battery", "Measure a battery") }}.
3. Touch the two test leads together on the continuity function, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}.
4. Check each current jack with the walk-through in {{ ref("dmm-functions/current", "Current") }}: a 9 V battery, a
   resistor and an LED.

If a reading is missing, or jumps when you move a lead in its jack, do not use the instrument. Open it again in the
order of this section and look at the {{ case.terminal_screws }} terminal screws and at the flat cable of the display.
