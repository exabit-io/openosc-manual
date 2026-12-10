{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

These readings are made as {{ ref("faults/board", "On the open board") }} says: the back off, the cell out, the instrument switched off, and the second meter checked first by touching its two leads together.

{% set m = board.inside.measured %}
{% if m.leads_shorted_ohms is defined and m.leads_shorted_ohms %}
### What the current path read

On ours, the readings along the current path were taken with {{ m.current_paths_how }}. The meter's own leads read {{ m.leads_shorted_ohms }} touched together. All three joints read a fraction of an ohm, so they are joined. The 10 A joint read {{ m.a_tab_to_fuse_clip_ohms }}, close to the leads' own reading. The mA joint read {{ m.ma_tab_to_fuse_clip_ohms }}, and the bare wire's end read {{ m.wire_end_to_com_tab_ohms }}: more than the leads' own reading. We do not know how much of that is the tips' contact and how much is the path. {% if m.ma_fuse_to_com_ohms %}The standing fuse's upper clip read {{ m.ma_fuse_to_com_ohms }} to the COM tab, also more than the leads' own reading. Something lies between that clip and COM. We do not know what, and we name no part for it. {% endif %}With a good fuse, a current range that reads nothing points at one of these joints: read each against the same pair on the good instrument. {% endif +%}

### The fuses

The two fuses are in clips on the battery side, beside the meter jacks. The fuse that lies along the bottom edge is
below the mA jack, and it is marked {{ board.inside.fuses.a_jack.marking }}. The fuse that stands along the right edge,
above the 10 A jack, is marked {{ board.inside.fuses.ma_jack.marking }}. Both have white ceramic bodies and the UL
recognized-component mark.

What matters on ohms is whether a fuse reads a small figure or no reading at all. A small figure says that the fuse
carries current. No reading, with the meter showing that it has no value, says that the fuse is open. Ours were read
{{ board.inside.fuses.resistance_read }}; we did not note whether that was the same meter and leads. So our two figures
tell you little on their own: on the 10 A fuse {{ board.inside.fuses.a_jack.resistance_seen }}, and on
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
{{ m.ss34_diode_test_leads }}, and {{ m.ss34_diode_test_reversed }} with the leads the other way round. That is our one reading of that part, with the cell out. A diode that reads near zero both ways
is shorted, and one that gives no reading either way is open. We have not traced what else is joined to it, so a reading
a little different from ours is not, on its own, a fault: compare with the good instrument's same part.

{% endif %}
