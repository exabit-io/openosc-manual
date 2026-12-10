{#! sources: datasheet:Texas Instruments, LM2596 SIMPLE SWITCHER Power Converter 150-kHz 3-A Step-Down Voltage Regulator, SNVS124G Rev. G, March 2023 (course/datasheets.yml lm2596: its figures, pages and conditions); the kit's meter and scope references (dmm-functions/current, dmm-first/battery, scope-controls/vertical, scope-measure/readouts); board: markings.ma_jack; no module is in the kit, so every reading is an expectation !#}
{% set lm = ex("ds-lm2596") %}
{% set sdi = ex("step-down-in") %}{% set sdm = ex("step-down-max") %}
{% set sdl = ex("step-down-load") %}{% set sdd = ex("step-down-duty") %}

### A step-down module: set it, then read it

A step-down module is a small board with a converter chip, a coil, a diode, capacitors and a trimmer that sets its output. It is an optional kit part. Its chip is the LM2596, and the figures below are the chip's, from Texas Instruments' data sheet, each with its page. The module's own parts are not in that sheet.

**This subsection is NOT RUN.** We hold no module, so every reading here is an expectation from the chip's data sheet, not a measurement. Until someone measures one, nothing below is a result.

The chip takes {{ lm.supply_range }} (page {{ lm.supply_range_page }}), so the kit's {{ sdi.volts }} battery is inside its range. The chip's output is set by two resistors on the module, by the formula (page {{ lm.formula_page }}):

$$V_{\mathrm{OUT}} = V_{\mathrm{REF}} \left(1 + \frac{R_2}{R_1}\right)$$

with $V_{\mathrm{REF}} = {{ lm.vref | tex }}$. Its output runs from {{ lm.output_range }} (page {{ lm.output_range_page }}).

### The output is set before anything else touches it

A module can arrive set to a voltage we do not know. The chip's output reaches {{ lm.output_range }}, far above what the kit's parts take: a {{ sdm.ohms }} resistor from the kit is rated at {{ sdm.rating }}, and across {{ lm.output_max }} it would take about {{ sdm.power }}. So the trimmer is set, and the output read on the meter, before the output goes to any circuit.

### Measure a module (NOT RUN)

1. Clip the battery off. Put the module on the breadboard with nothing connected to its output. Its input goes to the battery's red wire and its ground to the ground row, as the module's own label shows. The chip's pins are not the module's pads.
2. Set the meter to DC volts, and check the three things as {{ ref("dmm-first/battery#check", "Measure a battery") }} says. The black lead goes on the module's ground, the red lead on its output.
3. Connect the battery last. Turn the trimmer a little at a time, watching the meter, until it reads the voltage you want. Write the reading down. Stop before the output is higher than any part of the circuit you will feed takes. Each part's limit is on its own entry; the kit's resistors are rated at {{ sdm.rating }}.
4. Clip the battery off, then lift both leads. Only now connect the output to a circuit, and clip the battery on again last.
5. Clip the battery off whenever the module is not in use. We hold no figure for its idle draw, so we do not leave it on.

**Ripple.** With the battery on and the output at its set voltage, put channel 1 on the output and its ground clip on the ground. Set AC coupling, as {{ ref("scope-controls/vertical", "Open the channel panel") }} says: the steady voltage is blocked, so the ripple is what is drawn. Set the time per division so that a few cycles fit the screen, and read its peak to peak as {{ ref("scope-measure/readouts", "Choose the readouts") }} says. The ripple should repeat at the switching frequency. The chip's typical value is {{ lm.frequency_typ }} (page {{ lm.frequency_typ_page }}); its range is {{ lm.frequency_25c }} at 25 °C and {{ lm.frequency_range }} over the full temperature range (page {{ lm.frequency_25c_page }}). Its size depends on the module's own output capacitor, and we give no figure for it.

**Input and output current.** With the battery off, open its plus wire and put the meter in the gap in the mA jack, as {{ ref("dmm-functions/current", "How to measure") }} says. Check the jack's marking first: it reads {{ board.markings.ma_jack }}. Read the input current. For the output current, connect a kit resistor of {{ sdl.ohms }} from the output to the ground row. At a set output of {{ sdl.volts }} it draws about {{ sdl.current }}. Open the output-to-resistor wire and put the meter in that gap, the same way.

**Power in against power out.** Input power is the battery's voltage times the input current, that is $P_{\mathrm{in}} = V_{\mathrm{IN}} I_{\mathrm{in}}$. Output power is the output voltage times the output current. We expect the output power to be less than the input power, and the difference is the module's loss and its own draw. At these currents the module's own draw is a larger share than at a full load. The chip's data sheet gives an efficiency only at 3 A ({{ lm.efficiency }}, page {{ lm.efficiency_page }}, {{ lm.efficiency_condition }}), so we give no efficiency for these currents. The input reading includes the module's own draw, which the sheet does not give.

**The switch node, if the module brings it out.** If your module has its switch node on a pad, put channel 1 on that pad and read the frequency and the duty as {{ ref("scope-measure/readouts", "What each one means") }} says. Expect a frequency inside the chip's range: {{ lm.frequency_25c }} at 25 °C, and {{ lm.frequency_range }} over the full temperature range. If your reading is outside it, the module's own coil and parts decide, not the chip. Expect a duty of about $\frac{V_{\mathrm{OUT}}}{V_{\mathrm{IN}}}$: {{ sdd.vout }} out from {{ sdd.vin }} in is about {{ sdd.ratio }}, a little higher because of losses.

### What only the module decides

These are things to read on your module, not figures in this section. The chip's data sheet does not give them for the module:

- its dropout at the kit's currents, which are below the load the chip's own graph uses;
- the range of its trimmer, which may reach less of the chip's output range than the chip does;
- whether it switches at the chip's frequency, which its own coil and capacitors can change;
- its no-load draw, which the chip's data sheet does not give for a running chip;
- what a short at its output does: the chip's sheet gives a current limit but no short-circuit figure.
