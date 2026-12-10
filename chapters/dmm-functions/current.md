{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/charge.hpp; src:include/openosc/measurement/dmm/terminals.hpp; src:src/application/instruments/meter_keys.cpp; zoyi:current (ZT-706S manual, PDF pp29-30; ZT-703S manual, PDF pp29-30); screenshot safety-current-a !#}
**Current** is the flow of electricity through a circuit, measured in amps (A) or, for small currents, in
milliamps (mA). A thousand milliamps make one amp. To measure current you do not touch the probes across a part,
as you do for voltage. You put the meter **in series**: the current must go through the meter, the way water in a
pipe must go through a meter on the pipe.

**You need:** the {{ board.label }}, the red and the black test lead, a 9 V battery, a 1 kΩ resistor, and an LED. The
circuit is a loop: the battery, the resistor and the LED, joined in one line.

::: {.callout .safety}
Measure current only with the circuit disconnected and the probes placed in series with it, and only then restore
power. The manufacturer's manual says the measured current should not exceed the rated maximum test value of the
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
   {{ ref("safety/current-jacks", "The current jacks") }}. With a 9 V battery and a 1 kΩ resistor, the current is under 10 mA.
5. Press {{ key("F3") }}, and check the three things before the probes touch anything: the top left reads {{ says("DC") }}, the unit at the
   top right is A, and the hint reads {{ says("COM+10A") }}. DC alone is not enough: the voltage functions show it too. The current
   group at the bottom is highlighted.
6. For the milliamp jack, press {{ key("F4") }} while the current group is shown. Check the three things again: the top left reads
   {{ says("DC") }}, the unit is mA, and the hint reads COM+mA. Press {{ key("F4") }} again for AC milliamps. To go back to amps, press {{ key("F3") }}: that gives DC
   amps, and a further press gives AC amps.
7. With the battery still off, fix the meter across the gap, so that the current has to pass through it. Connect the black
   lead to one side of the gap first, then the red lead to the other. Use a clip lead from each probe tip to its side of the gap,
   or wind the bare end of a jumper wire tightly round each tip and push the wire's other end into that side's breadboard row.
   Lay the meter on the bench; the clip leads or the wires hold the connection, and no hand has to hold them.
8. Reconnect the battery last, when both leads are fixed. Read the number. The unit at the top right is the one the meter
   is using.
9. Disconnect the battery again, then lift both leads off the gap before you move them or change the jack.

{{ shot("safety-current-a", "DC amps: the hint reads COM+10A, and the reading is 1.2342 A on this picture. The function is in the current group at the bottom.") }}

The current ranges are in {{ ref("reference/specifications", "Specifications") }}, and the ratings of the jacks are in
{{ ref("safety/limits", "What the inputs can take") }}.

The range label beside {{ says("AUTO") }} shows the largest value the range can show.

### What the screen shows while you measure

The number is the current in the loop, with a sign: a minus sign means the current runs the other way through the
meter. The top left shows {{ says("DC") }} for a steady current and {{ says("AC") }} for a changing one. Pressing
{{ key("F3") }} or {{ key("F4") }} again moves between DC and AC in the same group, as described above.

### The charge counter

For DC current, the meter can add up the charge that has passed. Select DC amps or DC milliamps, and the counter
shows the total beside the range. Small totals are in **mAh** (milliamp-hours), and larger ones in **Ah**
(amp-hours). A negative current takes charge away from the total. The counter starts again when you change to another
function, and it keeps its total when you change the range.

The total tells you how much charge has passed through the circuit. You can compare it with the capacity printed on a
battery to estimate how much of that capacity the circuit has used. The counter pauses while the meter reads an
overload, an invalid reading, or a gap of more than two seconds in the readings, and it keeps the total it had.

### Return the red lead to V

When you finish, with both leads lifted, move the red lead back to the **V** jack. The reason is in {{ ref("safety/current-jacks", "The current jacks") }}.

### What can go wrong

- **The loop does not light the LED.** The circuit is not closed. Take the battery's clip off first. Then check each
  connection, and reconnect the battery after the probes are in place. With the power off, also check the LED's orientation, the fuse and the contacts.
- **{{ says("OL") }} on the screen.** The current is more than this meter can show in the jack and range it is on. Stop,
  disconnect the battery, and check the jack in {{ ref("safety/current-jacks", "The current jacks") }}.
- **The reading is zero while current flows.** The probes are not in series with the loop: one of them is on one side of the
  break, or they are across a part, or across the battery. Across the battery they make a short circuit through the meter.
  Disconnect the battery at once, before you move either lead, and then check the fuse as in
  {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}. Otherwise put the meter in series, so that it is the only path across the
  break.
- **Overheating or a smell from the leads.** At once, switch off or disconnect the circuit's supply: take the battery's clip
  off. Then, with the clip still off, check the circuit and the jack.

::: {.callout .try}
Make the loop with a 9 V battery, a 1 kΩ resistor and an LED. Measure the current in the loop. Then take the battery's
clip off, change the resistor for a larger one, clip the battery on again, measure again, and compare the two readings. A larger resistor should let less current flow.
:::

For the connections that make up a measurement, see {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
