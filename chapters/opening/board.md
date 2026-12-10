{#! sources: board:inside; our notes of the take-apart (2026-12-09), both sections: the three pairs of black screws, the PH1 and PH2 screws, the washers of the terminal screws; photographs of one ZT-706S, both sets, read by the lead editor and editor-2, not in this manual; this manual: safety/battery !#}
This section is for the reader who needs the display side of the board. We took one ZT-706S, board marked {{ board.inside.board.revision }}, apart to reach that side. Another board revision may be laid out differently. To replace the cell, see {{ ref("opening/cell", "Replace the cell") }}. To replace a fuse, see {{ ref("opening/fuse", "Replace a fuse") }}. The parts on the display side are described in {{ ref("inside/parts", "What is on the board") }}.

### Start every time

Do these steps first, in this order. Nothing in this section needs the instrument switched on, and nothing is connected to it while it is open.

1. Switch the instrument off.
2. Take out the USB cable.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back, as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Take the cell out, as in {{ ref("opening/cell", "Replace the cell") }}, before you touch anything else: a screwdriver that slips on a board with its cell in shorts a lithium cell.

A cell that is swollen, leaking or rusty, or that has got hot, comes out too. {{ ref("opening/cell-damaged", "A damaged cell") }} says how to take it out and how to get rid of it.

### What you need

Have the tools listed in {{ ref("opening/before", "Before you open it") }} ready. {% set case = board.inside.case %}Use a {{ case.driver_inside }} screwdriver for the board screws and the terminal screws. The case screws are {{ case.driver_case }}.

### Take the board out

Take a photograph of each layer before you lift it out. Ours do not settle the order of every loose part (see below), and yours will.

{% set places = case.board_screw_places %}
{% set rev = board.inside.board.revision %}
1. Undo the {{ case.board_screws }} black screws that hold the board to the front half of the case. They come in {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}.
2. Undo the {{ case.terminal_screws }} terminal screws. Each one goes through the tab of one meter jack, and each has a washer. Keep each washer with its screw.

   If a screw will not turn, press the {{ case.driver_inside }} screwdriver firmly into its head and turn with steady pressure. A screwdriver of the wrong size, or one that is not pressed in, slips and rounds out the cross in the head.
3. Lift the board out of the front half. The display is on the other side of the board, in its frames, and it is joined to the board by a flat cable. This manual does not unplug the flat cable: every step is done with the display still joined to the board, so the display comes out with the board. The cable's end goes into a cream connector on the board, under a dark bar along the connector's top; we saw no solder or glue there.{% if not board.inside.display_cable.released %} We pushed and pulled at the connector and nothing moved, and we did not force it.{% endif %}{% if board.inside.display_cable.how_held is none %} How the cable is held there, we do not know.{% endif %} Hold the board by its edges and keep the display with it: a flat cable that is pulled, or folded sharply, can tear or come out of its connector. If the board does not lift freely, a screw is still in: count the screws in the tray, {{ case.board_screws }} black and {{ case.terminal_screws }} terminal screws.
4. Keep the loose parts together. These parts are loose once the board is out:

{% for part in case.loose_parts +%}
- {{ part }}
{% endfor %}

{{ photo("part-display-cable", "The display side of one ZT-706S, board marked " ~ rev ~ ": the display's flat cable in its cream connector on the board, under a dark bar along the connector's top. We did not take the cable out of it.") }}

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
- **The two black frames**: one holds the clear window, the other holds the display. Our notes of the take-apart say that the screen mounts in both and that one of them also holds the window. Our photographs show which is which: the frame with two lugs holds the clear window, and the frame with a notch in its top edge holds the display. They do not settle which frame is in front of the display, or whether the display goes in before or after the board: your own photographs from the take-apart do.
- **The frame around the two oscilloscope sockets** sits at the top end of the case, around the two sockets. Our photographs do not settle whether it goes on before or after the board.
- **The rubber cover** of the USB socket and the generator terminals. Put it back where it came from.

{{ photo("inside-small-case-parts", "One ZT-706S, board marked " ~ rev ~ ", three small case parts, laid out on white paper. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the rubber cover, lying on its side. Mark 2 is a flat black part with slots; its place in the instrument is not known. Mark 3 is the frame around the two oscilloscope sockets, with the holes marked CH1 and CH2.

When we turned the front half over with the board out, the clear window and its frame fell out of the case. Leave the front half face down on the cloth while the window and its frame are loose. The frame has orientation holes that point towards {{ case.window_frame_holes_toward }}. Once the frame has come out it can end up reversed, and some of our photographs show it so: check the direction before you fit it.

### Put it back

Our photographs show where each loose part sits, not the order in which they go back. The steps below put the keypad
and the window in first, because both sit in the front half itself; for the other parts, see above.

1. Put the rubber keypad in the front half, below the window opening, the same way round as it came out.
2. Put the clear window into its frame, and the frame into the top opening of the front half. The orientation holes point towards {{ case.window_frame_holes_toward }}. The frame lies flat.
3. Put the frame that holds the display, the frame around the two sockets and the rubber cover back where they came from. If the board will not sit flat in the next step, lift it out again and look at these parts before you go on.
4. Lay the front half on the bench, face up. Lower the board into it with both hands, keeping the flat cable clear of the edge of the front half. Then look at the cable, without holding it, and check that it lies without a sharp fold and that nothing pulls on it.
5. Put back the {{ case.terminal_screws }} terminal screws, each with its washer, one through the tab of each meter jack. That is {{ case.terminal_washers }} washers in all.
6. Put back the {{ case.board_screws }} black screws, in their {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}. Start each one by turning it backwards until you feel it drop into its thread, then tighten it until it is snug. If a screw does not turn easily, take it out and start it again, straight: a screw forced in at an angle cuts a new thread and no longer holds.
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

If a reading is missing, or jumps when you move a lead in its jack, its readings cannot be relied on until that is put
right. Open it again in the order of this section and look at the {{ case.terminal_screws }} terminal screws, each tight
on its jack's tab with its washer. If part of the screen is missing or a key does not answer, open it again and look at
the display's flat cable for a sharp fold or a pull, and at the keypad, which sits the same way round as it came out.
