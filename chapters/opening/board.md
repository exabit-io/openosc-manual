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

Take a photograph of each layer before you lift it out. Ours do not settle the order of every loose part (see {{ ref("opening/board-back", "Put the board back") }}), and yours will.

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

When we turned the front half over with the board out, the clear window and its frame fell out of the case. Leave the front half face down on the cloth while the window and its frame are loose. The frame has orientation holes that point towards {{ case.window_frame_holes_toward }}. Once the frame has come out it can end up reversed, and some of our photographs show it so: check the direction before you fit it.

To put the board back, and for where each loose part sits, see {{ ref("opening/board-back", "Put the board back") }}.
