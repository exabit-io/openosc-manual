{#! sources: board:inside.parts and board:inside.display_cable (the display's flat cable: how it is held not established; we did not get it out of the board); photographs inside-jack-end-wire (4047) and part-display-cable (4097), one ZT-706S, board V2.7; circuits/parts.yml (jumper wires, hook-clip leads, breadboard); dmm-functions/resistance (the leads' resistance and REL); dmm-tools/relative; dmm-tools/statistics ("Catching an intermittent fault"); dmm-first/continuity; physics: resistance of a conductor R = ρL/A (ρ the material, L the length, A the cross-section), and heating P = I²R !#}
### What it does

A wire is a conductor, a metal thread that carries current from one point to another. Its insulation, a plastic or rubber sheath, keeps the current on its way. A cable is several wires in one sheath. A connector joins wires to a circuit or to another wire, and parts them again.

A wire is never perfect. Its resistance is set by its material, its length and its cross-section. Physics writes it as:

$$R = \frac{\rho L}{A}$$

A short, thick wire has very little resistance, but not none. That small resistance is what the test leads add to every reading, and what the resistance function takes away with REL: see {{ ref("dmm-functions/resistance", "Resistance") }}.

### What it looks like

A solid wire has one metal core. A stranded wire has many fine strands twisted together, and bends more easily. A jumper wire is a short length of solid wire with a stripped end, of the kind a breadboard takes. A flat cable is several wires side by side in one flat sheath. A lead is a wire with a plug or a clip at each end: the test leads of the meter have probes, and the generator's two hook-clip leads have hooks.

{% if board.inside is defined %}
On our instrument there is a bare wire at the jack end of the board. At the fuse that lies along the bottom edge ({{ board.inside.fuses.a_jack.marking }}): {{ board.inside.traced.fuse_to_bare_wire }}. We traced this by eye, on photographs of one board. With the cell out, a second meter on ohms {% if board.inside.measured.wire_end_to_com_tab %}read {{ board.inside.measured.wire_end_to_com_tab_ohms }} from the wire's upper end to the COM jack's tab, with its own leads at {{ board.inside.measured.leads_shorted_ohms }} touched together{% else %}found no path from the wire's upper end to the COM jack's tab{% endif %}: seen once. {{ photo("inside-jack-end-wire", "A bare wire at the jack end of one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}

The display's flat cable runs from the board into a long cream connector. It is a flat cable in a connector, as the photograph shows. We did not get it out of the board, and we do not know how it is held. {{ photo("part-display-cable", "The display's flat orange cable, with fine lines along it, bending down into a long cream connector with a dark bar along its edge, on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}
{% else %}
We have not examined the wires inside the ZT-703S, so we describe only the leads and the kit.
{% endif %}

### Its symbol

{{ figure("wire-kinds", "Solid wire, stranded wire, a jumper wire and a flat cable, drawn.") }}

In a circuit drawing a wire is a plain line. Where wires join, a dot marks the joint. Wires that cross with no dot between them are not joined: {{ ref("electricity/drawings", "How a circuit drawing is read") }} says how the joints read.

### How it is specified, and what may replace it

- **Cross-section, or gauge.** The thickness of the conductor. A thicker wire has less resistance and can carry more current. A replacement is the same or thicker, so that it heats no more than the old one.
- **Current it may carry.** The current a wire can carry without overheating depends on its cross-section, on the temperature its insulation tolerates, and on whether it is bundled with other wires. A replacement carries at least the current the old one did.
- **Voltage of the insulation.** The voltage the insulation is rated for. A replacement is rated at least as high as the voltage it will see.
- **Solid or stranded.** Stranded for a lead that moves; solid for a wire that stays put on a board.
- **The connector.** Its plug or socket must fit the jack or the hole it goes into.

A wire of a smaller cross-section, or with insulation rated for less voltage, is not a replacement, even if it fits.

### How it fails, and how the instrument shows it

- **A break inside the insulation.** The conductor breaks, but the insulation keeps the two halves in place. From outside the wire looks whole. A continuity test can show silence, or a beep that comes and goes as the wire is moved.
- **A corroded or loose contact.** The resistance rises at the contact, and a reading jumps when the wire is moved.

The meter finds both with its continuity test, and with a resistance reading that rises when the wire is moved. {{ ref("dmm-tools/statistics", "Catching an intermittent fault") }} shows how to catch a fault that comes and goes. A beep does not name a short: {{ ref("dmm-first/continuity", "What the beep means") }}.

### Where it sits in the instrument

{% if board.inside is defined %}
The test leads and the probes plug into the jacks. Inside the case, a bare wire runs on the board, as "What it looks like" says, and the display's flat cable runs into its connector. We have not traced the other wires of the board.
{% else %}
The test leads plug into the jacks. We have not examined the wiring of the ZT-703S.
{% endif %}

### Measure it

Find the resistance of the test leads, in two ways, and compare them. This follows {{ ref("dmm-functions/resistance", "How to measure") }}.

1. Lift both leads, select resistance, and check the three things: the resistor symbol, the unit {{ says("Ω") }}, and the hint {{ says("COM+V") }}.
2. Touch the two probe tips together, and write the reading down. It is the resistance of the leads and of the tips together.
3. Lift the tips. Put them on the two ends of a short jumper wire, and write that reading down too.
4. Lift the tips. Touch them together and press {{ key("REL") }}. The reading goes to zero. Put the tips on the jumper wire again: it reads close to zero.

The check is the second way: the two readings of steps 2 and 3 agree closely, because a short wire adds almost nothing to the leads. The reading of step 4 is the jumper wire with the leads taken away. A reading that jumps when you move a lead in its jack means a poor contact, not a wire: push the lead in fully and test again.

{% if board.inside is defined %}One pair of leads, on a second meter, read {{ board.inside.measured.leads_shorted_ohms }} touched together, once. Your own leads will read differently.{% else %}We have not measured the leads of a meter for this model, so no value is printed.{% endif %} {{ ref("dmm-tools/relative", "Relative measurement") }} says what REL does to later readings.

**Read more.** {{ book() }}.
