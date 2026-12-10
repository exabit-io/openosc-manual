{#! sources: datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018, p322 (the input low and high levels, as shares of the supply), p323 (the output low and high levels, at 20 mA), read through course/datasheets.yml (ds-atmega328p); circuits/sketches/levels (compiled on a computer only, not run on a board); this manual: chips/inputs-outputs (what a pin does as an input and as an output), chips/datasheet (how a sheet's figures are read), scope-controls/vertical, scope-controls/horizontal, scope-measure/cursors, dmm-functions/dc-voltage, practice/sketches (loading a sketch), bench/kit; book citations are printed by book() from the manual's data !#}
{% set a = ex("ds-atmega328p") %}
{% set low = ex("levels-vil") %}
{% set high = ex("q-vih") %}
{% set hold = ex("levels-hold") %}
{% set toggle = ex("levels-toggle") %}
A digital pin is either high or low. Those two words stand for two bands of voltage. A part reads any voltage above one
limit as high, and any voltage below another limit as low. Between the two limits is no man's land: the part may read it
either way, so a design keeps its signals out of that gap. The limits belong to the part, and the sheet of the
ATmega328P, the processor on the Arduino board, gives them as shares of the supply ({{ a.document }}).

The chapter on chips already says what a pin does as an input and as an output ({{ ref("chips/inputs-outputs", "An input reads a level") }}).
Here the levels become numbers: the limits of the sheet at the supply we have, and a reading of the board's own pin against them.

### The two limits, and the gap

The sheet ensures that an input at {{ a.vil }} reads low, for {{ a.vil_condition }} (page {{ a.vil_page }}). It ensures that
an input at {{ a.vih }} reads high, on the same supply (page {{ a.vih_page }}). On the board's supply of {{ low.supply }}, the
low limit is {{ low.level }} and the high limit is {{ high.level }}. Between those two, the chip may read either way.

The gap is what a digital design counts on. A signal that stays out of it is read the same way every time, whatever the
noise on its wire. The sheet's figures are the least the chip ensures, so a pin held at the supply, and a pin held at
ground, are each read as the sheet promises.

{{ figure("levels-bands", "The two limits and the gap on one scale, from zero to the supply. Below the low limit a pin reads low; above the high limit it reads high; between the two the chip may read either way.") }}

### The levels it gives out

The same chip's outputs have their own figures. The low is {{ a.vol }}, and the high is {{ a.voh }}, both at the sheet's
condition of {{ a.vol_condition }} (page {{ a.vol_page }}). They are the worst the sheet allows at that current. A pin that gives out little current sits nearer the rails, and the sheet does not say how
much nearer, so nothing here works an output level out of them. The measurement below reads the levels this board shows.

### Measure it

The sketch `levels` holds D7 high for {{ hold.time }}, then low for as long, then changes it every {{ toggle.time }} for as
long as the board has power. It prints nothing. We compiled it on a computer; nobody has loaded it onto a board yet, so
what follows is what the sheet leads us to expect, not what we saw.

{{ sketch("levels") }}

You need the board with its USB cable, a USB power bank, the test leads, the probe, and a computer for loading
({{ ref("bench/kit", "What to buy") }}).

1. Load `levels` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the board
   from the computer, and plug it into the power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
2. Read the supply first. Select DC volts on the meter, check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}, as in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. Touch the black lead to GND, then the red lead to the 5V pin. Write
   the reading down, and lift the leads.
3. Connect the probe to D7 and its ground clip to GND. Turn channel 1 on, with DC coupling, at 1 V per division, as in
   {{ ref("scope-controls/vertical", "Vertical") }}. Set the time per division to 1 s, as in
   {{ ref("scope-controls/horizontal", "Horizontal") }}, so that the high level and the low after it fit on the screen.
4. Read the high level with the cursors: put one voltage cursor on the flat top while the pin is held high, and read the
   voltage ({{ ref("scope-measure/cursors", "Cursors") }}). Read the low level the same way, on the flat bottom that follows.
5. Read the same two levels with the meter: the black lead on GND, the red lead on D7, on DC volts. Read the high while it
   is held, and the low after it, in the same windows as the cursors. Write both readings down, and lift the leads.
6. Let the pin toggle for a few seconds, then unplug the power bank.

**Check.** The cursor and the meter read the same two levels, within the meter's last digit. Both levels lie inside the
sheet's output figures: the low is at most {{ a.vol }}, and the high is at least {{ a.voh }}. Those figures are for 20 mA,
and this pin gives out almost none, so the readings should sit well inside them. A reading on the wrong side of either
figure is a fault to look for in the wiring first. The high reading is also above {{ high.level }}, the input limit, so
the chip reads it as high.

### In the instrument

{% if board.inside is defined %}The instrument's keys are read by its processor, and {{ ref("inside/blocks", "How the firmware connects the processor to each block") }} names the links from the processor to each block. The sheet of that processor gives no figure for the levels of its pins, so we work none for the instrument here.{% else %}We have not examined the board of the ZT-703S, so we do not say where its levels are read.{% endif %}

**Read more.** {{ book() }}.
