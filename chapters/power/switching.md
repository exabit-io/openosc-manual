{#! sources: physics: a coil's voltage is its inductance times the rate of change of its current, so its current cannot change at once, and its time constant with a resistance is L over R; in the ideal case a step-down converter's average output is its duty times its input (standard relations; no figure copied); datasheet:Texas Instruments, NE555 and family, SLFS022K, p4 (the output current rating; the absolute maximum table lists no voltage for the output pin) and p6 (the output's high level at 5 V and at 15 V, 100 mA), through ex("ds-ne555"); datasheet:onsemi, 1N5817/D, Rev. 11, p2 (forward voltage), through ex("ds-1n5817"); circuits/parts.yml (l-1m: its inductance and a typical wire resistance; r-1k; d-schottky; bt-9v); circuits/circuits.yml (timer-astable) through astable_facts (the duty); course/examples.yml (coil-step); this manual: parts/coil (the promise of an explanation), power/regulator (heat in a linear regulator), practice/timer-astable (the 555), practice/tank (the coil's resistance read first), practice/rectifier (the probe's 10:1 row), bench/breadboard (clip leads), dmm-first/battery; board:inside.parts (4r7, 220, ss34: marking, count and place as the file gives them; not traced); figures converter-buck, converter-boost, coil-step, coil-step-trace; datasheet:Texas Instruments, LM2596 (course/datasheets.yml lm2596: the figures, pages and conditions of the chip's data sheet, SNVS124G Rev. G) !#}
{% set x = ex("coil-step") %}
{% set lm = ex("ds-lm2596") %}
{% set n = ex("ds-ne555") %}
{% set d = ex("ds-1n5817") %}
{% set t = circuits["timer-astable"].facts %}
### Moving energy in pulses

A linear regulator burns the difference between its input and its output as heat, and the heat is large when the difference is large ({{ ref("power/regulator", "The linear regulator") }}). A **switching converter** moves energy in pulses instead. It has a switch, a coil, a diode and a capacitor. The switch fills the coil with energy, and the diode and the capacitor deliver it, so little is burned.

### A coil's current cannot change at once

A coil's voltage is its inductance times how fast its current changes: V = L × di/dt. The current rises at the voltage across the coil divided by its inductance: with the supply across the kit's {{ x.coil_l }} coil that is {{ x.volts }} over {{ x.coil_l }}. While the switch is closed the current rises. When the switch opens, the coil keeps the current going, and its voltage reverses until a diode carries it. {{ ref("parts/coil", "The coil") }} promised this explanation.

### Two arrangements

{{ figure("converter-buck", "A step-down converter drawn as a switch, a coil, a diode and a capacitor: the switch joins the supply to the coil, the diode runs from the common to the switch's end of the coil, and a capacitor smooths the output. No values.") }}

In the **step-down** arrangement the switch joins the supply to the coil. The diode runs from the common to the switch's end of the coil, and a capacitor across the output smooths it. While the switch is closed the coil takes energy. When it opens, the diode carries the coil's current on. In the ideal case the average output is the duty times the input.

{{ figure("converter-boost", "A step-up converter drawn as a coil, a switch, a diode and a capacitor: the coil is at the supply, the switch goes from the coil to the common, and the diode feeds a capacitor at the output. No values.") }}

In the **step-up** arrangement the coil is at the supply, the switch goes from the coil to the common, and the diode feeds a capacitor. When the switch opens, the coil's voltage adds to the supply's, so the output is higher than the input.

We build neither. A step-up converter with no load lets its output rise until something fails, and the kit's electrolytic capacitors can burst when it passes their rating.

### Measure it

The measurement is the step-down arrangement without its capacitor: the 555 is the switch, and the coil and a resistor are the load. The resistor lets the oscilloscope see the current, because a current through a resistor makes a voltage across it. You need the 555 circuit of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the 1 mH coil, a {{ x.series_ohms }} resistor, the 1N5817, the test leads, both probes and the two clip leads ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}).

{{ figure("coil-step", "The 555's output, pin 3, to a coil, then a resistor, to the common. The 1N5817 runs from the common to pin 3's row, its band at pin 3. Channel 1 is on pin 3 and channel 2, at X10, on the row between the coil and the resistor. Both ground clips are on the common.") }}

::: {.callout .safety}
A diode the wrong way round joins the 555's output to the common through itself, and nothing but the output stage then limits the current. The sheet's limit is {{ n.io_max }} ({{ n.io_max_condition }}, page {{ n.io_max_page }}), and the chip can be damaged past it. The band is checked before the battery for that reason.
:::

1. Measure the coil's resistance first, as {{ ref("practice/tank", "A coil and a capacitor that ring") }} does in its step 1. The kit's typical is {{ x.coil_ohms }}; yours is the one that counts.
2. With the battery off, build the 555 as that section says, leaving pin 3 free.
3. Put the coil from pin 3's row to a free row, and the resistor from that row to the ground row. Test the 1N5817 on the diode test, as {{ ref("dmm-functions/continuity-diode", "The diode test") }} says: with the red lead on the end without the band a number shows, reversed {{ says("OL") }}. Then put it from the ground row to pin 3's row, its band at pin 3's row.
4. Clip the channel 1 probe to pin 3, and the channel 2 probe to the row between the coil and the resistor. Set channel 2's probe to X10 and its row to 10:1, as {{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }} does. Clip both ground clips to the ground row.
5. Check the diode's band against the figure, then connect the battery last.
6. Set both channels to DC coupling, trigger on channel 1's rising edge, and the time base so that one time constant, {{ x.tau }}, spans a division or two, as {{ ref("scope-controls/horizontal", "Time per division") }} says.

{{ figure("coil-step-trace", "The expected trace of channel 2: the rise after the output goes high, and the fall through the diode after it goes low, each over a few time constants, the lower end of the range dashed. Expected, drawn from the numbers, not measured.") }}

While the output is high, the coil's current rises, and channel 2 follows it, because it is the voltage across the resistor. When the output goes low, the current goes on through the diode, which holds pin 3 below the common by no more than {{ d.vf_01 }} ({{ d.vf_01_condition }}, page {{ d.vf_01_page }}). The 555's sheet gives no voltage rating for its output pin (page {{ n.vcc_max_page }}), and a silicon diode would hold it further below the common, which is why the kit's Schottky is used.

The resistor's heat, averaged over the 555's duty of {{ x.duty }}, is at most {{ x.r_heat_avg }}, against its {{ x.r_rating }}. The output carries {{ x.end_current }}, against its limit of {{ n.io_max }}.

**Check.** Read three things. First, channel 2 climbs to a level in {{ x.end_voltage }}: the supply, less the output's drop, over the resistor plus the coil's wire resistance, times the resistor. The sheet gives the drop only at 100 mA, {{ x.drop }} typical ({{ n.voh_5v_condition }}, page {{ n.voh_5v_page }}); at our current it is between that and none, so the level is a range. Second, it reaches 63 % of that level, a level in {{ x.level_63 }}, after L over the resistor plus the coil's wire resistance: {{ x.tau }} for the typical coil, or {{ x.coil_l }} over your own total. The kit's coil has no data sheet, so its inductance is its name. Third, the second way: press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Clip the black lead on the ground row first, then the red lead on the row between the coil and the resistor. The reading is the average, in {{ x.average }}, the duty times the plateau. Lift both leads, and press {{ key("MODE") }} to go back to the scope.

### A step-down module: set it, then read it

A step-down module is a small board with a converter chip, a coil, a diode, capacitors and a trimmer that sets its output. It is an optional kit part. Its chip is the LM2596, and the figures below are the chip's, from Texas Instruments' data sheet, each with its page. The module's own parts are not in that sheet.

**This subsection is NOT RUN.** We hold no module, so every reading here is an expectation from the chip's data sheet, not a measurement. Until someone measures one, nothing below is a result.

The chip takes {{ lm.supply_range }} (page {{ lm.supply_range_page }}), so the kit's 9 V battery is inside its range. The chip's output is set by two resistors on the module, by the formula {{ lm.formula }} (page {{ lm.formula_page }}). Its output runs from {{ lm.output_range }} (page {{ lm.output_range_page }}).

### The output is set before anything else touches it

A module can arrive set to a voltage we do not know. The chip's output reaches {{ lm.output_range }}, far above what the kit's parts take: a 1 kΩ resistor from the kit is rated at a quarter watt, and across 37 V it would take about 1.4 W. So the trimmer is set, and the output read on the meter, before the output goes to any circuit.

### Measure a module (NOT RUN)

1. Clip the battery off. Put the module on the breadboard with nothing connected to its output. Its input goes to the battery's red wire and its ground to the ground row, as the module's own label shows. The chip's pins are not the module's pads.
2. Set the meter to DC volts, and check the three things as {{ ref("dmm-first/battery#check", "Measure a battery") }} says. The black lead goes on the module's ground, the red lead on its output.
3. Connect the battery last. Turn the trimmer a little at a time, watching the meter, until it reads the voltage you want. Write the reading down. Stop before the output is higher than any part of the circuit you will feed takes. Each part's limit is on its own entry; the kit's resistors are rated at a quarter watt.
4. Clip the battery off, then lift both leads. Only now connect the output to a circuit, and clip the battery on again last.
5. Clip the battery off whenever the module is not in use. We hold no figure for its idle draw, so we do not leave it on.

**Ripple.** With the battery on and the output at its set voltage, put channel 1 on the output and its ground clip on the ground. Set AC coupling, as {{ ref("scope-controls/vertical", "Open the channel panel") }} says: the steady voltage is blocked, so the ripple is what is drawn. Set the time per division so that a few cycles fit the screen, and read its peak to peak as {{ ref("scope-measure/readouts", "Choose the readouts") }} says. The ripple should repeat at the switching frequency. The chip's typical value is {{ lm.frequency_typ }} (page {{ lm.frequency_typ_page }}); its range is {{ lm.frequency_25c }} at 25 °C and {{ lm.frequency_range }} over the full temperature range (page {{ lm.frequency_25c_page }}). Its size depends on the module's own output capacitor, and we give no figure for it.

**Input and output current.** With the battery off, open its plus wire and put the meter in the gap in the mA jack, as {{ ref("dmm-functions/current", "How to measure") }} says. Check the jack's marking first: it reads {{ board.markings.ma_jack }}. Read the input current. For the output current, connect a kit resistor of 1 kΩ from the output to the ground row. At a set output of 5 V it draws about 5 mA. Open the output-to-resistor wire and put the meter in that gap, the same way.

**Power in against power out.** Input power is the battery's voltage times the input current. Output power is the output voltage times the output current. We expect the output power to be less than the input power, and the difference is the module's loss and its own draw. At these currents the module's own draw is a larger share than at a full load. The chip's data sheet gives an efficiency only at 3 A ({{ lm.efficiency }}, page {{ lm.efficiency_page }}, {{ lm.efficiency_condition }}), so we give no efficiency for these currents. The input reading includes the module's own draw, which the sheet does not give.

**The switch node, if the module brings it out.** If your module has its switch node on a pad, put channel 1 on that pad and read the frequency and the duty as {{ ref("scope-measure/readouts", "What each one means") }} says. Expect a frequency inside the chip's range: {{ lm.frequency_25c }} at 25 °C, and {{ lm.frequency_range }} over the full temperature range. If your reading is outside it, the module's own coil and parts decide, not the chip. Expect a duty of about the output voltage over the input voltage: 5 V out from 9 V in is about 0.56, a little higher because of losses.

### What only the module decides

These are things to read on your module, not figures in this section. The chip's data sheet does not give them for the module:

- its dropout at the kit's currents, which are below the load the chip's own graph uses;
- the range of its trimmer, which may reach less of the chip's output range than the chip does;
- whether it switches at the chip's frequency, which its own coil and capacitors can change;
- its no-load draw, which the chip's data sheet does not give for a running chip;
- what a short at its output does: the chip's sheet gives a current limit but no short-circuit figure.

### In the instrument

{% if board.inside is defined %}Our board has coils. Three are printed {{ onboard("4r7").marking }}, {{ onboard("4r7").where }}. One is printed {{ onboard("220").marking }}, {{ onboard("220").where }}, on the display side. The part printed {{ onboard("ss34").marking }} is {{ onboard("ss34").where }}. We have not traced them, so we do not know whether they form a converter.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
