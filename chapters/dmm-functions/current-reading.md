{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/charge.hpp; zoyi:current (ZT-706S manual, PDF pp29-30; ZT-703S manual, PDF pp29-30) !#}
This section follows {{ ref("dmm-functions/current", "Current") }}, where the meter goes into the loop. Here is what its
reading shows, what the charge counter adds up, and what to do when something goes wrong.

### What the screen shows while you measure

The number is the current in the loop, with a sign: a minus sign means the current runs the other way through the
meter. The top left shows {{ says("DC") }} for a steady current and {{ says("AC") }} for a changing one. Pressing
{{ key("F3") }} or {{ key("F4") }} again moves between DC and AC in the same group, as {{ ref("dmm-functions/current", "Current") }} describes.

### The charge counter

For DC current, the meter can add up the charge that has passed. Select DC amps or DC milliamps, and the counter
shows the total beside the range. Small totals are in **mAh** (milliamp-hours), and larger ones in **Ah**
(amp-hours). A negative current takes charge away from the total. The counter starts again when you change to another
function, and it keeps its total when you change the range.

The total tells you how much charge has passed through the circuit. You can compare it with the capacity printed on a
battery to estimate how much of that capacity the circuit has used. The counter pauses while the meter reads an
overload, an invalid reading, or a gap of more than two seconds in the readings, and it keeps the total it had.

### What can go wrong

- **The loop does not light the LED.** The circuit is not closed. Disconnect the battery first. Then check each
  connection, and reconnect the battery after the probes are in place. With the power off, also check the LED's orientation, the fuse and the contacts.
- **{{ says("OL") }} on the screen.** The current is more than this meter can show in the jack and range it is on. Stop,
  disconnect the battery, and check the jack in {{ ref("safety/current-jacks", "The current jacks") }}.
- **The reading is zero while current flows.** The probes are not in series with the loop: both of them are on the same side of the
  break, or they are across a part, or across the battery. Across the battery they make a short circuit through the meter.
  Disconnect the battery at once, before you move either lead, and then check the fuse as in
  {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}. Otherwise put the meter in series, so that it is the only path across the
  break.
- **Overheating or a smell from the leads.** At once, switch off or disconnect the circuit's supply: disconnect the
  battery. Then, with the battery still disconnected, check the circuit and the jack.
