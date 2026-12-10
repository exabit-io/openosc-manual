{#! sources: circuits/circuits.yml (symbols, and the names of the parts: R, C, L, D, Q, U, SW, BT); tools/circuits.py (draw_symbols); this manual: practice/building (moved text: the battery's long line, the convention for the direction of current, the ground row, the open circles), dmm-first/continuity (the beep and its three checks), electricity/voltage (the common point), safety/mains (ground and earth), bench/breadboard (which holes are joined); board:markings (the names printed beside the jacks); physics: a wire has the same voltage along its length; figures drawing-from-parts and the symbols legend !#}
A **circuit drawing**, also called a schematic, shows how the parts of a circuit are joined. It does not show where they sit, how long the wires are or what the parts look like. Two circuits built quite differently, on a breadboard or on a printed board, have the same drawing if the same things are joined to the same things.

### From the parts to the drawing

{{ figure("drawing-from-parts", "The parts of a loop laid out on a breadboard, and beside it the same loop as a circuit drawing. Each part has its symbol and its name.") }}

The figure shows one loop twice: as the parts on a breadboard, and as a drawing. In the drawing each part is replaced by its **symbol**, a short picture that all drawings share, and each wire by a line. A symbol says what kind of part it is, and nothing about its size or make. Beside it stands the part's name: a letter for its kind and a number, so that R1 and R2 are two different resistors. The drawing may print the part's value beside its name. The manual's drawings use R for a resistor, C for a capacitor, L for a coil, D for a diode or an LED, Q for a transistor, U for a chip, SW for a switch, RV for a potentiometer, A for the small computer board and BT for a battery. The same names are in the parts list under each circuit.

### Lines, dots and crossings

- **A line** is a wire. Its length and its bends mean nothing. Only what it joins means something.
- **A dot** where lines meet is a **joint**: the lines are joined there.
- **Lines that cross with no dot are not joined.**
- **A symbol may be turned or flipped** to keep a drawing tidy. What it joins stays the same. A part with a direction (a
  battery, a diode, a polarised capacitor) is marked: the long line, the stripe, the plus sign.
- Everything joined by lines and dots is one point of the circuit, a **node**. It carries one voltage, whichever end of the wire you touch ({{ ref("electricity/voltage", "Voltage: a difference between two points") }}).

### The supply, the ground and the open circles

**The battery** is drawn with its long line as the plus end, marked +. Drawings, and this manual, speak of current going round the circuit from plus to minus. That is a convention: the electrons themselves move from minus to plus. It changes neither which terminal is which, nor how a part is joined.

**The supply symbol,** a short bar with a voltage beside it, stands for the battery's red wire. **The ground symbol** is the common point of the circuit, where every voltage is counted from. Every ground symbol in a drawing is the same point: one connection. Ground is not earth ({{ ref("safety/mains", "Mains electricity") }}).

**An open circle** is a place to connect something that is not a part: a probe, a meter lead, the generator's signal, a ground clip. Its name stands beside it, and the lead or clip with that name goes there.

### The symbols

{{ circuit("symbols", "The symbols used in every circuit drawing. A dot is a joint. An open circle is a place to connect something, named beside it. The battery's long line is its plus end, marked +. Its red wire goes to +9 V, and its black wire goes to ground.") }}

| Symbol | Part, and where it is explained |
| --- | --- |
| resistor, potentiometer | {{ ref("parts/resistor", "The resistor") }}, {{ ref("parts/potentiometer", "The potentiometer") }} |
| capacitor, with or without a plus side | {{ ref("parts/capacitor", "The capacitor") }} |
| coil | {{ ref("parts/coil", "The coil") }} |
| push button | {{ ref("parts/switch", "Switches and push buttons") }} |
| battery | {{ ref("parts/cell", "Cells and batteries") }} |
| diode, LED, transistor | used in {{ ref("practice/led", "An LED and its resistor") }} and {{ ref("practice/transistor-switch", "A transistor as a switch") }} |

### Follow a drawing on the breadboard

1. Take one part. Find its symbol in the drawing and the part in the kit.
2. From each end of the symbol, follow the line to the next dot, part or open circle.
3. Push the part in so that every leg the drawing joins to the same line shares a run of holes
   ({{ ref("bench/breadboard", "The breadboard") }}); legs the drawing does not join go in separate runs.
4. Tick the joint off, and take the next part.

### Measure it

You need the test leads, the battery's two wires, a resistor and a breadboard. No cell is in the holders, or the block stays off its clip,
and nothing is joined across the gap where the meter will go later.

1. Build the loop of the figure, one part at a time as above, except for that gap. No supply is connected.
2. With both leads lifted, select continuity and check the speaker symbol, {{ says("Ω") }} and {{ says("COM+V") }}. Touch the
   tips together: it beeps ({{ ref("dmm-first/continuity", "Find a broken wire") }}).
3. For every joint of the drawing, touch the black tip and then the red tip to the two holes that the drawing joins: a wire
   end and the leg it meets, or a leg and the end of the battery's wire. Each must beep. Lift the leads between readings.
4. Now touch the tips to two points the drawing does not join: the two sides of the gap. It stays silent and shows
   {{ says("OL") }}.

**Check.** Every joint of the drawing beeps, and the two points the drawing does not join do not. A joint that stays silent
is a leg that is not fully in, or a hole in a run you did not expect.

### In the instrument

The multimeter draws symbols of its own at the top left of its screen: a zigzag for resistance, a speaker for continuity,
a diode, two plates for capacitance. They are the symbols of a drawing, and they tell you which function is selected
({{ ref("dmm-first/which-jack", "Which jack, which function") }}). The names printed beside the jacks, COM and VΩHz, are the
names of open circles: places where a lead goes.

**Read more.** {{ book() }}.
