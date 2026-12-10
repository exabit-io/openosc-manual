{#! sources: physics: none; the counting of a chip's leads from a mark is the convention of the package outlines in the makers' data sheets; datasheet:Texas Instruments, "NE555 and family", SLFS022K, revised March 2026, p3 (the pin configuration and the pin functions: GND is pin 1, VCC is pin 8), printed through ex("ds-ne555") from course/datasheets.yml; datasheet:Texas Instruments, "LM358 and family", SLOS068AB, revised October 2024, p3 (the pin configuration of the 8-lead packages), printed through ex("ds-lm358") from course/datasheets.yml; the layout of pins 1 to 4 on one side and 5 to 8 on the other: the same two pages, top view; circuits/parts.yml (u-timer, u-opamp); boards/zt706s.yml (the processor's entries lead1_marks, lead1_where, lead1_count, lead1_not, lead1_agrees and lead1_measured, read off our photograph; no lead tied to a meter); photos/photos.yml (part-processor); this manual: practice/timer-astable and practice/opamp (the two chips in powered circuits, wired by this count), bench/breadboard !#}
{% set n = ex("ds-ne555") %}
{% set l = ex("ds-lm358") %}
Every lead of a chip has a number, and the data sheet uses it to name the lead. The number is counted from lead 1, and lead 1 is found from a mark on the package. Once the mark is found, the rest follows from the way the leads are arranged.

### Finding lead 1

Lead 1 is usually marked by a notch cut into one end of the package, a dot or a dent beside it, or a cut corner of a square package. The data sheet's package drawing says which for the part. Find the mark before anything else, then count from lead 1.

### Counting

Put the notch at the top, as seen from above. Lead 1 is the lead on the left of the notch. The count runs anticlockwise: leads 2, 3 and 4 go down the left side, lead 5 is the lowest lead on the right, leads 6 and 7 go up the right side, and lead 8 is the lead on the right of the notch, across it from lead 1. With a dot or a dent in place of the notch, the data sheet's drawing gives lead 1 beside it.

The data sheets of the two kit chips print their leads in this order. The NE555's, from {{ n.document }}, page {{ n.pins_page }}: {{ n.pins }}. The LM358's, from {{ l.document }}, page {{ l.pins_page }}: {{ l.pins }}. In both, lead 1 and lead 8 sit at the same end, one either side of the notch.

{{ figure("pin-count", "A DIP-8 from above, with its notch and dot, and a four-sided package with a corner mark. The leads are numbered anticlockwise from lead 1. Drawn, not to scale.") }}

### Our board

{% if board.inside is defined %}{% set p = onboard("processor") %}
The processor is a square part with leads on all four sides: {{ p.leads }}. Its top is blank, so the mark of lead 1 is found on the corner, not on a printed number. The marks we could see at that corner are: {% for m in p.lead1_marks %}{{ m }}{% if not loop.last %}; {% endif %}{% endfor %}. Lead 1 is {{ p.lead1_where }}. The count runs {{ p.lead1_count }}. The mark at the opposite corner, {{ p.lead1_not }}, is not lead 1.

One thing agrees with the count: {{ p.lead1_agrees }}. That is a place that fits it, not a lead we followed. {% if not p.lead1_measured %}No lead was tied to a pad or a hole with a meter, so we have not measured it.{% endif +%}

{{ photo("part-processor", "The processor of one ZT-706S, board " ~ board.inside.board.revision ~ ", from above: the marks at one corner, the display's cable over the lower corner. Our photograph, not a drawing.") }}
{% else %}
The ZT-703S edition does not give the processor's leads. The counting above is the same on any chip with a mark.
{% endif +%}

### Measure it

You need the NE555 and the LM358 from the kit and a breadboard. Both chips are eight-lead DIPs, placed across the middle channel of the breadboard as {{ ref("bench/breadboard", "The breadboard") }} describes.

1. Place the NE555 with its notch at the end away from you. Point at each lead in turn, without touching it, and say its number, counting from lead 1 as above.
2. Check: lead 8 sits across the notch from lead 1, and lead 4 is across from lead 5.
3. Do the same with the LM358, whose notch you also set at the end away from you.

The count is tested when the chip is wired: the powered circuits of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} and {{ ref("practice/opamp", "An op-amp amplifier") }} wire the chip by this count, and a circuit that works as its section says has its leads right.

**Read more.** {{ book() }}.
