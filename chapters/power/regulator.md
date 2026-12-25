{#! sources: physics: a linear regulator holds its output steady by dropping the difference between input and output across itself, so its heat is that drop times the current; datasheet:onsemi, Positive Voltage Regulators 100 mA, MC78L00A Series, MC78L00A/D, Rev. 21, July 2025, p1 (the legs, the features, the schematic's Zener), p2 (absolute maximum ratings, thermal resistance, the standard application and its note), p3 (the 5 V part's electrical characteristics), printed through ex("ds-mc78l05a"); datasheet:Texas Instruments, UA78L Series Positive-Voltage Linear Regulators, SLVS010X, June 2023, p3 (the legs in a top view) and p4 (the capacitors), through ex("ds-ua78l"); circuits/parts.yml (u-reg, bt-9v, r-4k7, r-220, c-100n and the input capacitor); course/examples.yml (regulator-loop; led-5v) through ex(); this manual: semiconductors/bipolar (a TO-92's legs and its flat face), electricity/resistance ("The voltage across one part"), electricity/power, analysis/source (a battery sags under load), dmm-first/battery (the three checks), bench/safe, safety/usb-not-isolated; board:inside (no regulator identified by its marking); figures regulator-pair, regulator-loop !#}
{% set q = ex("ds-mc78l05a") %}
{% set t = ex("ds-ua78l") %}
{% set s = ex("regulator-loop") %}
{% set y = ex("led-5v") %}
### What it does

A **linear regulator** holds its output at one voltage while its input and its load change. It does so by dropping the difference between input and output across itself, as heat: the heat is that drop times the current ({{ ref("electricity/power", "Power and heat") }}). It compares its output with a **reference** inside it, a voltage that does not move. The sheet's schematic shows {{ q.reference }} (page {{ q.reference_page }}).

The 78L05 is the 5 V part of a family made for up to {{ q.io }} (page {{ q.io_page }}). Its output is {{ q.vo }} ({{ q.vo_condition }}, page {{ q.vo_page }}), and {{ q.vo_all }} for {{ q.vo_all_condition }} (page {{ q.vo_all_page }}). The input must stay above the output: {{ q.dropout_rule }} (page {{ q.dropout_rule_page }}). Its drop-out is {{ q.dropout }} ({{ q.dropout_condition }}, page {{ q.dropout_page }}). Below that, the output follows the input down, and nothing holds it. The part's own bias current to ground is {{ q.iib }} ({{ q.iib_condition }}, page {{ q.iib_page }}), and none of it reaches the load. It guards itself with {{ q.protection }} (page {{ q.protection_page }}).

### What it looks like

{{ figure("regulator-pair", "A 78L05 in a TO-92 case, flat face towards you, its legs named OUT, GND and IN from the left, beside the symbol of a regulator with its input, output and ground.") }}

The case is a TO-92, the 2N3904's kind, and the legs do other jobs. The sheet numbers them {{ q.pins }} ({{ q.pins_condition }}, page {{ q.pins_page }}). A wrong order puts the battery on the output, and the part can be damaged. Read the legs against the figure before the battery goes on.

### Its symbol

A box with the input on one side, the output on the other and the common leg below, each named.

### How it is specified, and what may replace it

The 78L05's figures are onsemi's. The kit's part names no maker, so another maker's may differ.

- Input for the figures above: {{ q.vi_range }} ({{ q.vi_range_condition }}, page {{ q.vi_range_page }}); absolute maximum {{ q.vi_max }} ({{ q.vi_max_condition }}, page {{ q.vi_max_page }}).
- Load regulation, the output's change with the load: {{ q.load_reg }} ({{ q.load_reg_condition }}, page {{ q.load_reg_page }}).
- Heat: junction at most {{ q.tj_max }} (page {{ q.tj_max_page }}); {{ q.rthja }}, {{ q.rthja_condition }} (page {{ q.rthja_page }}).

A replacement has the same output voltage and a tolerance as tight, a current rating no lower than the circuit's, and its legs in the order of its own sheet.

The sheet's own circuit has two capacitors: {{ q.cin }} at the input ({{ q.cin_condition }}) and {{ q.co }} at the output ({{ q.co_condition }}), page {{ q.cin_page }}. Texas Instruments' sheet gives {{ t.cin }} at the input ({{ t.cin_condition }}) and {{ t.cout }} at the output ({{ t.cout_condition }}), page {{ t.cin_page }}. The circuit below uses those two values.

### How it fails, and how the instrument shows it

Too much heat switches the part off, and past its current limit the output falls (page {{ q.protection_page }}). When the input is above the output by less than the drop-out, the part can no longer hold the output. On DC volts, an output outside {{ q.vo_all }} with the input inside {{ q.vi_range }} is outside what the sheet states, so look at the legs, the capacitors and the load.

### Where it sits in the instrument

{% if board.inside is defined %}We have not identified a regulator on our board by its marking.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

### Measure it

You need the test leads, the {{ s.volts }} battery, the 78L05, the {{ q.cin }} and the {{ q.co }} ceramic capacitors, a {{ s.light_ohms }} and a {{ s.heavy_ohms }} resistor, the breadboard, and for step 5 the Arduino board with its USB cable and the red LED ({{ ref("bench/kit", "What to buy") }}).

{{ figure("regulator-loop", "The " ~ s.volts ~ " battery on the input of a 78L05 with its input capacitor to the common, its output capacitor and a load resistor from the output to the common. Open circles mark where the meter goes: the red lead on the input or the output, the black lead on the common.") }}

1. With the battery off, put the regulator in with its flat face towards you and its legs in three rows. Push the battery's red wire into the input row and its black wire into the ground row, the minus rail; the battery is connected later, as step 2 says. Put one capacitor from the input row to the ground row and the other from the output row to the ground row, close to the part. Check every wire and the order of the legs against the figure.
2. With both leads lifted, select DC volts and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Connect the battery last. Touch the black lead to the ground row first, then the red lead to the input row, then to the output row. Write both down: this is the output with no load. Lift both leads, and disconnect the battery.
3. With the battery off, put the {{ s.light_ohms }} resistor from the output row to the ground row, check the wiring against the figure, connect the battery last, and read both rows as in step 2. Disconnect the battery.
4. With the battery off, swap it for the {{ s.heavy_ohms }} resistor, check the wiring against the figure, connect the battery last, and read both rows as in step 2. Disconnect the battery.

5. For a second way, take the board's own regulator. Unplug the board's USB first: fed at VIN there are two sources, and the instrument's USB is not isolated ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). With the battery off, join its plus to VIN and its minus to GND, clip it on last, and read the 5V pin against GND. Clip it off, put the red LED, its longer leg towards the pin, and a {{ y.ohms }} resistor in series from the 5V pin to GND, which takes about {{ y.current }}, connect the battery last and read again. The 5V pin should be close to the 78L05's output both times. The board's regulator is named by no data of ours, so we state no limit for it.

| Load | Input | Output | Input less output |
| --- | --- | --- | --- |
| none | | | |
| {{ s.light_ohms }}, about {{ s.light_current }} | | | |
| {{ s.heavy_ohms }}, about {{ s.heavy_current }} | | | |

**Check.** The output with the two loads is inside {{ q.vo_all }}, which the sheet states for 1 mA to 40 mA. With no load the current is below that 1 mA, so the sheet states nothing for it: compare it with the others. The input reads lower with the heavier load, because the battery sags ({{ ref("analysis/source", "A source and its load") }}), while the output barely moves. The input less the output is the drop, and it stays above the drop-out. The heat in the regulator is the drop times the load current, plus the input times the part's own current: for the {{ s.heavy_ohms }} load about {{ s.drop_heat }} and {{ s.bias_heat }}, in all {{ s.reg_heat }}, a rise of about {{ s.reg_rise }}, worked and not measured. The {{ s.heavy_ohms }} resistor dissipates {{ s.heavy_power }}, below its quarter watt.

**Read more.** {{ book() }}.
