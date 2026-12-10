{#! sources: physics: the current through a point is the charge that passes it each second (I = Q ÷ t); the ampere is one coulomb each second (the SI definition); the electron carries a negative charge; this manual: electricity/drawings ("The supply, the ground and the open circles", the convention), electricity/resistance (Ohm's law; "The voltage across one part"), dmm-functions/current, dmm-first/which-jack, safety/current-jacks, parts/fuse, bench/supply, bench/safe, inside/traced; board:markings.ma_jack, board:inside.fuses.a_jack.marking, board:inside.fuses.ma_jack.marking (one ZT-706S, board V2.7); course/examples.yml (ohm-loop); figure current-flow !#}
{% set ohm = ex("ohm-loop") %}
**Charge** is a property of matter. Electrons carry it as negative charge, and atoms that lack electrons carry it as positive charge. Charges of one sign repel each other.

**Current** is charge that moves. The current through a point is the charge that passes that point each second. It is written I and measured in **amperes**, written A. One ampere is one coulomb of charge passing a point each second. A coulomb is written C.

### Charge moving in a wire

{{ figure("current-flow", "Charge moving along a wire, with the conventional direction of the current beside it: from plus to minus.") }}

In a metal wire the charge is carried by electrons, which carry negative charge and move from minus to plus. The current is drawn the other way round, from plus to minus. That is the convention. {{ ref("electricity/drawings", "The supply, the ground and the open circles") }} shows how the drawings keep it.

### A closed loop carries one current

A current needs a closed loop. Charge cannot pile up at the end of a wire that leads nowhere, so a current flows only round a loop that goes back to its source. A break anywhere in the loop stops it ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}).

In a single loop the current is the same at every point. Only one path is there for it, so none is lost on the way. With {{ ohm.volts }} across {{ ohm.ohms }}, the current is {{ ohm.current }} ({{ ref("electricity/resistance", "Ohm's law") }}), and that is the charge that passes any point of the loop each second.

### Measure it

You need the test leads, a battery of {{ ohm.volts }} with its clip, a resistor of {{ ohm.ohms }}, a short jumper wire, the breadboard ({{ ref("bench/kit", "What to buy") }}), and the two clip leads from that list, or two jumper wires (step 3 says how). The voltage across the resistor is taken first, with the jumper wire in the loop where the meter will go, as the steps of {{ ref("electricity/resistance", "Resistance and Ohm's law") }} do.

1. Push the resistor into the breadboard with one leg in row A and the other in row B. Join row B to row C with the jumper wire. Clip the battery on last: its red wire to row A and its black wire to row C.
2. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, select DC volts, and check the three things. Touch the black lead to row B first, then the red lead to row A. Write the voltage down: it is the voltage across the resistor alone ({{ ref("electricity/resistance", "The voltage across one part") }}).
3. Clip the battery off, and check as {{ ref("bench/safe", "Stay safe while you build") }} says. Take the jumper wire out. Lift both leads, put the red lead in the **mA** jack, select DC milliamps as {{ ref("dmm-functions/current", "How to measure") }} says, and check the three things. With the battery still off, clip one clip lead from the black tip to a jumper wire in row C first, then the other from the red tip to a jumper wire in row B. Check that neither clip touches the other. The meter is now in series with the resistor. Without clip leads, wind the bare end of a jumper wire tightly round each tip, a few turns, and push its other end into its row.
4. With both hands free, clip the battery on last: its red wire to row A, then its black wire to row C. Read the current. Clip the battery off, then lift both leads, and put the red lead back in **VΩHz**.

The check uses a second way. Divide the voltage of step 2 by {{ ohm.ohms }}. The answer should agree with the milliamp reading of step 4, within the accuracy of the meter.

A reading that stays at zero in step 4 means the meter is not in the loop: one lead is on the same side of the break as the other. Look at the rows before you touch anything else.

Before you choose the jack, work out the largest current the loop could carry, as {{ ref("safety/current-jacks", "The current jacks") }} says. For this loop it is {{ ohm.current }}, and the mA jack's marking is {{ board.markings.ma_jack }}, so the mA jack is the right one. Use the 10A jack for a larger current, and only if its marking allows it.

{% if board.inside is defined %}
### In the instrument

The two current jacks each have a fuse in series with them: the fuse printed {{ board.inside.fuses.ma_jack.marking }} for the mA jack, and the fuse printed {{ board.inside.fuses.a_jack.marking }} for the 10A jack. {% if board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true %}Which jack each fuse serves we read on the board ({{ board.inside.measured.current_paths_how }}): each jack's tab is joined to a clip of its fuse ({{ ref("faults/board-path", "The current path at the jack end") }}).{% else %}We traced which fuse serves which jack on photographs, and did not test it with a meter ({{ ref("inside/traced", "What can be followed on the photographs") }}).{% endif %} {{ ref("parts/fuse", "The fuse") }} says what a fuse does and how it is rated.
{% endif +%}

**Read more.** {{ book() }}.
