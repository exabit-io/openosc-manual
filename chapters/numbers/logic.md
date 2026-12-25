{#! sources: datasheet:Texas Instruments, SNx4HC00 Quadruple 2-Input NAND Gates (SN74HC00, SN54HC00), SCLS181H, December 1982, revised August 2021: p3 (the pins), p4 (the recommended supplies, the input levels at 2 V, 4.5 V and 6 V, and the input rise and fall time), p9 (unused inputs), p10 (the function table), read through course/datasheets.yml (ds-hc00); circuits/sketches/logic_inputs (compiled on a computer only, not run on a board); this manual: numbers/levels (the levels as numbers), chips/inputs-outputs, scope-decode/i2c-spi (the instrument's decoders), scope-trigger/edge, scope-measure/cursors, scope-controls/vertical, scope-controls/horizontal, dmm-functions/dc-voltage, practice/sketches, parts/potentiometer, bench/breadboard; src:include/openosc/decode/protocols/i2c.hpp (START, repeated START and STOP are SDA edges while SCL is high; a bit is SDA at the rising SCL edge) and src:include/openosc/decode/protocols/spi.hpp (no chip-select wire: a word's start is known after a pause in the clock, or from a start set by hand); book citations are printed by book() from the manual's data !#}
{% set h = ex("ds-hc00") %}
{% set row = ex("logic-row") %}
{% set supply = ex("levels-vil") %}
A gate decides from its inputs, each high or low, by a rule. Three rules are named most often.
**AND**: the output is high only when every input is high. **OR**: the output is high when any input is high. **NOT**: the
output is the opposite of its one input. A **NAND** is an AND with its output turned over: low only when every input is high.

We build one of the four two-input NAND gates in a 74HC00, a chip new to the kit. Its maker's sheet gives its pins, its
function table and its levels ({{ h.document }}). We build no other gate: no AND, OR or NOT from this chip, and none from
loose parts.

{{ figure("nand-gate", "One gate of the 74HC00 with its symbol, the chip's fourteen pins with gate 1 and the power pins in blue, and the gate's table, which is the sheet's function table on page " ~ h.function_page ~ ".") }}

### The pins, and the levels at our supply

The sheet's pin table is {{ h.pins }} (page {{ h.pins_page }}). Gate 1 takes pins 1 and 2 and gives its output on pin 3. The
power is on pin 14 (VCC) and pin 7 (GND). The sheet recommends a supply of {{ h.vcc_rec }} (page {{ h.vcc_rec_page }}).

The sheet gives its input levels at {{ h.level_supplies }} only (page {{ h.level_supplies_page }}). It gives no row at 5 V, so we
work no 5 V figure. At 4.5 V the low input is {{ h.vil_4v5 }}, and the high input is {{ h.vih_4v5 }}. At 6 V the low input is
{{ h.vil_6v }}, and the high input is {{ h.vih_6v }} (page {{ h.vil_6v_page }}). Our supply, {{ supply.supply }}, lies between those two rows.

The sheet asks that no input be left open: {{ h.unused_inputs }} (page {{ h.unused_inputs_page }}). So we tie the unused ones to ground.

### Measure it

The sketch `logic_inputs` drives D6 (input A) and D7 (input B) through the four rows of the table, each held for
{{ row.time }}, and goes round again for as long as the board has power. It prints nothing. We have not loaded it onto a
board, so what follows is what the sheet leads us to expect, not what we saw.

{{ sketch("logic_inputs") }}

You need the board, a USB power bank, a 74HC00, a potentiometer, a breadboard, jumper wires, both oscilloscope probes, the meter, and a
computer for loading ({{ ref("bench/breadboard", "The breadboard") }}).

1. Load `logic_inputs` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the
   board from the computer. Do not plug in the power bank yet.
2. Push the 74HC00 across the breadboard's centre gap. Join pin 14 to the board's 5V pin and pin 7 to GND. Join the inputs of
   the other three gates (pins 4, 5, 9, 10, 12 and 13) to GND.
3. Join D6 to pin 1 and D7 to pin 2. Clip the channel 1 probe to pin 2, the channel 2 probe to pin 3, the output, and both
   ground clips to GND. Check every wire against these steps.
4. Plug the board into the power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). Read the 5V pin
   with the meter on DC volts, the black lead on GND, and write the reading down. Turn both channels on, and set both to DC coupling and
   2 V per division ({{ ref("scope-controls/vertical", "Vertical") }}). Set the time per division to {{ row.time }}
   ({{ ref("scope-controls/horizontal", "Horizontal") }}), so that one row fills one division.
5. Read input A with the meter on DC volts, the black lead on GND and the red lead on pin 1: while it is low, in rows 1 and 2,
   and again while it is high, in rows 3 and 4.
6. Row by row, read pins 2 and 3 on the scope with the cursors, one voltage cursor in the middle of each row
   ({{ ref("scope-measure/cursors", "Cursors") }}). Write each row as H or L for pins 1, 2 and 3: pin 1 from the meter, pins 2
   and 3 from the cursors.
7. Unplug the power bank, then lift the jumpers from D6 and D7. Join pin 1 to the 5V pin, so that input A is held high. Join the
   two ends of the potentiometer to the 5V pin and to GND, and its middle pin to pin 2. Plug the power bank in again.
8. Turn the potentiometer slowly, and watch the output on channel 2. The sheet asks for an input that rises or falls in
   {{ h.tt_4v5 }} (page {{ h.tt_4v5_page }}), at 4.5 V. A hand turning a pot is far slower, so this step breaks that advice on
   purpose: the output may change more than once near the switching level. Stop where the output first changes, read pin 2
   with the meter there, and do not expect a clean edge.

**Check.** Each row of your table matches the sheet's table: the output is low only where both inputs are high.

The switching level of step 8 is an expectation, not a figure at our supply. The overlap of the sheet's two gaps, from the
6 V low input to the 4.5 V high input, is where a level may be read either way at both supplies, so we expect the switching
level there. The sheet guarantees each gap only at its own supply, so a level a little outside the overlap is not a fault of
the chip. If it lies far outside, read the 5V pin and pin 14 with the meter, and compare them with the reading of step 4: if
they differ, look at the power wiring; if they agree, look at the potentiometer.

### In the instrument

The instrument makes two decisions from levels, and a reader sees both on its screen. The trigger starts a capture when the
signal crosses a level you set, on the edge you choose ({{ ref("scope-trigger/edge", "The edge trigger") }}). The I2C decoder
decides from two lines: a start, a repeated start or a stop is a change of the data line while the clock is high, and each
bit is the data line at the clock's rising edge ({{ ref("scope-decode/i2c-spi", "Worked example 1: an I2C sensor") }}). The SPI
decoder reads one data line, and without a chip-select wire it finds a word's start after a pause in the clock, or from a
start the reader sets by hand.

**Read more.** {{ book() }}.
