{#! sources: physics: a conductor lets charge move through it with little resistance; an insulator lets almost none through; the resistance of a conductor is R = ρL/A (material, length, cross-section); water with dissolved salts and the body conduct a little; this manual: parts/wire (the leads' resistance; REL), dmm-first/resistor (the pencil line; "Keep your fingers off the tips"), dmm-functions/resistance, dmm-first/continuity, dmm-tools/ranges; board:inside.case (the clips and the pick, our take-apart notes of 2026-12-09); photograph inside-opened (4015, one ZT-706S, board V2.7); the copper areas of the board as seen in photographs inside-jack-end-wire and inside-fuse-places !#}
A **conductor** lets charge move through it with little resistance. An **insulator** lets almost none through. Most materials sit between the two, and the resistance of a path tells you which side a material is on.

### Metals, plastics and carbon

Metals conduct well: copper, silver, aluminium and steel. Plastic, glass, dry paper, dry wood and air insulate. Between them sits carbon. The graphite of a pencil line conducts a little, which is why a pencil line has a resistance you can read ({{ ref("dmm-first/resistor", "Measure a resistor") }}). Water with salt dissolved in it conducts a little, and so does the human body. That is why wet hands change a reading ({{ ref("dmm-first/resistor", "Keep your fingers off the tips") }}).

A drawing does not show insulation. It shows a conductor as a line, and the insulation round a wire is left out of the drawing.

### What sets a conductor's resistance

A conductor's resistance depends on three things: the material, the length and the cross-section. A longer or thinner conductor has more resistance, as {{ ref("parts/wire", "How it fails, and how the instrument shows it") }} explains. An insulator's resistance is so high that the meter reads it as an open path, and shows {{ says("OL") }}. That is a reading past the meter's range, not a number we can give for the material.

### Measure it

You need the test leads, a piece of copper wire, a coin, a plastic ruler, a sheet of dry paper, a pencil, and your own hands. Nothing else is connected to the meter, so the meter's own small test current is all that flows.

1. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**. Select resistance with {{ key("F2") }}, and check the three things: the resistor symbol, the unit {{ says("Ω") }}, and the hint {{ says("COM+V") }}.
2. Touch the two tips together and press {{ key("REL") }}, as the leads' steps of {{ ref("parts/wire", "Wire, cable and connectors") }} show. The reading goes to zero. This takes the leads' own resistance out of the readings that follow.
3. Touch the tips to the two ends of a piece of copper wire. Write down what the meter does.
4. Touch the tips to two points of a coin's face. Write down what the meter does.
5. Touch the tips a short distance apart on a plastic ruler. Then touch them to a sheet of dry paper. Each should show {{ says("OL") }}.
6. Draw a line of pencil on the paper, a short one, and touch the tips to its two ends. Draw a second line of the same width, twice as long, and measure it again. The longer line reads higher.
7. This step is the exception to the rule in {{ ref("safety/limits#before-every-measurement", "Before every measurement") }}, which says: "Keep your fingers behind the protective collar of the probe." It holds only under these conditions: the instrument runs on {% if board.inside is defined %}its cell{% else %}its own power{% endif %}, the USB cable is out, and nothing else is connected to the leads, so that nothing but the instrument's own meter is connected to you. Under those conditions, select a high resistance range by hand, as {{ ref("dmm-tools/ranges", "Manual range") }} says. Hold one tip in each bare hand, and watch the reading. It moves when you press harder, or when your hands are damp. We hold no figure for the test voltage or current the meter sends through the leads on that range, so none is given here.

The check: the copper wire and the coin should read a small number of ohms, because they conduct. The ruler and the paper should show {{ says("OL") }}, because they insulate. If a metal shows {{ says("OL") }}, check the two leads in their jacks first, and then the tips against the metal.

{% if board.inside is defined %}
### In the instrument

{{ photo("inside-opened", "An opened ZT-706S, board " ~ board.inside.board.revision ~ ", with the circuit board in the front half and the cell in its holder.") }}

The case is plastic: our take-apart notes say that its clips are plastic, and so is the opening pick we used, {{ board.inside.case.clip_tool }} ({{ ref("opening/before", "Before you open it") }}). The copper areas on the board carry the current from one point to another, and they are the conductors that the fuses and the jacks sit on ({{ ref("inside/traced", "What can be followed on the photographs") }}). What the board itself is made of, we have not identified.
{% endif +%}

**Read more.** {{ book() }}.
