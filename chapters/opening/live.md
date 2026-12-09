{#! sources: board:inside (measured, traced, cell); board:observed.probe_reference; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:include/openosc/power/battery.hpp; zoyi:Safety Instructions (both manuals, "front or rear cover open") !#}
{#! open: A figure of the battery side of the board with the four places named under "Where the black lead goes" marked (the spring, the USB socket's metal shell, the metal shield, the COM jack's tab): to ask the project lead for (R27). !#}
This is the one way we take a reading on the open board while the instrument runs on its cell. Every section that measures there sends you here. It has four rules, each with its reason and the way to keep it: nothing in the jacks or the sockets, no USB cable, one sleeved tip, and the cell in last. Then it says where the black lead goes and how to write a reading down.

**Why the rules exist.** With the back off the board is bare. A lithium cell feeds it, and parts stand a few millimetres apart. A slip of a metal tip across two of them is a short circuit across the cell: a joint of almost no resistance, through which the cell gives all the current it can and whatever carries it heats. We have not measured the voltages the board makes inside, so we do not assume that any point is at the cell's voltage or below it: a part of the board may make a higher one. The manufacturer's safety instructions say not to use the instrument with the front or rear cover open. Finding a fault on a board means breaking that advice, and the rules are how we keep the risk small.

**1. Nothing in the jacks or the sockets.** Take the test leads out of the meter jacks, the probes out of the two oscilloscope sockets and the leads off the generator terminals before you open the back, and leave them out until the back is on. The two current jacks lead to their fuses, and every jack and socket to circuits behind it, so a source connected to one would bring its voltage onto a board whose parts you are touching. The second instrument's leads touch the board's own points and nothing else.

**2. No USB cable.** With the cable in, the instrument is fed from the USB socket as well and charges the cell. Every reading of a supply would then be a reading of another state, taken with a lithium cell charging on an open board.

**3. One sleeved tip.** Cover all of the tip that you will touch to the board with heat-shrink tube, sleeving or tape, except about 2 mm. A long bare tip lies across two pads at once; a short one reaches one. The other lead goes on a clip (a probe's ground clip, or a lead with a crocodile clip), clipped on before the cell goes in and left where it is. So only one tip moves, in one hand, and the other hand rests on the table. On an oscilloscope probe use the tip, not the hook, because the hook can close on two parts at once.

**4. The cell in last.** The order is always the same: switch off; take the cell out ({{ ref("opening/cell", "Replace the cell") }}); do everything that needs a hand on the board, which is clipping on and checking the clip; put the cell in; switch on; measure with the one tip; switch off; take the cell out; only then unclip. Whatever is done while the cell is out cannot short it. A slip while the instrument runs can.

### Where the black lead goes

Every reading of a voltage is a difference between two points. One is the point that all the others are measured from, the ground. The black lead of the second instrument, or its probe's ground clip, goes to that point and stays. With the cell in its holder, neither end of the cell can be reached on our board, so the point is another piece of metal that is joined to the cell's minus end, the spring.

{{ photo("inside-cell-holder-empty", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", with the board out of the case: the cell holder with the cell out. Numbers 1 to 3 are explained below the picture.") }}

In this picture, mark 1 is the coil spring, where the minus end of the cell lies. Mark 2 is the round metal contact at the other end, where the plus end lies. Mark 3 is the flat metal strip along the floor of the holder.
{% set m = board.inside.measured %}
{% if m.spring_to_usb_shell is none and m.spring_to_shield is none and m.spring_to_com_tab is none %}

We have not established which metal that is. On our board nobody has yet measured whether the spring is joined to the USB socket's metal shell, to the metal shield or to the COM jack's tab. Candidates, then, and the way to find out on your own unit.
{% else %}

On our board the spring and the USB socket's metal shell: {{ "not measured" if m.spring_to_usb_shell is none else ("joined" if m.spring_to_usb_shell is sameas true else ("not joined" if m.spring_to_usb_shell is sameas false else ("read " ~ m.spring_to_usb_shell ~ " Ω"))) }}. The spring and the metal shield: {{ "not measured" if m.spring_to_shield is none else ("joined" if m.spring_to_shield is sameas true else ("not joined" if m.spring_to_shield is sameas false else ("read " ~ m.spring_to_shield ~ " Ω"))) }}. The spring and the COM jack's tab: {{ "not measured" if m.spring_to_com_tab is none else ("joined" if m.spring_to_com_tab is sameas true else ("not joined" if m.spring_to_com_tab is sameas false else ("read " ~ m.spring_to_com_tab ~ " Ω"))) }}. {% if m.spring_to_scope_ground is not none %} The spring and the ground of the oscilloscope sockets: {{ "joined" if m.spring_to_scope_ground is sameas true else "not joined" }}.{% endif %}{% if m.spring_to_jack_tabs is not none %} The spring and the tabs of the four meter jacks: {{ "joined" if m.spring_to_jack_tabs is sameas true else "not joined, any of them" }}.{% endif %} Read once, with a second meter on continuity, with the cell out; "not joined" means no beep, which says the resistance was above that meter's threshold, not that the two are isolated.
{% endif %}

To find it on your own unit, with the back off and the cell out, put the second instrument on its continuity range ({{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}). Put one lead on the spring and the other on each of the three metals in turn. A joined pair reads next to nothing. Clip on a metal that is joined to the spring and has room for a clip.{% if m.spring_to_shield is sameas true %} On ours that is the edge of the soldered metal shield{% if m.spring_to_scope_ground is sameas true %}, or the ground of an oscilloscope socket{% endif %}: both beeped to the spring.{% endif %}{% if m.spring_to_usb_shell is sameas false %} The metal shell of the USB socket did not beep to the spring on ours, so it is not the place for the clip there, whatever it is joined to.{% endif +%}

### Say what the instrument was doing

What the instrument is doing changes what the board carries. The firmware switches the meter chip's supply on for the multimeter screen and off for the oscilloscope screen ({{ ref("inside/blocks", "How the parts work together") }}), so write every reading down with the screen that was up: off, multimeter, oscilloscope, or generator output on. Wait until the screen has settled after each change.

Every reading is then checked as {{ ref("opening/live-check", "Check that a reading is right") }} says.
