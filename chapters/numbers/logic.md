{#! sources: datasheet:Texas Instruments, SNx4HC00 Quadruple 2-Input NAND Gates (SN74HC00, SN54HC00), SCLS181H, December 1982, revised August 2021: p3 (the pins), p4 (the recommended supplies and the input levels, which the sheet gives at 2 V, 4.5 V and 6 V), p9 (unused inputs), p10 (the function table), read through course/datasheets.yml (ds-hc00); circuits/sketches/logic_inputs (compiled on a computer only, not run on a board); this manual: numbers/levels (the levels as numbers), chips/inputs-outputs, scope-decode/i2c-spi (the instrument's SPI decoder, which reads one data line); the instrument's I2C decoder, from the firmware's include/openosc/decode/protocols/i2c.hpp (START, repeated START and STOP are SDA edges while SCL is high; a bit is SDA at the rising SCL edge), scope-trigger/edge, scope-measure/cursors, scope-controls/vertical, scope-controls/horizontal, dmm-functions/dc-voltage, practice/sketches, parts/potentiometer, bench/breadboard; book citations are printed by book() from the manual's data !#}
{% set h = ex("ds-hc00") %}
{% set row = ex("logic-row") %}
{% set supply = ex("levels-vil") %}
A gate decides from its inputs. Each input is high or low, and the gate's output is high or low by a rule that depends
only on those levels. The three rules that are named most often are said here in words. **AND**: the output is high only
when every input is high. **OR**: the output is high when any input is high. **NOT**: the output is the opposite of its one
input. A **NAND** is an AND whose output is turned over: its output is low only when every input is high.

The gate we build is one of the four two-input NAND gates in a 74HC00, a chip new to the kit. Its maker's sheet gives its
pins, its function table and its levels ({{ h.document }}). No other gate is built from it, and none from loose parts.

{{ figure("nand-gate", "One gate of the 74HC00 with its symbol, the chip's fourteen pins with gate 1 in blue, and the gate's table. The table is the sheet's function table on page 10.") }}

### The pins, and the levels at our supply

The sheet's pin table is {{ h.pins }} (page {{ h.pins_page }}). Gate 1 takes pins 1 and 2 and gives its output on pin 3. The
chip's power is on pin 14 (VCC) and pin 7 (GND). The sheet recommends a supply of {{ h.vcc_rec }} (page {{ h.vcc_rec_page }}).

The sheet gives its input levels at 2 V, 4.5 V and 6 V only (page {{ h.level_supplies_page }}): {{ h.level_supplies }}. It gives
no row at 5 V, so we work no 5 V figure. At 4.5 V the low input is {{ h.vil_4v5 }}, and the high input is {{ h.vih_4v5 }}. At
6 V the low input is {{ h.vil_6v }}, and the high input is {{ h.vih_6v }} (page {{ h.vil_6v_page }}). Our supply, {{ supply.supply }}, lies between
those two rows.

The sheet asks that no input be left open: {{ h.unused_inputs }} (page {{ h.unused_inputs_page }}). So the inputs of the three
gates we do not use are tied to ground.

### Measure it

The sketch `logic_inputs` drives D6 and D7 through the four rows of the table, one row at a time, holding each for
{{ row.time }}. It prints nothing. We compiled it on a computer; nobody has loaded it onto a board yet, so what follows is
what the sheet leads us to expect, not what we saw.

{{ sketch("logic_inputs") }}

You need the board with its USB cable, a USB power bank, a 74HC00, a potentiometer, a breadboard, jumper wires, the probe,
the meter, and a computer for loading ({{ ref("bench/breadboard", "The breadboard") }}).

1. Load `logic_inputs` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the
   board from the computer, and plug it into the power bank.
2. Push the 74HC00 across the middle of the breadboard, so that its pins sit in different rows. Join pin 14 to the board's
   5V pin and pin 7 to GND. Join the inputs of the other three gates (pins 4, 5, 9, 10, 12 and 13) to GND.
3. Join D6 to pin 1, and D7 to pin 2. Pin 3 is the output.
4. Clip the channel 1 probe to pin 1, and the channel 2 probe to pin 3. Clip both ground clips to GND. Turn both channels on,
   on DC coupling, at 1 V per division, as in {{ ref("scope-controls/vertical", "Vertical") }}. Set the time per division to
   1 s, as in {{ ref("scope-controls/horizontal", "Horizontal") }}, so that one row fills about one division.
5. Read input B with the meter, on DC volts: the black lead on GND, the red lead on pin 2. Then, row by row, read the two
   levels on the scope with the cursors, one voltage cursor in the middle of each row ({{ ref("scope-measure/cursors", "Cursors") }}).
   Write each row as a line of H and L for pins 1, 2 and 3.
6. Lift the jumpers from D6 and D7, and unplug the power bank. Join pin 1 to the 5V pin, so that input A is held high.
   Join the two ends of the potentiometer to the 5V pin and to GND, and its middle pin to pin 2. Plug the power bank in
   again. Turn the potentiometer slowly from one end to the other, and watch the output on channel 2. Stop at the point
   where the output changes, and read the voltage at pin 2 with the meter.

**Check.** Each row of your table matches the sheet's table: the output is low only in the row where both inputs are high.
The sheet gives no row at {{ supply.supply }}, so what follows is an expectation from its two rows, not a figure at our supply.
Its 6 V row gives the low input as {{ h.vil_6v }}, and its 4.5 V row gives the high input as {{ h.vih_4v5 }}. From those two
rows we expect the switching level of step 6 to lie between them, in the gap. If a row is wrong, check the jumpers against
step 3 before anything else.

### In the instrument

Two decisions the instrument makes are made from levels, and a reader sees both on the screen. The trigger starts a
capture when the signal crosses a level you set, on the edge you choose ({{ ref("scope-trigger/edge", "The edge trigger") }}).
The I2C decoder decides from two lines: a start, a repeated start or a stop is a change of the data line while the clock is
high, and each bit is the data line at the clock's rising edge ({{ ref("scope-decode/i2c-spi", "Worked example 1: an I2C sensor") }}
shows it on a sensor). The SPI decoder reads one data line and does not use the chip-select wire, so it cannot tell a
selected chip from one that is not selected.

**Read more.** {{ book() }}.
