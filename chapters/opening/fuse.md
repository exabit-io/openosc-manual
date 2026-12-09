{#! sources: board:inside (the fuses; the owner's photographs of one ZT-706S with its board marked V2.7, and the owner's account of 2026-12-09); board:markings (the label on the back of the case); zoyi:fuse replacement (ZT-706S manual, page 30, PDF p34), warranty (the page before the contents, PDF p2), safety instructions (PDF p6) !#}
{#! open: Replace a fuse: which fuse sits where was traced on photographs and the owner has not confirmed it; how a fuse comes out of its clips was not recorded (the photographs show each held in the fingers); the size, the letter for the speed and the breaking capacity are unknown. No equal part is named, by rule. !#}
{#! open: Replace a fuse, the check afterwards: it uses the loop of the Current page, which draws under 10 mA. It shows that the jack passes a small current. It does not show what the fuse is. !#}
**Do not open the case for a fuse if the cell is swollen, hot or leaking, or shows rust.** The cell comes out before the
fuse is touched, and the rule at the top of {{ ref("opening/cell", "Replace the cell") }} applies.

What this section says about the fuses was read off photographs of {{ board.inside.seen }}. Its board is marked
{{ board.inside.board.revision }}. Another unit, or another revision of the board, may hold other fuses, or hold them
elsewhere. Where yours differs, what is printed on yours counts.

The manufacturer's manual says to replace a fuse that blows or malfunctions with a new one of the same model (page 30).
It says its warranty does not cover blown fuses (the page headed "Limited Warranty and Scope of Rights and
Responsibilities", before the table of contents).

### The two fuses

There are two fuses. Each lies in its own pair of clips on the battery side of the board, beside the meter jacks. Both
have a white ceramic body. Here is what is printed on each, and where each sits when you look at the board from the
back with the jacks along the bottom:

| Printed on the fuse | Where it sits |
|:-----------------------|:----------------------------|
| **{{ board.inside.fuses.a_jack.marking }}**, also {{ board.inside.fuses.a_jack.maker_marking }} and {{ board.inside.fuses.a_jack.approval_mark }} | {{ board.inside.fuses.a_jack.place }} |
| **{{ board.inside.fuses.ma_jack.marking }}** | {{ board.inside.fuses.ma_jack.place }} |

{% if board.inside.fuses.place_checked %}
The owner has confirmed which fuse sits where.
{% else %}
Where each fuse sits was traced on the photographs, from the copper between the jacks and the clips. The owner has not
confirmed it. Do not go by the place: go by the marking on the fuse you take out.
{% endif +%}

{{ photo("inside-fuse-places", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", the jack end of the board seen from the back." ~ ("" if board.inside.fuses.place_checked else " Which fuse is which was traced on photographs and is not confirmed.") ~ " Numbers 1 to 4 are explained below the picture.") }}

In this picture, mark 1 is the fuse that lies along the bottom edge, and mark 2 is the fuse that stands along the right edge. Mark 3 is the jack that the board prints mAuA (the case says mA), and mark 4 is the jack that the board prints 10A. The marking on each fuse cannot be read at this size.

### What is not known

A fuse is rated for a current, a voltage, how large a fault it can break and how fast it blows. Its size shows none of
these, so do not choose a fuse by its size.{% if not (board.inside.fuses.speed_marking or board.inside.fuses.breaking_capacity) %} Of those four, only the current and the voltage are printed on these fuses.{% endif +%}

- **The back of the case** is printed: "{{ board.markings.back }}". The manufacturer's manual gives no rating for either
  fuse, so the ratings that the case refers to are not there. What the case does say is quick acting.
- **The speed:** {% if board.inside.fuses.speed_marking %}{{ board.inside.fuses.speed_marking }}{% else %}no letter for it was read on either end cap{% endif %}.
- **The breaking capacity:** {% if board.inside.fuses.breaking_capacity %}{{ board.inside.fuses.breaking_capacity }}{% else %}it is not printed where the photographs show the end caps{% endif %}.
- **The size:** {% if board.inside.fuses.size_mm %}{{ board.inside.fuses.size_mm }}{% else %}the length and the diameter were not measured{% endif %}.

This manual names no substitute fuse, no shop and no part number. A fuse that is not the same part as the one that
came out is not an equal fuse. If you cannot establish an equal fuse, do not fit one, and do not use that jack.

### Take a fuse out and fit the same part

Do one fuse at a time. Finish the first before you touch the second, so that the two cannot be mixed up.

1. Switch the instrument off: hold {{ key("POWER") }} until the bar is full
   ({{ ref("tour/power", "What is saved when you switch off") }}).
2. Take the USB cable out of the instrument.
3. Take off the test leads, the probes and the generator's leads.
4. Open the back as in {{ ref("opening/back", "Open the back, and close it again") }}.
5. Take the cell out, from the step "Look at the cell" on, in {{ ref("opening/cell", "Take the cell out") }}. The cell
   comes out before anything else is touched. If it is swollen, hot or leaking, or shows rust, stop.
6. Take one fuse out of its two clips with your fingers. Use no metal tool. If it does not come out under gentle
   pressure, stop, and go on at the step that puts the cell back.
7. Read the marking on the fuse that came out. In the instrument photographed, the two read
   {{ board.inside.fuses.a_jack.marking }} and {{ board.inside.fuses.ma_jack.marking }}. If yours reads otherwise, what is
   printed on yours counts.
8. Hold the new fuse next to the old one: the same marking, the same size, the same body. It must also be quick acting,
   as the back of the case says. If you cannot establish that it is equal, do not fit it and do not use that jack: go on at the step that puts the cell back.
9. Put the new fuse into the same clips that the old one came out of, the same way as the old one lay.
10. If the other fuse is to be changed too, do it now, from step 6.
11. Look at both fuses: each lies in its own clips, and nothing loose is left in the case.
12. Put the cell back, last, the same way round as it lay, with its minus end against the spring:
    {{ ref("opening/cell", "Fit the cell") }}.
13. Close the back as in {{ ref("opening/back", "Open the back, and close it again") }}.

While the back is off, do not switch the instrument on, do not connect a cable or a lead, and do not touch a pad with a
probe.

### Afterwards

With the back closed and the screws in, check the jack you worked on with the walk-through in
{{ ref("dmm-functions/current", "Current") }}: a small circuit of a 9 V battery, a resistor and an LED. Build it and follow
its steps from the first, with the red lead in the jack you worked on, and read the current. If there is no
reading, look at the list "What can go wrong" on that page. If you cannot make the jack read, do not use it.

To learn whether the fuse you took out had blown, test it as in {{ ref("dmm-first/continuity", "Testing a fuse") }}.
