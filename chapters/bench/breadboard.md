{#! sources: circuits/parts.yml (breadboard, wires); this manual: dmm-first/continuity. Moved from practice/building (job 9). !#}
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

Every circuit in this part is built on a breadboard, as {{ ref("practice/building", "How to build a circuit") }} describes.

**Read more.** {{ book() }}
