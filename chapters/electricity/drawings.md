{#! sources: circuits/circuits.yml (symbols); tools/circuits.py (draw_symbols). Moved from practice/building (job 9); to be grown by the course senior. !#}
A circuit drawing shows how the parts of a circuit are joined. The drawings in this manual use the symbols below.

{{ circuit("symbols", "The symbols used in every circuit drawing. A dot is a joint. An open circle is a place to connect something, named beside it. The battery's long line is its plus end, marked +. Its red wire goes to +9 V, and its black wire goes to ground.") }}

- **A dot** is a joint. Wires and parts that meet at a dot are connected.
- **An open circle** is a place to connect something: a probe, the generator's signal, a meter lead, the ground clips or
  the power bank. Each is named beside it, and the lead or clip with that name goes there.
- **The battery** is drawn with its long line as plus, and the legend marks the two ends + and −. Drawings, and this
  manual, speak of current going round the circuit from plus to minus: that is the convention, while the electrons
  themselves move from minus to plus. Neither changes which terminal is which, or how a part is connected.
  The battery's red wire goes to +9 V. A breadboard has no row marked +9 V, so use one of its long rails at the edge,
  usually the one marked + or red, and treat that rail as +9 V. Use the same rail every time, and check it against the
  drawing before the red wire goes in. The battery's black wire goes to the ground symbol.
- **Every ground symbol** is the ground row. The open circle labelled "ground clip" or "ground clips" shows where the
  clips go on that row. In the generator circuits it is labelled "ground clips, GEN ground".
- **Every part** has its name beside it, such as R1 or C1. The same name is in the parts list of the circuit.
