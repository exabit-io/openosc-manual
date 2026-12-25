{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/terminals.hpp; src:src/application/instruments/meter_keys.cpp; zoyi:current (ZT-706S manual, PDF pp29-30; ZT-703S manual, PDF pp29-30); screenshot safety-current-a; this manual: bench/supply (the battery of either kind: six AA or AAA cells in series in holders, or a 9 V block) !#}
**Current** is the flow of electricity through a circuit, measured in amps (A) or, for small currents, in
milliamps (mA). A thousand milliamps make one amp. To measure current you do not touch the probes across a part,
as you do for voltage. You put the meter **in series**: the current must go through the meter, the way water in a
pipe must go through a meter on the pipe.

**You need:** the {{ board.label }}, the red and the black test lead, a 9 V battery, or six AA or AAA cells in series ({{ ref("bench/supply", "Power for a circuit") }}), a 1 kΩ resistor, and an LED. The
circuit is a loop: the battery, the resistor and the LED, joined in one line.

::: {.callout .safety}
To measure current, disconnect the circuit's power first, place the probes in series with the circuit, and only then
restore power. The manufacturer's manual says the measured current should not exceed the rated maximum test value of the
jack in use, and that it is strictly prohibited to apply voltage in this mode. The jacks and the fuse are covered
in {{ ref("safety/current-jacks", "The current jacks") }}, and every input's limits are in
{{ ref("safety/limits", "What the inputs can take") }}. Read both before you measure current.
:::

::: {.callout .jargon}
**Series** means one after another, in a single line. Current that flows through a series loop is the same at every
point in the loop, so a meter placed anywhere in it sees all of the current.
:::

### When you would use it

Use current to see how much a battery-powered circuit draws, or how much an LED lets through. Voltage tells you the
push; current tells you the flow, and the flow is what drains a battery.

### How to measure

1. Switch the instrument on, and press {{ key("MODE") }} once if the screen shows a waveform grid.
2. Disconnect the battery from the loop, so that no current flows.
3. Open the loop at a different point from the battery, for example by lifting the lead between the resistor and the LED.
   The meter will bridge this gap, so the current has to pass through it.
4. Plug the black lead into **COM**. Plug the red lead into the jack the screen will name: **10A** for amps. For a small
   loop you may use the **mA** jack. Choose the jack from the largest current the loop could carry, including the surge when it is first connected, not from
   the first value you see. Check that number against the rating marked on the meter's mA jack, as in
   {{ ref("safety/current-jacks", "The current jacks") }}. With either kind of 9 V battery and a 1 kΩ resistor, the current is at most about 9 mA at nominal values: 9 V across 1 kΩ, with the LED's forward drop left out, which only lowers it. A battery above its nominal voltage, or a resistor below its nominal value, gives a little more, and we have no figure of our own for either. Either way it is far below the mA jack's marking, {{ board.markings.ma_jack }}.
5. Press {{ key("F3") }}, and check the three things before the probes touch anything: the top left reads {{ says("DC") }}, the unit at the
   top right is A, and the hint reads {{ says("COM+10A") }}. DC alone is not enough: the voltage functions show it too. The current
   group at the bottom is highlighted.
6. For the milliamp jack, press {{ key("F4") }} while the current group is shown. Check the three things again: the top left reads
   {{ says("DC") }}, the unit is mA, and the hint reads COM+mA. Press {{ key("F4") }} again for AC milliamps. With the 4-20 mA row on (see {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}), one more press gives the loop described in {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}. To go back to amps, press {{ key("F3") }}: that gives DC
   amps, and a further press gives AC amps.
7. With the battery still off, fix the meter across the gap, so that the current has to pass through it. Connect the black
   lead to one side of the gap first, then the red lead to the other. Use a clip lead from each probe tip to its side of the gap,
   or wind the bare end of a jumper wire tightly round each tip and push the wire's other end into that side's breadboard row.
   Lay the meter on the bench; the clip leads or the wires hold the connection, and no hand has to hold them.
8. Reconnect the battery last, when both leads are fixed. Read the number. The unit at the top right is the one the meter
   is using.
9. Disconnect the battery again, then lift both leads off the gap before you move them or change the jack.

{{ shot("safety-current-a", "DC amps: the hint reads COM+10A, and the reading is 1.2342 A in this picture. The function is in the current group at the bottom.") }}

The current ranges are in {{ ref("reference/specifications", "Specifications") }}, and the ratings of the jacks are in
{{ ref("safety/limits", "What the inputs can take") }}.

The range label beside {{ says("AUTO") }} shows the largest value the range can show.

### Return the red lead to V

When you finish, with both leads lifted, move the red lead back to the **V** jack. The reason is in {{ ref("safety/current-jacks", "The current jacks") }}.

What the reading shows, the charge counter and what to do when something goes wrong are in
{{ ref("dmm-functions/current-reading", "Reading the current, and what can go wrong") }}.

::: {.callout .try}
Make the loop with a 9 V battery or six AA or AAA cells in series, a 1 kΩ resistor and an LED. Measure the current in the
loop. Then disconnect the battery, change the resistor for a larger one, connect the battery again, measure again, and compare the two readings. A larger resistor should let less current flow.
:::

For the connections that make up a measurement, see {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
