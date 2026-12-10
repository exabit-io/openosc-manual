{#! sources: physics: nodal analysis (Kirchhoff's current law at each unknown node, each current written with Ohm's law, solved as simultaneous equations); this manual: analysis/kirchhoff, electricity/resistance ("The voltage across one part", Ohm's law), electricity/voltage (the common point), electricity/drawings (nodes), reference/specifications; course/examples.yml (ladder-two-node: to be added by the course lead, see the note); figure ladder-two-node !#}
{% set L = ex("ladder-two-node") %}
Kirchhoff's two laws and Ohm's law are enough to work out any circuit of sources and resistors. This section turns them into one method that always works, and works one circuit through in full.

### The method

1. **Name the nodes.** Draw the circuit. Every point where wires meet is a node, and every wire with no part in it is the same node. Give each a letter ({{ ref("electricity/drawings", "How a circuit drawing is read") }}).
2. **Choose ground.** Pick one node as 0 V, usually the battery's minus ({{ ref("electricity/voltage", "Voltage: a difference between two points") }}). Every voltage is counted from it.
3. **Mark what is known.** A node joined straight to the battery's plus is at the battery's voltage. The other nodes are the unknowns.
4. **Write the first law at each unknown node.** The currents flowing out of the node add up to the currents flowing in. Each current through a resistor is the voltage at its near end minus the voltage at its far end, divided by its resistance.
5. **Solve.** Two unknowns give two equations, three give three.
6. **Check.** Put the answer back into the law at a node, or measure one voltage.

### One circuit, worked

{{ figure("ladder-two-node", "A battery, with resistor R1 from its plus to node A. From A, R2 to ground and R3 to node B. From B, R4 to ground. The nodes and ground are named.") }}

The battery of {{ L.volts }} feeds node A through R1 of {{ L.r1 }}. From A, R2 of {{ L.r2 }} goes to ground, and R3 of {{ L.r3 }} goes to node B, from which R4 of {{ L.r4 }} goes to ground. The battery fixes the top at {{ L.volts }}, ground is 0 V, and the unknowns are $V_A$ and $V_B$.

**Node B.** The current that arrives through R3 leaves through R4:

$$\frac{V_A - V_B}{R_3} = \frac{V_B}{R_4}$$

Solved for $V_B$, that is

$$V_B = V_A \cdot \frac{R_4}{R_3 + R_4}$$

The two resistors R3 and R4 divide $V_A$.

**Node A.** The current in through R1 leaves through R2 and through R3 and R4 together:

$$\frac{V_S - V_A}{R_1} = \frac{V_A}{R_2} + \frac{V_A}{R_3 + R_4}$$

where $V_S$ is the battery's voltage.

**Solve.** Gather $V_A$ on one side:

$$V_A = \frac{V_S}{1 + \frac{R_1}{R_2} + \frac{R_1}{R_3 + R_4}}$$

The numbers give $V_A = {{ L.v_a | tex }}$ and, from node B, $V_B = {{ L.v_b | tex }}$. The currents follow: {{ L.i1 }} through R1, which splits into {{ L.i2 }} through R2 and {{ L.i3 }} through R3 and R4. The two add up to the first.

### Measure it

You need the test leads, the 9 V battery with its clip, four resistors, of {{ L.r1 }}, {{ L.r2 }}, {{ L.r3 }} and {{ L.r4 }}, and a breadboard.

1. Build the circuit of the figure, and clip the battery on last.
2. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Put the black lead on ground, then the red lead on node A, and read $V_A$. Lift both leads, and read $V_B$ the same way. Read the battery too.
3. Work out the three currents from the readings, each as the voltage across a known resistor divided by it, with no wire opened: R1 from the battery's voltage minus $V_A$, R2 from $V_A$, and R3 and R4 from $V_A$ divided by their sum.

**Check.** $V_A$ and $V_B$ agree with the working, within the accuracy of the readings and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}), and the current into node A from step 3 equals the two currents out of it added together.

### In the instrument

{% if board.inside is defined %}We have not worked a circuit of the board's own out: that needs the parts between the points and their values, and our readings so far are only along the current paths ({{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}).{% else %}We have not examined the board of a ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
