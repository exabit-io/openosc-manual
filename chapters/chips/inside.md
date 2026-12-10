{#! sources: physics: a chip is a single slice of silicon in which transistors, resistors and small capacitors are formed, joined by thin wires to the leads of a frame and enclosed in a package (the general construction of an integrated circuit; no published figure is copied); datasheet:Texas Instruments, "NE555 and family" (NA555, NE555, SA555, SE555), SLFS022K, revised March 2026, p10 (the functional block diagram: the blocks it names are a resistor divider, trigger logic, threshold logic, a latch and an output drive stage), p3 (the pin functions: TRIG, THRES, RESET and CONT are inputs; OUT and DISCH are outputs), printed through ex("ds-ne555") from course/datasheets.yml; circuits/parts.yml (u-timer); dmm-functions/continuity-diode (the diode test); this manual: chips/pins (the lead numbers) !#}
{% set n = ex("ds-ne555") %}
A chip is many small parts made in one piece of silicon, and the package is what a reader sees of it. Inside the package there is a die: a small square of silicon in which the transistors, the resistors and the small capacitors are formed. Fine bond wires join pads on the die to the leads of a frame, and the package encloses all of it.

{{ figure("chip-cutaway", "A chip's case drawn cut open: the die in the middle, the bond wires to the leads on both sides. Drawn, not to scale.") }}

### What a data sheet shows inside

A data sheet can show what is inside a chip as a block drawing. A block drawing has boxes and lines: each box is a group of parts that does one job, and each line is a signal that passes between boxes. A box is not a single part, and a line is not a wire on the die.

The NE555's block drawing, on page {{ n.block_page }} of its data sheet, names these groups: {{ n.block }}. The resistor divider sets the two voltages the timer compares against, and the latch holds the state of the output. The drawing shows the groups and how they connect. It does not show the transistors inside them, and it does not show the bond wires. Our figure above is drawn from that description, not from the maker's drawing.

### The pins of a chip

The pins of a chip tell a reader what the groups inside it do. On the NE555 the pin functions table, on page {{ n.pins_page }}, puts the inputs at the trigger, the threshold, the reset and the control pins, and the outputs at the output and the discharge pin. The pins, as its pin table gives them: {{ n.pins }}.

The data sheet gives the supply of the NE555 as {{ n.vcc_rec }} (page {{ n.vcc_rec_page }}), and its absolute maximum supply as {{ n.vcc_max }} (page {{ n.vcc_max_page }}). A supply above the recommended range is outside what the maker states for the chip; the absolute maximum is where damage starts, not a range to work in. The same page gives the absolute maximum for the input pins CONT, RESET, THRES and TRIG as {{ n.vi_max }} (VCC, pin 8). An input held above the supply is beyond that rating.

### Measure it

Nothing inside the chip can be measured with this instrument. The diode test can show only what lies between two of its leads, and the reader can take that reading from outside. Some chips protect an input with a diode to the supply or to ground; whether the NE555's pins do, its data sheet does not say.

You need the NE555 from the kit, a breadboard and the meter. Take the chip out of any circuit, with nothing else on the breadboard, and with the battery disconnected. Every reading is taken with nothing connected to the chip except the two test leads, so the only things the test can show are what is inside the chip between those two leads.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Press {{ key("F2") }} until the top left shows the diode symbol, as in {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}, and check the three things: the symbol, the unit, and the hint, which reads {{ says("COM+V") }}.
2. Touch the black lead to the row of lead 1 (GND) first, then the red lead to the row of lead 2 (TRIG). Read the display. Lift both leads.
3. Reverse the leads: the black lead to lead 2 first, then the red lead to lead 1. Read the display. Lift both leads.
4. Repeat steps 2 and 3 with lead 8 (VCC) in place of lead 1.
5. Check: a diode shows a voltage in one direction and an open reading in the other. If both directions read open, this test shows no diode between those two leads; a poor contact, or a test voltage too low to pass a diode's forward voltage, gives the same reading, as {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }} explains. A number both ways does not match one diode. Check the contacts, write the readings down, and we cannot say more from the sheet.

What to expect: a diode on a pin would show one voltage drop in one direction and an open reading in the other. Whether the NE555's input pins have such a diode, and to which lead, is what this test asks. We have not measured it: this section does not report a reading of ours.

**Read more.** {{ book() }}.
