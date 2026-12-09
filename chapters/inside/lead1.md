{#! sources: board:inside (parts, processor: lead1_marks, lead1_where, lead1_count, lead1_not, lead1_agrees, lead1_measured); photograph 4086 (first set, read by the project lead); web:STMicroelectronics, STM32H7B0xB data sheet DS13196 Rev 7, Table 7 (pin/ball definition, LQFP100 column) and Table 127 (LQFP100 mechanical data: the leads 0.50 mm apart); board:inside (pins: the VSS leads; measured.ground_hole) !#}
{% set cpu = board.inside.parts | selectattr("id", "equalto", "processor") | first %}
{% set pins = board.inside.pins %}
The processor is the chip that runs the firmware. On our board it is the large square part on the display side, beside the
display's connector. Its package has 100 leads, the package the firmware's build names (STM32H7B0VBT6); on our photographs we counted 25 leads on each of two sides. A lead is one of the metal legs that come out of a package, and it is the
only place where a wire can touch the chip inside. The leads are numbered from 1 to 100 round the package. Lead 1 is the
one the numbering starts from, and it is called pin 1 in most data sheets. A data sheet is the maker's own document for a
part: for the processor it is ST's data sheet DS13196, and its Table 7 gives the number of each lead for each package.

We found lead 1 by its marks, and we have not checked any lead with a meter. This section says what we saw, how the count
goes from there, and what is still unchecked.

### The three marks

Lead 1 is at one corner of the package. Three things mark that corner. We saw the first two on photograph 4086, of the
side of the board where the processor sits, and again on the instrument. We saw the third on the instrument; it is not
clear on the photograph.

{% for mark in cpu.lead1_marks +%}
{{ loop.index }}. {{ mark[0] | upper }}{{ mark[1:] }}.
{% endfor %}

{{ photo("part-processor", "A photograph of the processor of one ZT-706S, board marked " ~ board.inside.board.revision ~ ". Mark 1 is beside the white dot printed on the board, mark 2 beside the small round dent in the package's face, both at the same corner; mark 3 is beside the can printed 25.000 MHZ, upside down in the picture; mark 4 is beside the larger, shallower round mark at the opposite corner, which is not the mark of lead 1.") }}

The dot and the dent are on the same corner. The corner that has them is the one the count starts from.

Not every round mark is the one: {{ cpu.lead1_not }} is not a mark of lead 1. Do not count from it.

### The count

Lead 1 is {{ cpu.lead1_where }}. A crystal is a small
quartz part that sets the clock of the processor; the can is its metal housing, and the print on it is its frequency,
25 megahertz. Count from lead 1 {{ cpu.lead1_count }}; anticlockwise is the direction in which a clock's hands do not
turn. Leads 1 to 25 are the first side of the package, so the next side starts with lead 26, and the corners of the package are leads 25/26, 50/51, 75/76 and 100 (the last lead before lead 1).

{{ package("Drawing of the processor's package, seen from above and turned as in photograph 4086. Lead 1 is filled. The three marks at its corner are labelled, the larger mark at the opposite corner is marked as not lead 1, the corner numbers 1, 25, 26, 50, 51, 75, 76 and 100 are shown, and the arrow shows the count. The lead numbers are those of ST's data sheet DS13196 for the 100-lead package; the drawing is ours and is made from the marks. No lead was tied to anything by a meter, so lead 1 is found by its marks and is not checked with a meter.") }}

### Why we think the count is right

The can lies beside the middle of that first row. The data sheet puts the two leads of the 25 megahertz crystal at 12 and 13,
and those leads are in the middle of the first row. That agrees with the count. It does not prove it. The agreement is a
place that fits, not a track that we followed.

### What is not checked

{% if not cpu.lead1_measured %}No lead was confirmed with a meter.{% endif %} The lead numbers in this section, and in the table
that follows, are the data sheet's numbers for the 100-lead package; they are not printed on the chip, whose top carries
no marking, so the count here rests on the three marks above. Our photographs show leads on all four sides; we counted 25 on each side they show whole, and the other two sides are under the flat cable or outside our photographs.

**How the count can be checked.** A reader with a second meter can test it, with the cell out (no power anywhere on the
board, so a probe that slips between two leads joins no supply). Set the meter to continuity, which beeps when its two
probes are joined. The data sheet gives five leads as the processor's ground: {% for r in pins if r.name == "VSS" %}{{ r.lead | join(", ") }}{% endfor %}. Hold one
probe on a point of the board's ground{% if board.inside.measured.spring_to_shield is sameas true %} (on ours, the shield on the battery side beeped to the cell's minus){% endif %} and touch the other, with a fine tip, to each of those leads in turn. Each of
them beeps if the count is right, and if the point you hold is the board's ground. {% set vss = pins | selectattr("name", "equalto", "VSS") | first %}{% set nb = vss.lead[0] - 1 %}A lead next to the first of them, lead {{ nb }}, should not beep. {% for p in pins if p.lead == nb %}{{ p.name }}{% endfor %} is not a supply lead, and the firmware does not use it. Unless the board joins it to ground for some other reason, it should not beep.
{% if board.inside.measured.ground_hole is not none %}Hole {{ board.inside.measured.ground_hole }} of the four beside the box TMS TCK VIN GND is ground on our board ({{ ref("mods/wireless-holes", "The four holes for the module") }}).{% else %}Which point of our board is ground is one of the readings we have not made yet; the hole printed GND beside
the box TMS TCK VIN GND is the board's own print for it.{% endif %} We have not made this check, and the leads are
close together: about half a millimetre apart, by the data sheet's drawing of the package, so look at the tip under a
good light before you trust a beep.

### Three points about the numbering

- A package is the plastic body of a chip and the leads that come out of it.
- The numbers follow the leads, not the board. Lead 1 is a place on the package; it is not the first thing you see on the board.
- The processor's leads have names as well as numbers. The next section, "The processor's leads", gives each one's name and
  what it does on the board.
