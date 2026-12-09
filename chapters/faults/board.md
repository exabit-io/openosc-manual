{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
Every reading on this page is made with the back off, the cell out and the instrument switched off: nothing on the board is powered. A reading on the board while it runs is a different job, with its own rules, in {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable, one sleeved probe tip, and the cell in last.

**What you need.** A second meter, set to ohms, and the good instrument to compare with. Open the back as
{{ ref("opening/back", "Open the back, and close it again") }} says, and take the cell out as
{{ ref("opening/cell", "Take the cell out") }} says, before anything else. The cell comes out first because a metal
probe that slips on a board with its cell in short-circuits the cell, and a lithium cell that is shorted can catch fire.
With the cell out, nothing on the board is powered.

**Before each reading.** Keep the USB cable out, and nothing plugged into any jack or socket. The probe tips touch the
metal tabs of the jacks inside the case, and the clips and the pads on the board. They do not go into the jacks.

Set the meter to continuity, the beeper, as {{ ref("dmm-functions/continuity-diode", "Continuity") }} describes, for the beep rows. Set it to ohms, as {{ ref("dmm-functions/resistance", "Resistance") }} describes, for the row that gives a figure. In either, lift both leads, check the symbol and the unit on the screen before you touch the board, put the black tip on the first point and the red tip on the second, and lift both again when the reading is taken.

Before the first reading, touch the two tips together. On continuity the meter beeps; on ohms it shows the leads' own resistance, the floor that every
reading below must rise above. If it does not show a near-zero figure, the leads or the function are wrong, and no reading
after it is trustworthy yet. A capacitor on the board can keep a little charge for a while after the cell comes out, and that upsets an ohms
reading: if a figure drifts while the tips are still, wait a minute and read again.

### The current path

Each current jack has its own fuse. The 10 A jack's tab is soldered to the right-hand clip of the fuse that lies along
the bottom edge of the board, and the mA jack's tab is joined by a track to the lower clip of the fuse that stands at the
right edge. The fuse that lies along the bottom edge has a bare wire at its left-hand clip, and that wire's upper end
stands between the printed words COM and mAuA. The joints were first traced by eye on photographs of one board ({{ ref("inside/traced", "What can be followed on the photographs") }}). Then the 10 A jack's tab to its fuse clip, the mA jack's tab to its fuse clip and the bare wire's upper end to the COM jack's tab were read with a meter, and the table below gives the readings. The bare wire itself, from the lying fuse's left-hand clip to that upper end, was not read. The upper clip of the standing fuse was not followed past its pad on the photographs. {% if board.inside.measured.ma_fuse_to_com_ohms is not none %}By the meter it reaches the COM tab through {{ board.inside.measured.ma_fuse_to_com_ohms }}, which is more than the leads' own reading: the meter shows a path, not where it runs.{% else %}We have not read that clip to the COM tab with a meter yet.{% endif +%}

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
| The 10 A jack's tab to the right-hand clip of the fuse that lies along the bottom edge | Same beep or no beep | {{ ('beep; ' ~ board.inside.measured.a_tab_to_fuse_clip_ohms if board.inside.measured.a_tab_to_fuse_clip_ohms is defined and board.inside.measured.a_tab_to_fuse_clip_ohms else 'beep') if board.inside.measured.a_tab_to_fuse_clip is sameas true else ('no beep' if board.inside.measured.a_tab_to_fuse_clip is sameas false else 'not measured') }} |
| The bare wire's upper end, between COM and mA, to the COM jack's tab | Same beep or no beep | {{ ('beep; ' ~ board.inside.measured.wire_end_to_com_tab_ohms if board.inside.measured.wire_end_to_com_tab_ohms is defined and board.inside.measured.wire_end_to_com_tab_ohms else 'beep') if board.inside.measured.wire_end_to_com_tab is sameas true else ('no beep' if board.inside.measured.wire_end_to_com_tab is sameas false else 'not measured') }} |
| The mA jack's tab to the lower clip of the standing fuse | Same beep or no beep | {{ ('beep; ' ~ board.inside.measured.ma_tab_to_fuse_clip_ohms if board.inside.measured.ma_tab_to_fuse_clip_ohms is defined and board.inside.measured.ma_tab_to_fuse_clip_ohms else 'beep') if board.inside.measured.ma_tab_to_fuse_clip is sameas true else ('no beep' if board.inside.measured.ma_tab_to_fuse_clip is sameas false else 'not measured') }} |
| The standing fuse's upper clip to the COM jack's tab, in ohms | The same figure, or near it | {{ board.inside.measured.ma_fuse_to_com_ohms if board.inside.measured.ma_fuse_to_com_ohms is not none else 'not measured' }} |

{% if board.inside.measured.leads_shorted_ohms %}What the readings in ohms say is in {{ ref("faults/board-parts", "The fuses and a diode, on the open board") }}. {% endif %}Our continuity readings were taken with the cell out{% if board.inside.measured.continuity_how %}, {{ board.inside.measured.continuity_how }}{% endif %}; the ohms rows read once. A beep means that the resistance between the two tips is below the meter's threshold. It does not mean that the connection
is good, and no beep does not mean that it is broken ({{ ref("dmm-functions/continuity-diode", "Continuity") }}).

The fuses, and a diode with a reading of ours, are in {{ ref("faults/board-parts", "The fuses and a diode, on the open board") }}.

### What is not measured yet

A row that says "not measured" has no reading on our instrument yet. When a reading is in, it prints in place of those words.
