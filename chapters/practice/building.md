{#! sources: circuits/circuits.yml (symbols); circuits/parts.yml (breadboard, wires, battery); tools/circuits.py (draw_symbols, tap); this manual: practice/parts, dmm-first/continuity, dmm-functions/continuity-diode, tour/jacks, safety/battery, safety/usb-not-isolated, computer/usb-modes, practice/divider !#}
A circuit here is a few parts pushed into a breadboard and joined with wires. The breadboard does most of the
joining, so before you build anything you need to know which of its holes share a connection. This section
explains the breadboard, how to read a drawing, and where the ground and the generator's lead go.

**What it teaches.** Which holes of a breadboard are joined, how to find out for yourself, and how to read the
drawings of every circuit in this chapter.

{{ circuit("symbols", "The symbols used in every circuit drawing. A dot is a joint. An open circle is a place for a probe. The battery's red wire goes to +9 V, and its black wire goes to ground.") }}

### What you need

- A breadboard and jumper wires, as in {{ ref("practice/parts", "What to buy") }}.
- A 9 V battery with its clip. Its two bare wire ends go into the breadboard.
- The multimeter with its test leads, and the instrument with its two probes.
- For the circuits that use the generator: the generator's lead, with its signal wire and its ground wire.

### Find which holes are joined

Most holes on a breadboard are joined in short runs, and the long rows at the edges carry the supply and the
ground. The pattern is not the same on every board, and a split rail or a gap in the wrong place spoils a circuit.
So test your own board before you trust it.

1. Turn the multimeter to the continuity function, as in {{ ref("dmm-first/continuity", "Find a broken wire") }}.
   Its beep means that the two leads are joined.
2. Touch the leads to two holes in the same short run, then to two holes on either side of the centre gap, and
   then to two holes in the same long rail. Write down which pairs beep and which do not.
3. Check each long rail along its length. Some boards split a rail in the middle. If yours does, a circuit that
   uses both halves needs a wire across the split.

Keep the list you wrote. Every circuit assumes the pattern you found, and the drawings show the joints as dots.

### Read the drawing

- **A dot** is a joint. Wires and parts that meet at a dot are connected.
- **An open circle** is a place for a probe or a meter lead. Each one is labelled with its name, such as CH1, CH2
  or GEN, and the probe or lead for that name goes there.
- **+9 V** is the battery's red wire. A breadboard has no row marked +9 V. Use one of its long rails at the edge,
  usually the one marked + or red, and treat that rail as +9 V. Every point the drawing marks +9 V goes to it.
- **The ground symbol** is the battery's black wire. All the ground connections of a drawing go to one row, the ground row.
- **Every part** has its name beside it, such as R1 or C1. The same name is in the parts list of the circuit, so you can
  match each part on the drawing with the part in your hand.

### Where the ground goes

Every ground in these circuits is one connection. The battery's black wire, the generator's ground wire, both ground
clips of the probes and the meter's black lead, when the drawing says so, all go to the ground row. Connect the ground
row before anything else, and check it with the continuity function.

### The generator's lead

Circuits that use the generator use its lead: its signal wire and its ground wire. Connect the signal wire where the
drawing shows GEN. Connect the ground wire to the ground row. Connect nothing else to the generator's output, ever.

### Stay safe while you build

- Use only the 9 V battery or the instrument's own generator. No circuit here needs mains, and nothing from a wall
  socket belongs on a breadboard. See {{ ref("safety/battery", "Battery and charging") }}.
- The instrument's USB port is not isolated from its measurement inputs. Before you connect a computer, read
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} and {{ ref("computer/usb-modes", "USB modes") }}.
- Disconnect the battery before you change a part, and connect it last. Its red wire goes to the rail you use for
  +9 V, and its black wire to the ground row.
- Some parts have a side that matters. An electrolytic capacitor and an LED do not work, and can be damaged, if they
  are the wrong way round.

### Build it

1. Check the holes you will use, as in the section above.
2. Put in the parts as the drawing shows. Push each leg all the way in. A leg that is only half in can look connected
   and is not.
3. Put the wires in, one at a time, and check each against the drawing.
4. Join the ground row. Put the generator's ground wire and the probes' ground clips on it.
5. Connect the battery last. Then measure the +9 V rail with the multimeter on DC volts. A battery is rarely exactly
   9 V, so the reading is close to nine volts, not equal to it.

### When it goes wrong

- **Nothing happens, though every part is in.** The holes are not joined the way the drawing assumes. Test them again
  with the continuity function.
- **The trace jumps, or looks noisy.** A ground clip is not on the ground row. Move it, and check again.
- **A part is warm.** Disconnect the battery at once. Check that the battery is the right way round and that every
  polarised part is turned as the drawing shows.
- **The reading is far from nine volts.** The battery is flat, or its clip is not pressed onto its wire ends.

::: {.callout .try}
Draw the joined holes of your breadboard on paper, with the short runs, the centre gap and the rails marked.
Then build {{ ref("practice/divider", "A voltage divider") }} from the drawing and check each joint against your drawing.
:::

This section has no circuit, so it has no book citation. The circuits that follow cite the book where it teaches
each one.
