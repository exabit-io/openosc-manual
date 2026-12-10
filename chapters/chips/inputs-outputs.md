{#! sources: datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018, p322 (input low and high levels, absolute maximum current per pin), p323 (input leakage current, pull-up resistor, output levels), read through course/datasheets.yml (ds-atmega328p); circuits/sketches/pin_pullup (the file, compiled on a computer only, not run on a board); physics: a pull-up or pull-down resistor sets the level of a pin that nothing drives; this manual: practice/serial-i2c (the I2C bus), practice/onewire, practice/relaxation (the unused op-amp), practice/sketches, electricity/resistance (the meter's input), electricity/series-parallel (the probe's input), safety/usb-not-isolated, inside/blocks (the firmware's pin table, which gives no direction); board:probe.input_resistance; course/examples.yml (ds-atmega328p, pullup-state); figure io-kinds !#}
{% set a = ex("ds-atmega328p") %}
{% set t = ex("pullup-state") %}
A chip meets a circuit at its pins. A pin the chip reads is an **input**. A pin the chip sets is an **output**. Some pins can be either, and the program in the chip chooses. The example here is the Arduino board's ATmega328P, with its data sheet beside this section ({{ a.document }}).

### An input reads a level

An input compares its pin's voltage with two limits and calls the result **high** or **low**. The sheet ensures that a pin at {{ a.vil }} reads low, and one at {{ a.vih }} reads high, for {{ a.vil_condition }} (page {{ a.vil_page }}). Between the limits the chip may read either. An input takes almost no current to do this: {{ a.input_current }}, for {{ a.input_current_condition }} (page {{ a.input_current_page }}). A wire to an input therefore carries a voltage and next to no current.

### An output drives a level

An output sets its pin high or low and supplies the current the load needs. It is not a wire to the supply or to ground: under load the pin moves off them. The pin's low level is {{ a.vol }}, for {{ a.vol_condition }}. Its high level is {{ a.voh }}, for {{ a.voh_condition }} (page {{ a.vol_page }}). The current in a pin may not pass {{ a.pin_current_max }} (page {{ a.pin_current_max_page }}).

{{ figure("io-kinds", "Three ways to meet a pin, drawn as switches and resistors: what each does, not how it is built. A push-pull output joins the pin to the supply or to ground. An open-drain output joins it to ground only, and a pull-up resistor raises it to the supply. An input with a pull-down resistor to ground.") }}

A **push-pull** output has two switches inside, one to the supply and one to ground, and closes one at a time. It pulls the pin up and pulls it down. The Arduino's output pins are of this kind: the sheet gives their levels both ways.

An **open-drain** output has the ground switch only. It pulls the pin down. When the switch opens nothing pulls the pin up, so a **pull-up resistor** from the pin to the supply does. Several open-drain outputs can share one wire: any one can pull it low. The devices on an I2C line only pull it low, and a resistor raises it again ({{ ref("practice/serial-i2c", "The I2C bus") }}). In the 1-Wire circuit the resistor holds the data wire at the board's supply until something pulls it low (see {{ ref("practice/onewire", "Build it") }}).

### An input must be held

An input that nothing drives is **floating**. It is neither high nor low: it reads what the stray fields around it set, and it can change from one moment to the next. The steps of {{ ref("practice/relaxation", "Build it") }} join the unused op-amp's pins to a level for the same reason.

A resistor holds it. A **pull-up resistor** joins the input to the supply, and a **pull-down resistor** joins it to ground. With nothing driving, the pin sits at the resistor's level. When something drives the pin, that wins, and the resistor then passes the voltage across it as current: the resistor is large so that this current is small.

Many chips carry the pull-up inside, for the program to switch on. The ATmega328P's is {{ a.pullup }} ({{ a.pullup_condition }}, page {{ a.pullup_page }}). That is a range with no typical figure, so there is no one current to name. `pinMode(2, INPUT_PULLUP)` switches it on for pin D2.

### Measure it

The sketch `pin_pullup` holds D2 as a plain input for {{ t.time }}, then as an input with the chip's pull-up for as long, and repeats. The board's built-in LED is on in the second state, so you can see which one you read. We compiled it on a computer; nobody has loaded it onto a board yet, so what follows is what the data sheet leads us to expect, not what we saw.

{{ sketch("pin_pullup") }}

You need the board with its USB cable, a USB power bank, the test leads, a jumper wire, and a computer for loading ({{ ref("bench/kit", "What to buy") }}).

1. Load `pin_pullup` as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the board from the computer, and plug it into the power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
2. Read the supply first. With both leads lifted, select DC volts, plug the black lead into COM and the red lead into VΩHz, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Touch the black lead to the board's GND pin first, then the red lead to its 5V pin. Write the reading down.
3. Leave the black lead on GND, and move the red lead to D2. Hold it still. Write down the reading with the LED off, then on, over at least two changes.
4. Lift the red lead, and unplug the power bank from the board. Join D2 to GND with a jumper wire (on a Nano in a breadboard, in the rows of those two pins). The sketch never sets D2 as an output, so the wire meets only the chip's pull-up. Plug the power bank in again, put the red lead on D2, and write down both states. Lift both leads.

**Check.** With the LED on and nothing on D2, the reading is close to the supply of step 2. The sheet ensures a high at {{ a.vih }}, so the reading is above that. A little lower, because the meter takes a little current through the pull-up resistor ({{ ref("electricity/resistance", "The voltage across one part") }}). With the jumper, both states read close to 0 V, inside the low the sheet ensures: {{ a.vil }}. The supply reading is the known source for both. With the LED off and nothing on D2, no level can be named: the reading may sit anywhere, drift, or move as you touch the lead. Nothing holds the pin, so its level is not one the chip reads reliably: that is what floating means. If the LED-on reading is no higher than the LED-off one, watch the LED while you read: the two states were mixed up.

### In the instrument

The instrument's processor has pins of both kinds, and its firmware sets each one.{% if board.inside is defined %} {{ ref("inside/blocks", "How the firmware connects the processor to each block") }} names the pins the source sets for each link, and says the source gives no direction for a pin. {% else %} {% endif %}So we cannot say which pin is push-pull, open-drain or pulled, and we have measured none.{% if board.probe is defined %} The probe's input is an input in this sense too. Its leaflet gives {{ board.probe.input_resistance }}, for the two positions of the switch: little current, not none ({{ ref("electricity/series-parallel", "Series and parallel") }}).{% endif +%}

**Read more.** {{ book() }}.
