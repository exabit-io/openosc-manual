{#! sources: circuits/parts.yml (breadboard, wires, clip-leads); this manual: dmm-first/continuity, bench/kit. Moved from practice/building (job 9). !#}
A breadboard is a board of holes with springs inside that hold a wire or a part's leg and join it to its neighbours. It lets you build a circuit without soldering, and take it apart again.

{{ figure("breadboard-holes", "Which holes of a breadboard are usually joined inside it. Test your own board: the pattern is not the same on every one.") }}

### Find which holes are joined

{{ place("holes") }}Most holes on a breadboard are joined in short runs, and the long rows at the edges carry the supply and the ground.
The pattern is not the same on every board, and a split rail or a gap in the wrong place spoils a circuit. So test your
own board before you trust it.

1. With nothing in the breadboard, turn the multimeter to the continuity function, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}. It beeps when the resistance between the leads is below
   its threshold: here, that the two holes are joined.
2. Touch the leads to two holes in the same short run, then to two holes on either side of the centre gap, and then
   to two holes in the same long rail. Write down which pairs beep and which do not.
3. Check each long rail along its length. Some boards split a rail in the middle. If yours does, a circuit that uses
   both halves needs a wire across the split.

Keep the list you wrote. Every circuit assumes the pattern you found, and the drawings show the joints as dots.

### Hold the meter's tips with clip leads

{{ place("clip-leads") }}Many steps need the meter's two leads on two rows while your hands do something else: press a
button, turn a knob, cover a part, connect the battery. Two clip leads from the kit hold them
({{ ref("bench/kit", "What to buy") }}).

{{ figure("clip-lead-tip", "A clip lead holding a test lead's tip on a row: a short jumper wire stands in the row, one clip of the clip lead grips the jumper wire's free end, the other grips the test lead's tip. Beside it, the way without clip leads: the bare end of a jumper wire wound round the tip.") }}

1. Push a short jumper wire into the row, so that its other end stands up free.
2. Clip one end of a clip lead on the free end of the jumper wire, and the other end on the tip of the test lead.
3. Do the same for the other test lead in its own row. Check that neither clip touches the other clip or any other wire.

A clip lead's own colour does not matter. When a step says "clip the black lead on row C", it means a jumper wire in
row C and a clip lead from it to the tip of the black test lead; "the red lead" is the same with the red test lead. The
black lead goes on first, as in every measurement here. Without clip leads, wind the bare end of a jumper wire tightly
round the tip, a few turns, and push its other end into the row.

Every circuit in this part is built on a breadboard, as {{ ref("practice/building", "How to build a circuit") }} describes.

**Read more.** {{ book() }}.
