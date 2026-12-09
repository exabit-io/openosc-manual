{#! sources: board:inside (measured, fuses, traced, cell); the readings are ours, seen once each, and each says so !#}
These readings are made as {{ ref("faults/board", "On the open board") }} says: the back off, the cell out, the instrument switched off, and the second meter checked first by touching its two leads together.

{% set m = board.inside.measured %}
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
