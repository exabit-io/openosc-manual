{#! sources: physics: superposition (in a network of resistors with several sources, the voltage at any point is the sum of the voltages that each source would make alone, the others replaced by their own resistance; it holds for parts that follow Ohm's law and does not hold for power); this manual: analysis/kirchhoff, analysis/thevenin, electricity/resistance ("The voltage across one part"), numbers/levels (the board's 5V pin read with the meter), safety/usb-not-isolated (R12: one common); course/examples.yml (superposition-node, ds-lm2596 output_range and supply_range); figure superposition; the 5V pin's own resistance and rating are not in our data, so the section gives the current the circuit asks of it and no rating !#}
{% set x = ex("superposition-node") %}
{% set u = ex("ds-usb20") %}
{% set m = ex("ds-lm2596") %}
Some circuits have more than one source. **Superposition** says how to work them out: find what each source does to a point on its own, with the other sources replaced by their own resistance, and then add the effects. It holds for parts that follow Ohm's law. It does not hold for power, which goes as the square of the voltage and so does not add.

### One circuit, two sources

{{ figure("superposition", "A 9 V battery through R1 to a node N, R3 from N to ground, and the small board's 5V pin through R2 to N. The meter's red lead is on N; its black lead and the board's GND are on ground.") }}

The battery's plus reaches the node N through R1, and the small board's 5V pin reaches it through R2. R3 goes from N to ground. R1 is {{ x.r1 }}, and R2 and R3 are {{ x.ohms }} each. The battery's minus and the board's GND are on the ground row, the circuit's common.

### Each source alone

**The battery alone.** Take R2's free leg off the 5V pin and put it on the ground row, so that a wire to ground stands in for the pin. R2 and R3 are now side by side from N to ground, and R1 and that pair divide the battery's {{ x.volts }}: N sits at {{ x.battery_alone }}.

**The pin alone.** Put R2 back on the pin, and take R1's free leg off the battery's plus and put it on the ground row. R1 and R3 are now side by side, and R2 and that pair divide the pin's {{ x.pin_volts }}: N sits at {{ x.pin_alone }}.

**Both.** Join both sources again and add: N sits at {{ x.both }}, which is {{ x.battery_alone }} plus {{ x.pin_alone }}. Neither source's own resistance is counted; the pin's is not established.

**What the pin gives.** With both sources on, the pin gives out {{ x.pin_out_both }} through R2, and with the pin alone {{ x.pin_out_alone }}. N never rises above {{ x.highest }}, below the pin's {{ x.pin_volts }}, so the current runs out of the pin. It stays below {{ x.pin_low }}, the lowest voltage the USB specification allows at a port ({{ u.vbus_low_power_port }}, page {{ u.vbus_low_power_port_page }}), for a battery up to {{ x.battery_limit }}, and none runs in. A board may sit lower than its port, behind a fuse and a switch or diode whose drops we hold no figure for. We have no figure for how much the 5V pin may give or take; these are what this circuit asks of it.

**A step-down module in the pin's place.** A module with an LM2596 chip, fed from the same 9 V battery, can stand where the pin stands: a source is taken out by moving its resistor's end to ground, never by unplugging it, so the battery feeds the module in all three states. The sheet's line-regulation graph shows {{ m.line_regulation }} ({{ m.line_regulation_condition }}; page {{ m.line_regulation_page }}), not at this circuit's 3.3 V and light load, and it gives no figure for one. The three states change the line and the load together, so read the module's output in each: if it moves by more than the readings' accuracy, it is not a source for this exercise, and a supply of its own, so that the battery can come off without taking the module's source with it, keeps the two apart. We hold no schematic of a module and no range for its trimmer. Set it to {{ x.module_least }} or more and read it on the meter first (step 2). At {{ x.module_least }}, N should read {{ x.module_alone }} with the module alone and {{ x.module_both }} with both; the battery's part is {{ x.battery_alone }}. N stays below its output for a battery up to {{ x.module_limit }}.

The same holds when one source is steady and the other changes, a battery and a sine for example: the steady source makes the steady part of the voltage at N, the changing source makes the changing part, and the voltage at N is the two added. We do not build that case here.

### Measure it

You need the test leads, the 9 V battery with its clip, a {{ x.r1 }} resistor and two of {{ x.ohms }}, the small board with its USB cable, a USB power bank, a jumper wire and a breadboard ({{ ref("bench/kit", "What to buy") }}).

1. Plug the board into the power bank, not into a computer ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). With the battery clip off the battery, build the circuit of the figure, and put the battery's minus wire and the board's GND on the ground row. Check every wire against the figure.
2. With both leads lifted, select DC volts, check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}, and put the black lead on the ground row first, then the red lead on the board's 5V pin, as in {{ ref("numbers/levels", "High and low") }}. Write the reading down, and lift both leads.
3. **Both.** Clip the battery on last. Put the black lead on the ground row first, then the red lead on the row where R1 meets the battery's plus, and write down the battery's voltage. Then put the red lead on N, and write that down. Lift both leads.
4. **The battery alone.** Clip the battery off. Move R2's free leg from the 5V pin to the ground row, clip the battery on last, and read N as in step 3. Lift both leads, and clip the battery off.
5. **The pin alone.** Put R2 back on the pin. Move R1's free leg from the battery's plus to the ground row. With the battery off, read N the same way, and lift both leads.
6. Clip the battery off, if it is not already, and only then unplug the power bank.

**Check.** The reading of step 3 is the sum of steps 4 and 5, within the readings' accuracy and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}). With a 9 V battery and a 5 V pin that sum is {{ x.battery_alone }} plus {{ x.pin_alone }}; use your readings of steps 2 and 3 for the sources, and expect the figures to move with them. If the two do not agree, check the wiring against the figure first.

### In the instrument

The meter's DC volts reads the voltage at N ({{ ref("dmm-functions/dc-voltage", "DC voltage") }}). Its input resistance may pull the reading down a little; the manufacturer's manual does not give it for the volts functions.

**Read more.** {{ book() }}.
