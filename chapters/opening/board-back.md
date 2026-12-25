{#! sources: board:inside; our notes of the take-apart (2026-12-09), both sections: the three pairs of black screws, the PH1 and PH2 screws, the washers of the terminal screws; photographs of one ZT-706S, both sets, read by the lead editor and editor-2, not in this manual; this manual: safety/battery !#}
This section follows {{ ref("opening/board", "Take the board out") }}: the cell is out, the board is out of the front half, and the
display is still joined to the board by its flat cable. It says where each loose part sits, how the board goes back, and
what to check afterwards.

{% set case = board.inside.case %}{% set rev = board.inside.board.revision %}
### Where the loose parts sit

- **The rubber keypad** goes in the front half, below the window opening. Its key legends are on one face, and its domes are on the other. Put it back the same way round as it came out.
- **The clear window** is a separate clear piece. It sits in its own black frame, which has two lugs with holes on one of its long edges. The window is seated in the frame, and the frame sits in the top opening of the front half.
- **The two black frames**: one holds the clear window, the other holds the display. Our notes of the take-apart say that the screen mounts in both and that one of them also holds the window. Our photographs show which is which: the frame with two lugs holds the clear window, and the frame with a notch in its top edge holds the display. They do not settle which frame is in front of the display, or whether the display goes in before or after the board: your own photographs from the take-apart do.
- **The frame around the two oscilloscope sockets** sits at the top end of the case, around the two sockets. Our photographs do not settle whether it goes on before or after the board.
- **The rubber cover** of the USB socket and the generator terminals. Put it back where it came from.

{{ photo("inside-small-case-parts", "One ZT-706S, board marked " ~ rev ~ ", three small case parts, laid out on white paper. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the rubber cover, lying on its side. Mark 2 is the flat part with slots: {{ board.inside.case.slotted_part }}. No picture we took shows it seated there. Mark 3 is the frame around the two oscilloscope sockets, with the holes marked CH1 and CH2.

### Put it back

Our photographs show where each loose part sits, except the slotted insert of the opening for the USB socket and the
generator terminals, which no picture of ours shows seated. They do not show the order in which the parts go back. The steps below put the keypad
and the window in first, because both sit in the front half itself; for the other parts, see the list above.

1. Put the rubber keypad in the front half, below the window opening, the same way round as it came out.
2. Put the clear window into its frame, and the frame into the top opening of the front half. The orientation holes point towards {{ case.window_frame_holes_toward }}. The frame lies flat.
3. Put the frame that holds the display, the frame around the two sockets, the slotted insert and the rubber cover back where they came from. If the board will not sit flat in the next step, lift it out again and look at these parts before you go on.
4. Leave the front half as it lies, with its face down on the cloth and its open side towards you. Lower the board into it with both hands, keeping the flat cable clear of the edge of the front half. Then look at the cable, without holding it, and check that it lies without a sharp fold and that nothing pulls on it.
5. Put back the {{ case.terminal_screws }} terminal screws, each with its washer, one through the tab of each meter jack. That is {{ case.terminal_washers }} washers in all.
6. Put back the {{ case.board_screws }} black screws, in their {{ case.board_screw_pairs | length }} pairs: {{ case.board_screw_pairs | join(", ") }}. Start each one by turning it backwards until you feel it drop into its thread, then tighten it until it is snug. If a screw does not turn easily, take it out and start it again, straight: a screw forced in at an angle cuts a new thread and no longer holds.
7. Check before the back goes on:
   - every key moves;
   - the window and the display's frame lie flat;
   - the slotted insert and the rubber cover of the USB socket and the generator terminals are in place;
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
4. Check each current jack with the walk-through in {{ ref("dmm-functions/current", "Current") }}: a 9 V battery or six
   AA or AAA cells in series, a resistor and an LED.

If a reading is missing, or jumps when you move a lead in its jack, its readings cannot be relied on until that is put
right. Open it again in the order of {{ ref("opening/board", "Take the board out") }} and look at the {{ case.terminal_screws }} terminal screws, each tight
on its jack's tab with its washer. If part of the screen is missing or a key does not answer, open it again and look at
the display's flat cable for a sharp fold or a pull, and at the keypad, which sits the same way round as it came out.
