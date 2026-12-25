{#! sources: physics: Kirchhoff's current law (the currents into a joint equal the currents out: charge is neither lost nor piled up) and voltage law (round any loop the voltages add up to zero: the energy a source gives is the energy the parts use); this manual: electricity/resistance ("The voltage across one part", Ohm's law), electricity/drawings (joint, node), practice/divider, electricity/short-open, reference/specifications ("Reading an accuracy figure"); board:inside.measured (ma_tab_to_fuse_clip_ohms, ma_fuse_to_com_ohms, leads_shorted_ohms: read once, a second meter, cell out), board:inside.fuses.ma_jack.resistance_seen; course/examples.yml (series-1k-10k, joint-3); figures kcl-joint and kvl-loop !#}
{% set s = ex("series-1k-10k") %}
{% set j = ex("joint-3") %}
Two laws, found by Gustav Kirchhoff, say what a circuit of sources and resistors must do. One is about currents at a joint, the other about voltages round a loop. Between them and Ohm's law, they decide every voltage and current in such a circuit.

### The first law: at a joint

A **joint** is a point where wires meet ({{ ref("electricity/drawings", "How a circuit drawing is read") }}). Charge neither piles up there nor goes missing, so **the currents flowing into a joint add up to the currents flowing out of it.**

{{ figure("kcl-joint", "A battery through a resistor into a joint, where the current splits between two resistors. The currents are marked.") }}

In the circuit of the figure the battery of {{ j.volts }} drives {{ j.i_in }} through R1 into the joint. The two other resistors share the joint's voltage, {{ j.v_joint }}, so each carries {{ j.i_a }}. Together that is the {{ j.i_in }} that came in.

### The second law: round a loop

Go once round a loop and come back to where you started: the voltage there is the voltage you left. Count a rise, across a battery from minus to plus, as plus, and a drop, across a resistor in the direction of the current, as minus. Then **the total round the loop is zero**: the drops add up to what the source gives.

{{ figure("kvl-loop", "A battery with two resistors in series. The meter is shown across each part in turn: the battery, the first resistor and the second.") }}

Two resistors in series across {{ s.volts }}, {{ s.r1 }} and {{ s.r2 }}, total {{ s.total }}, so {{ s.current }} flows. The drops are {{ s.v1 }} and {{ s.v2 }}. They add up to {{ s.volts }}.

### Measure it

You need the test leads, the 9 V battery, a resistor of {{ s.r1 }} and two of {{ s.r2 }}, and a breadboard. The meter's two leads go across one part at a time, with nothing taken out of the circuit: that is the technique of {{ ref("electricity/resistance", "The voltage across one part") }}.

1. Build the series circuit of "The second law: round a loop", {{ s.r1 }} and one of the {{ s.r2 }}, and connect the battery last.
2. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Read across the battery, then across the first resistor, then across the second. Put the black lead on the minus side of each part first, and lift both leads after each reading. Write the three down. The two resistors should read close to {{ s.v1 }} and {{ s.v2 }}, worked out above; we have not measured them.
3. Disconnect the battery and check the loop reads close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. Push the second {{ s.r2 }} across the first one, so that the circuit is the one of "The first law: at a joint". Connect the battery last.
4. Read the voltage across the {{ s.r1 }}, and across the joint's two resistors (one reading, the same for both). The current into the joint is the first voltage divided by the {{ s.r1 }}. The current in each of the other two is the second voltage divided by {{ s.r2 }}. Worked out, the readings should be close to {{ j.v_r1 }} and {{ j.v_joint }}; we have not measured them.

**Check.** In step 2 the drops across the two resistors add up to the battery's reading. In step 4 the current into the joint equals the two currents out added together. Each holds to within the accuracy of the readings and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}), and the currents were found with no wire opened.

### In the instrument

{% if board.inside is defined %}{% set m = board.inside.measured %}A path through our board is a row of stretches in series, and the second law says the drops along it add up. With the cell out, the same second meter read {{ m.ma_tab_to_fuse_clip_ohms }} from the mA jack's tab to the lower clip of the fuse that stands at the right edge, and {{ m.ma_fuse_to_com_ohms }} from that fuse's upper clip to the COM jack's tab. The fuse between the clips read {{ board.inside.fuses.ma_jack.resistance_seen }}, and the meter's leads {{ m.leads_shorted_ohms }} touched together. A current through that path drops a voltage across each stretch, and the drops add up to the drop between the jack and COM. We read each once, on one ZT-706S.{% else %}We have not examined the board of a ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
