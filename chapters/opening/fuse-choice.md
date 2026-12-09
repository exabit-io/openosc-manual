{#! sources: board:inside (the fuses of one ZT-706S with its board marked V2.7; their size read on photograph 4015 against the cell); our notes of the take-apart, 2026-12-09 (no other marking on the fuses); board:markings (the label on the back of the case, the print at the current jacks); zoyi:fuse replacement (ZT-706S manual, page 30, PDF p34); general: how catalogues describe a cartridge fuse (size, F and T for the speed, H and L for the breaking capacity, IEC 60127) !#}
{#! open: Choose a fuse: the size of the fuses was read on a photograph against the cell, not with a ruler. No letter for the speed and no breaking capacity is printed on the fuses that came in the instrument, so the text says what to choose (quick acting, high breaking capacity) from the print on the case and from general practice. !#}
The manufacturer's manual says to fit a new fuse "of the same model" (page 30) and shows no ratings. The fuses that came
in our instrument, {{ board.inside.seen }}, are printed with a current and a voltage and little else. So this section
says what a new fuse has to match, and how a catalogue writes it.

A fuse is described by five things. The new one matches the old one in all five.

**The current.** The same, or the next lower value if the same cannot be had, and never a higher one:
{{ board.inside.fuses.a_jack.marking.split(" ")[0] }} for the one, {{ board.inside.fuses.ma_jack.marking.split(" ")[0] }} for the other.
The case prints the same limits at the jacks: "{{ board.markings.a_jack }}" and "{{ board.markings.ma_jack }}". Never fit a higher
one so that it blows less often. The fuse is what stands between a mistake and a burnt lead or a burnt instrument.

**The voltage.** {{ board.inside.fuses.a_jack.marking.split(" ")[1] }} or more.

**The speed.** Quick acting. The back of the case says so: "{{ board.markings.back }}". That label points to ratings in
the manual, and the manufacturer's manual shows none, so the print on the fuses is what there is.{% if not board.inside.fuses.speed_marking %} Ours carry no letter for the speed.{% endif %} Catalogues mark a
quick-acting fuse F and a slow one T: choose F.

**The size.** Ours are {{ board.inside.fuses.size_mm }} ({{ board.inside.fuses.size_read }}). Catalogues call that size
{{ board.inside.fuses.size_name }}. Measure the one you take out.

**The body and the breaking capacity.** The breaking capacity is the largest fault current that the fuse can still
switch off. A ceramic fuse, usually filled with sand, is built for a high one, and catalogues mark it H. A glass fuse has a low
one, marked L, and can burst when a strong source feeds the fault.{% if not board.inside.fuses.breaking_capacity %} No breaking capacity is printed on ours{% if board.inside.fuses.no_other_marking_seen %}: they carry no marking beyond what the table shows{% endif %}.{% endif %} Choose
a ceramic fuse with H in its marking, and never a glass one.

Put together, a catalogue writes the pair as F10AH250V and F600mAH250V, size {{ board.inside.fuses.size_name }}: quick
acting, the current, high breaking capacity, the voltage. We name no maker and no shop.

If you cannot find 600 mA in the right kind, the next lower value that catalogues carry is 500 mA. Until you have the
right fuse, that current jack stays out of use: a jack with no fuse has no protection against an overload. The other
jack has its own fuse. Never bridge the clips with wire or foil: a bridged clip leaves the jack with no fuse, and an
overload then runs through the meter and the leads.
