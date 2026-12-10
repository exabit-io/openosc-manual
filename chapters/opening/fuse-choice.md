{#! sources: board:inside (the fuses of one ZT-706S with its board marked V2.7: their print, read on our photographs; their size, measured with a rule; their maker and series, identified from the print and the maker's data sheet, and the sheet's figures with page and condition: fuses.maker to fuses.sheet_ratings_ma); our notes of the take-apart, 2026-12-09; board:markings (the label on the back of the case, the print at the current jacks); zoyi:fuse replacement (ZT-706S manual, page 30, PDF p34); general: how catalogues describe a cartridge fuse (size, F and T for the speed, H and L for the breaking capacity, the steps of current in IEC 60127); board:inside fuses.catalogues_read (three sheets of another maker, read on its own site on 2026-12-10) !#}
{#! open: Choose a fuse: the maker and the series rest on the print on the caps and on the maker's data sheet of 2013. On the 600 mA fuse the trade mark is under its clip in our photographs, so its series rests on the end of the same name and the same mark. The sheet lists no 600 mA, and we have not asked the maker why ours is one. The sheet's figures are the series', and none was measured on our fuses. !#}
{% set f = board.inside.fuses %}
The manufacturer's manual says to fit a new fuse "of the same model" (page 30) and shows no ratings. So this section
says whose fuses came in our instrument, {{ board.inside.seen }}, what a new fuse has to match, and how a catalogue
writes it. We name no shop.

### Whose fuses they are

The 10 A fuse has its rating on one cap, and on the other the name of its series, {{ f.series }}, with
{{ f.trade_mark }} before it and the approval mark after it. The Z in a ring is the maker's trade mark. On the 600 mA
fuse our photographs show the end of the same name, {{ f.ma_jack.maker_marking_part }}, and the same approval mark; the
rest of that cap is under its clip.

{{ f.series }} is the name {{ f.maker_full }} gives to {{ f.series_is }}: so says {{ f.series_is_from }}. We identified the
10 A fuse from {{ f.identified_from }}. The 600 mA fuse we take to be of the same series, from the part of its print
that shows. The sheet is {{ f.sheet }}. It gives the figures below. They are the maker's figures for the series, as the
sheet states them; we measured none of them on ours.

| What | The maker's figure | Condition | Page |
| --- | --- | --- | --- |
{% for x in f.sheet_figures %}| {{ x.what }} | {{ x.figure }} | {{ x.condition }} | {{ x.page }} |
{% endfor +%}

### What a new fuse has to match

A fuse is described by five things. The new one matches the old one in all five.
{% if f.sheet_has_600ma is sameas false +%}

In short: for the 10 A jack, a quick-acting ceramic fuse of 5 × 20 mm, 10 A and 250 V. For the 600 mA jack, the same
kind at 600 mA if you can get one, and otherwise at 500 mA. Never a glass fuse, and never 630 mA.
{% endif +%}

**The current.** The same, or the next lower value if the same cannot be had, and never a higher one:
{{ f.a_jack.marking.split(" ")[0] }} for the one, {{ f.ma_jack.marking.split(" ")[0] }} for the other.
The case prints the same limits at the jacks: "{{ board.markings.a_jack }}" and "{{ board.markings.ma_jack }}". Never fit a higher
one so that it blows less often. The fuse is what stands between a mistake and a burnt lead or a burnt instrument.
{% if f.sheet_has_600ma is sameas false +%}

You may not find a ceramic 600 mA fuse of this size. The maker's table for the series, which the sheet says follows IEC 60127, the
international standard for small cartridge fuses (page 3), runs {{ f.sheet_ratings_ma | join(", ") }} mA, and then
from 1 A up: it has no 600 mA.{% set iec = f.catalogues_read | selectattr("standard", "equalto", "IEC 60127") | list %}{% set makers = f.catalogues_read | map(attribute="maker") | unique | list %}{% if iec and makers | length == 1 %} The sheets of another maker for quick-acting fuses of this size made to that standard, which we read on {{ f.catalogues_read_on }}, do the same{% for c in iec %}{% if loop.first %}: the {{ c.body }}{% else %} and the {{ c.body }}{% endif %}{% endfor %} ones list 500 mA and 630 mA, and no 600 mA.{% endif +%}
Our own 600 mA fuse, which we take to be of this series, is a rating the maker's table does not list; we do not know
why, and we have not asked the maker. So if a ceramic, quick-acting 600 mA fuse of this size can be had, fit it: it matches ours. If not, fit 500 mA, the
next lower value. It opens on a smaller overload than a 600 mA fuse would. With a 500 mA fuse fitted,
measure no more than 500 mA through that jack: the fuse's rating is then the jack's limit, not the print on the case. 630 mA is the nearer value, but it is higher than 600 mA: never fit it. Know what this choice rests on. The manufacturer's manual asks for a fuse of the same model and gives no rating for it (page 30), and the maker's sheet gives the breaking capacity at 250 V AC only, with no figure for DC ({{ f.breaking_capacity_from }}).{% if board.manual.ma_drawing %} The case beside the mA jack is printed {{ board.markings.ma_jack }}. The manufacturer's manual draws that jack as {{ board.manual.ma_drawing }} and lists it as up to {{ board.manual.ma_table }} (page 24). Our fuse and the case agree on 600 mA; the manual's two figures do not.{% endif %} 10 A is in the maker's
table, so the other fuse can be had as it is.
{% set glass = f.catalogues_read | selectattr("has_600ma", "sameas", true) | selectattr("body", "equalto", "glass") | list %}{% for c in glass %}

Where a catalogue does list a quick-acting 600 mA fuse of this size, look at its body. The one we read, from the same
other maker, is made to the North American standard {{ c.standard }} and is glass, with a breaking capacity of
{{ c.breaking }} for {{ c.breaking_range }}. The rule for the body, below, rules it out.
{% endfor %}
{% endif +%}

**The voltage.** {{ f.a_jack.marking.split(" ")[1] }} or more.

**The speed.** Quick acting. The back of the case says so: "{{ board.markings.back }}". That label points to ratings in
the manual, and the manufacturer's manual shows none. Our caps name their series,
{{ f.speed_marking }}, and the title of the maker's data sheet calls that series fast acting (page 1). Catalogues mark a
quick-acting fuse F and a slow one T: choose F.

{% set size = f.sheet_figures | selectattr("what", "equalto", "Size") | first %}**The size.** Ours are {{ f.size_mm }} ({{ f.size_read }}).
To within a division of the rule, that is the size catalogues call {{ f.size_name }}, which the maker's sheet gives as {{ size.figure }} (page {{ size.page }}).
Measure the one you take out.

**The body and the breaking capacity.** The breaking capacity is the largest fault current that the fuse can still
switch off. A ceramic fuse, usually filled with sand, is built for a high one, and catalogues mark it H. A glass fuse has a low
one, marked L, and can burst when a strong source feeds the fault. Ours are ceramic, and the maker gives their series
a breaking capacity of {{ f.breaking_capacity }} ({{ f.breaking_capacity_from }}){% if f.breaking_capacity_printed is sameas false %}; no letter for it is printed on our caps{% endif %}. Choose
a ceramic fuse with H in its marking and a breaking capacity of at least {{ f.breaking_capacity }} on its own sheet,
and never a glass one.

Put together, a catalogue writes the fuses you look for as F10AH250V and F600mAH250V, or F500mAH250V where 600 mA
cannot be had, size {{ f.size_name }}: quick acting, the current, high breaking capacity, the voltage.

Until you have the right fuse, that current jack stays out of use: a jack with no fuse has no protection against an overload. The other
jack has its own fuse. Never bridge the clips with wire or foil: a bridged clip leaves the jack with no fuse, and an
overload then runs through the meter and the leads.
