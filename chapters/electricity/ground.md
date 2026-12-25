{#! sources: physics: the reference point of a voltage (the common point), and the earth of a building as its protective connection; this manual: electricity/voltage ("The common point"), safety/mains (ground, earth and live), safety/usb-not-isolated (the rule for the USB port, its box and "What to do"), electricity/drawings (the ground symbol), dmm-functions/dc-voltage (the box on ground), scope-first/first-signal (the generator's ground terminal); practice/divider (the build, its ground row C and its middle point, read as data via circuits["divider"].facts); R12 of DECISIONS.md (one common point, every clip on it); board:inside.measured (our readings of one ZT-706S, 2026-12-09, with the continuity_how and the ground hole) and the photograph board-ground !#}
{% set c = circuits["divider"].facts %}
A circuit's common point is the point that its voltages are counted from. Every voltage reading starts there, so every ground clip and the generator's ground belong on it. The word ground names this point in a drawing and on the instrument, and it is not the same as earth.

### The common point

{{ ref("electricity/voltage", "Voltage: a difference between two points") }} explains why a voltage needs a reference. In a circuit one point is chosen for it, and the black lead of the meter stays there. The same point is the reference of the oscilloscope's probes: each probe's ground clip is connected to it, and the clips of the two probes are joined inside the instrument.

In a drawing, the common point is the ground symbol, the short horizontal lines stacked under one another. A ground symbol drawn in two places in the same circuit is one point, and the drawing joins the two places by a wire, as {{ ref("electricity/drawings", "How a circuit drawing is read") }} explains.

### One point for every ground clip

Every ground clip of the instrument goes to that one point. A probe's hook and the generator's signal lead do not: each has its own point in the drawing. Two ground clips on two different points of a circuit make a connection between them through the instrument. The clips are joined inside the instrument, so the two points then share a path, and a short between two points of a powered circuit can damage the circuit and the instrument. The rule for this is in {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}, and the words "ground" and "earth" in {{ ref("safety/mains", "Mains electricity") }}.

### Earth is not ground

Earth is the protective wire of a building's mains wiring. It is there so that a fault does not leave a metal case live. It is not the common point of a circuit, and a circuit on a battery has no earth at all. The two must not be taken for one another, and the manual never measures mains equipment.

### In the instrument

{% if board.inside is defined %}
We have taken one set of readings on the open case of one ZT-706S, board {{ board.inside.board.revision }}, with the cell out. Each was tried three times: {{ board.inside.measured.continuity_how }}. A second meter's beeper was taken from the spring of the cell holder, which is the cell's minus. It {% if board.inside.measured.spring_to_scope_ground %}beeped{% else %}did not beep{% endif %} to the ground of the oscilloscope's sockets, {% if board.inside.measured.spring_to_shield %}beeped{% else %}did not beep{% endif %} to the metal shield, {% if board.inside.measured.spring_to_generator_ground %}beeped{% else %}did not beep{% endif %} to the generator's ground terminal, and {% if board.inside.measured.spring_to_com_tab %}beeped{% else %}did not beep{% endif %} to the COM jack's own tab. The metal shell of the USB socket {% if board.inside.measured.usb_shell_to_generator_ground %}beeped{% else %}did not beep{% endif %} to the generator's ground.

Of the four holes below the box of pads, the hole number {{ board.inside.measured.ground_hole }} from the top beeped to the same spring.

{{ photo("board-ground", "The battery side of one ZT-706S, with the points of the readings marked by number. Our photograph, not a drawing. Board " ~ board.inside.board.revision ~ ".") }}

A beep means the resistance between the two tips is below that meter's threshold. No beep means it is above that threshold. Neither says that two points are separate from each other. Every input is part of one instrument, and the rule of the previous section applies to every reading here. A reader who wants to repeat our readings uses a second meter on an instrument that is switched off, with the cell out, as we did.
{% else %}
Our readings of the ground points were taken on one ZT-706S, and this edition does not give them for the ZT-703S.
{% endif +%}

### Measure it

You need the meter, the battery and the parts of {{ ref("practice/divider", "A voltage divider") }}. Its row C is the ground row: the battery's black wire and the free leg of R2 both go into it.

1. Build the divider as that section says, with the battery's black wire in one hole of row C, hole A. Add a jumper wire from a free hole of row C beside hole A, hole A2, to a second hole of row C at the far end of the strip, hole B. The battery's minus now reaches the ground row at two places along it. Connect the battery last, as that section says.
2. Plug the black lead into COM and the red lead into VΩHz. Select DC volts, and check the three things: {{ says("DC") }} at the top left, {{ says("V") }} beside the number, and {{ says("COM+V") }} in the hint, as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the black lead to hole A and the red lead to hole B. Read the voltage: it is close to 0 V. Lift both leads.
3. Touch the black lead to hole A, and the red lead to the battery's plus, where its red wire meets R1. Read it, and lift the red lead only: the black lead stays in hole A. Then touch the red lead to the middle point, row B. With the battery at its rated voltage it reads close to {{ c.out }}, as in {{ ref("practice/divider", "A voltage divider") }}. Read it, and lift both leads.
4. Move the black lead to hole B. Repeat step 3 from hole B: the battery's plus, then the middle point. Lift both leads after each pair of readings.
5. Check: from hole A and from hole B the battery's plus reads the same, and the middle point reads the same, each within the meter's accuracy. The reading between holes A and B was close to 0 V. For these readings that is one point, wherever on the ground row the black lead sits; drops measured along a path, as in {{ ref("dmm-functions/across", "Across two points") }}, are a different question.

**Read more.** {{ book() }}.
