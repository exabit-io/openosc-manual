{#! sources: datasheet:onsemi, drawing 98ASB42420B, PDIP-8, Case 626-05, Issue P, 22 Apr 2015 (lead pitch, page 12 of the LM358 sheet, LM258/LM358/LM2904 family); datasheet:onsemi, drawing 98AON13880G, TO-92 3, Case 135AN, Issue O, 31 Jul 2016 (lead spacing, in 2N3904/D, Rev. 3, October 2024); datasheet:onsemi, drawing 98AON34918E, SOIC-8, Case 751AZ, Issue B, 18 May 2015 (lead pitch); datasheet:onsemi, drawing 98ASB42226B, SOT-23-3, Case 318, Issue AV, 01 Dec 2026 (footprint pitch); datasheet:Microchip, drawing C04-074 Rev C, 32-Lead Plastic Thin Quad Flatpack (PT), 7x7x1.0 mm body, sheet 2 (lead pitch); board:inside.parts (processor, b628, sl6tj, vpt); board:inside.unmarked and unmarked_chips; circuits/parts.yml (the kit's parts); this manual: parts/resistor-codes, parts/capacitor-codes !#}
{% set pk = ex("ds-packages") %}
A **package** is the case a chip or a part comes in. Its **leads** are the metal legs that carry the signal, and the **pitch** is the distance from one lead to the next. The package decides how the part is put on a board.

### Through the board, or on its surface

A **through-hole** package has leads that go through holes in the board and are soldered on the other side. A DIP and a TO-92 are through-hole packages. A **surface-mounted** package has leads or pads that are soldered to the surface of the board, with no hole. A SOIC, a SOT-23 and the four-sided packages are surface-mounted.

{{ figure("package-kinds", "Outlines of five packages, not to scale: a DIP-8 with leads through holes, a SOIC-8 with short leads on the surface, a SOT-23 with three leads, a TO-92 with three legs, and a square package with leads on all four sides.") }}

The table gives the leads and the pitch of the packages named here, each from its maker's drawing.

| Package | Mounting | Leads | Lead pitch (its drawing) |
| --- | --- | --- | --- |
| DIP-8 | through the board | 8 | {{ pk.dip8 }} ({{ pk.dip8_condition }}) |
| TO-92 | through the board | 3 | {{ pk.to92 }} ({{ pk.to92_condition }}) |
| SOIC-8 | on the surface | 8 | {{ pk.soic8 }} ({{ pk.soic8_condition }}) |
| SOT-23 | on the surface | 3 | {{ pk.sot23 }} ({{ pk.sot23_condition }}) |
| TQFP-32 | on the surface, leads on all four sides | 32 | {{ pk.tqfp32 }} ({{ pk.tqfp32_condition }}) |

The kit's LM358 and NE555 are 8-pin DIPs, and its DS18B20 temperature sensor has three legs in a TO-92 package ({{ ref("bench/kit", "What to buy") }} lists them). A package is not a value: the value of a part is printed on it, or it is in a code, and {{ ref("parts/resistor-codes", "Reading a resistor's value") }} and {{ ref("parts/capacitor-codes", "Reading a capacitor's value") }} say how the codes are read.

### On our board

{% if board.inside is defined %}
The processor has leads on all four sides, and its count and lead 1 are in {{ ref("chips/pins", "How the leads of a chip are counted") }}. Counting the processor, the board has {{ board.inside.unmarked_chips }} chips with no print at all. Besides the processor, they are:

{% for u in board.inside.unmarked +%}
- a part with {{ u.leads }} leads, {{ u.where }}.
{% endfor %}

The other parts with leads on this board, and their places, are:

- {{ onboard("b628").marking }}, with {{ onboard("b628").leads }} leads: {{ onboard("b628").where }}.
- {{ onboard("sl6tj").marking }}, with {{ onboard("sl6tj").leads }} leads, {{ onboard("sl6tj").count }} of them: {{ onboard("sl6tj").where }}.
- {{ onboard("vpt").marking }}: {{ onboard("vpt").where }}. Its leads are {{ onboard("vpt").leads }}.

{{ photo("wireless-holes", "The two blank parts with their leads, beside the box of holes, on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

### Measure it

You need a ruler, an eight-lead chip from the kit, and the 2N3904 from the kit.

1. Put the eight-lead chip on the bench with its notch at the top. Count the leads down its left side, then up its right side. Check: four on each side.
2. Lay the ruler along one row of leads, from the middle of the first lead to the middle of the fourth. That is three pitches. Divide the reading by three. A ruler reads to about half a millimetre, so over three pitches the answer is good to about a sixth of a millimetre per pitch. Check: the answer is within a sixth of a millimetre of {{ pk.dip8 }} ({{ pk.dip8_condition }}). The reading tells {{ pk.dip8 }} from 2 mm, but not from 2.5 mm.
3. Put the TO-92 part on the bench with its flat face towards you and count its three legs. Check: three.

**Read more.** {{ book() }}.
