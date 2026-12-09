{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
Every reading on this page is made with the back off, the cell out and the instrument switched off: nothing on the board is powered. A reading on the board while it runs is a different job, with its own rules, in {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable, one sleeved probe tip, and the cell in last.

**What you need.** A second meter, set to ohms, and the good instrument to compare with. Open the back as
{{ ref("opening/back", "Open the back, and close it again") }} says, and take the cell out as
{{ ref("opening/cell", "Take the cell out") }} says, before anything else. The cell comes out first because a metal
probe that slips on a board with its cell in short-circuits the cell, and a lithium cell that is shorted can catch fire.
With the cell out, nothing on the board is powered.

**Before each reading.** Keep the USB cable out, and nothing plugged into any jack or socket. The probe tips touch the
metal tabs of the jacks inside the case, and the clips and the pads on the board. They do not go into the jacks.

Set the meter as {{ ref("dmm-functions/resistance", "Resistance") }} describes. Lift both leads, select ohms, and check
the symbol and the unit on the screen before you touch the board. Then put the black tip on the first point and the red
tip on the second. Lift both again when the reading is taken.

Before the first reading, touch the two tips together. The meter then shows the leads' own resistance, the floor that every
reading below must rise above. If it does not show a near-zero figure, the leads or the function are wrong, and no reading
after it is trustworthy yet. A capacitor on the board can keep a little charge for a while after the cell comes out, and that upsets an ohms
reading: if a figure drifts while the tips are still, wait a minute and read again.

### The current path

Each current jack has its own fuse. The 10 A jack's tab is soldered to the right-hand clip of the fuse that lies along
the bottom edge of the board, and the mA jack's tab is joined by a track to the lower clip of the fuse that stands at the
right edge. The fuse that lies along the bottom edge has a bare wire at its left-hand clip, and that wire's upper end
stands between the printed words COM and mAuA. The joints were traced by eye on photographs of one board, and nothing in
them was measured
({{ ref("inside/traced", "What can be followed on the photographs") }}). The upper clip of the standing fuse is not
followed past its pad, so the ohms reading across it shows what the path is and nothing about where it goes.

{{ photo("board-points", "The jack end of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", seen from the back with the cell out. Numbers 1 to 8 are explained below the picture.") }}

Mark 1 is beside the cell holder's coil spring, the cell's minus end. Marks 2, 3 and 4 are beside the tabs of the
COM, mAuA and 10A jacks. Mark 5 is beside the right-hand clip of the fuse that lies along the bottom edge. Mark 6 is
beside the upper end of the bare wire, just below the end of the cell holder. Marks 7 and 8 are beside the lower and
the upper clip of the fuse that stands at the right edge.

To check each point, read the same two points on the good instrument. A point that reads the same on both is not the
fault. A point that reads differently is the one to follow.

| Points to read | Good instrument | Our instrument |
| --- | --- | --- |
| The cell holder's spring (the cell's minus) to the metal shell of the USB socket | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_usb_shell is true else ('no beep' if board.inside.measured.spring_to_usb_shell is false else 'not measured') }} |
| The spring to the soldered metal shield on the battery side | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_shield is true else ('no beep' if board.inside.measured.spring_to_shield is false else 'not measured') }} |
| The spring to the COM jack's own tab | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_com_tab is true else ('no beep' if board.inside.measured.spring_to_com_tab is false else 'not measured') }} |
| The spring to the oscilloscope sockets' ground (our note: "ground on BNC probes") | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_scope_ground is sameas true else ('no beep' if board.inside.measured.spring_to_scope_ground is sameas false else 'not measured') }} |
| The spring to the generator's ground terminal, on the outside of the case | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_generator_ground is sameas true else ('no beep' if board.inside.measured.spring_to_generator_ground is sameas false else 'not measured') }} |
| The USB socket's metal shell to the generator's ground terminal | Same beep or no beep | {{ 'beep' if board.inside.measured.usb_shell_to_generator_ground is sameas true else ('no beep' if board.inside.measured.usb_shell_to_generator_ground is sameas false else 'not measured') }} |
| The spring to each meter jack's tab, all four | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_jack_tabs is sameas true else ('no beep' if board.inside.measured.spring_to_jack_tabs is sameas false else 'not measured') }} |
| The spring to the bare wire's upper end, between COM and mA | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_wire_end is sameas true else ('no beep' if board.inside.measured.spring_to_wire_end is sameas false else 'not measured') }} |
| The spring to each clip of both fuses, all four | Same beep or no beep | {{ 'beep' if board.inside.measured.spring_to_fuse_clips is sameas true else ('no beep' if board.inside.measured.spring_to_fuse_clips is sameas false else 'not measured') }} |
| The USB socket's metal shell to the soldered metal shield | Same beep or no beep | {{ 'beep' if board.inside.measured.usb_shell_to_shield is sameas true else ('no beep' if board.inside.measured.usb_shell_to_shield is sameas false else 'not measured') }} |
| The USB socket's metal shell to the oscilloscope sockets' ground | Same beep or no beep | {{ 'beep' if board.inside.measured.usb_shell_to_scope_ground is sameas true else ('no beep' if board.inside.measured.usb_shell_to_scope_ground is sameas false else 'not measured') }} |
| The 10 A jack's tab to the right-hand clip of the fuse that lies along the bottom edge | Same beep or no beep | {{ 'beep' if board.inside.measured.a_tab_to_fuse_clip is true else ('no beep' if board.inside.measured.a_tab_to_fuse_clip is false else 'not measured') }} |
| The bare wire's upper end, between COM and mA, to the COM jack's tab | Same beep or no beep | {{ 'beep' if board.inside.measured.wire_end_to_com_tab is true else ('no beep' if board.inside.measured.wire_end_to_com_tab is false else 'not measured') }} |
| The mA jack's tab to the lower clip of the standing fuse | Same beep or no beep | {{ 'beep' if board.inside.measured.ma_tab_to_fuse_clip is true else ('no beep' if board.inside.measured.ma_tab_to_fuse_clip is false else 'not measured') }} |
| The standing fuse's upper clip to the COM jack's tab, in ohms | The same figure, or near it | {{ board.inside.measured.ma_fuse_to_com_ohms if board.inside.measured.ma_fuse_to_com_ohms is not none else 'not measured' }} |

Our continuity readings were taken with the cell out{% if board.inside.measured.continuity_how %}, {{ board.inside.measured.continuity_how }}{% endif %}; the ohms rows read once. A beep means that the resistance between the two tips is below the meter's threshold. It does not mean that the connection
is good, and no beep does not mean that it is broken ({{ ref("dmm-functions/continuity-diode", "Continuity") }}).

### The fuses

The two fuses are in clips on the battery side, beside the meter jacks. The fuse that lies along the bottom edge is
below the mA jack, and it is marked {{ board.inside.fuses.a_jack.marking }}. The fuse that stands along the right edge,
above the 10 A jack, is marked {{ board.inside.fuses.ma_jack.marking }}. Both have white ceramic bodies and the UL
recognized-component mark.

What matters on ohms is whether a fuse reads a small figure or no reading at all. A small figure says that the fuse
carries current. No reading, with the meter showing that it has no value, says that the fuse is open. Ours were read
once each with a second meter, and we did not note what that meter's own leads read when they touched each other. So
our two figures tell you little on their own: on the 10 A fuse {{ board.inside.fuses.a_jack.resistance_seen }}, and on
the 600 mA fuse {{ board.inside.fuses.ma_jack.resistance_seen }}. Read your own two fuses against the good instrument's,
and say which reading you made. Before you read the joints, read across each fuse's own two clips. An intact fuse reads a
small figure there, so that reading shows whether the meter and the method work on this board.

If your fuse reads open and the good instrument's reads a small figure, the fuse is the likely fault. Before you fit a
new one, look for what blew it. A new fuse that blows again at once shows a fault that is still there.
{{ ref("opening/fuse", "Replace a fuse") }} says how to replace a fuse, with the cell out, and
{{ ref("opening/fuse-choice", "Choose a fuse") }} says what the new one has to match.

{% set m = board.inside.measured %}
{% if m.ss34_diode_test is defined and m.ss34_diode_test is not none %}
### A diode on the board

The meter's diode test ({{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}) sends a small
current through a part and shows the voltage across it. A diode lets that current through one way only. On ours, the
part printed SS34, above and to the left of the part printed 4086B (pictured in
{{ ref("mods/charger", "A charger that stops at 4.2 V") }}), read {{ m.ss34_diode_test }} with
{{ m.ss34_diode_test_leads }}, and {{ m.ss34_diode_test_reversed }} with the leads the other way round. That is the
known-good value for that part, read once, in the board, with the cell out. A diode that reads near zero both ways
is shorted, and one that gives no reading either way is open. Other parts on the board are joined to it, so a reading
a little different from ours is not, on its own, a fault: compare with the good instrument's same part.

{% endif %}
### What is not measured yet

A row that says "not measured" has no reading on our instrument yet. When a reading is in, it prints in place of those words.
