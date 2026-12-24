{#! sources: circuits/circuits.yml (slow-rc); tools/circuits.py (slow_rc_facts); course/examples.yml (ohm-loop: the battery's voltage); boards/zt706s.yml probe (input_resistance, the X1 input); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); physics, as the project lead ruled 2026-12-09 (an electrolytic connected the wrong way round passes current and is damaged, and with a strong source it can burst); this manual: dmm-functions/dc-voltage, dmm-tools/analog, dmm-tools/statistics, dmm-tools/logging, scope-controls/vertical, scope-controls/roll, scope-first/probe, safety/limits, practice/building !#}
{% set c = circuits["slow-rc"].facts %}
{% set bt = ex("ohm-loop") %}
This is the RC circuit of {{ ref("practice/rc-step", "A capacitor charging through a resistor") }}, made slow enough for
the multimeter to follow. A large resistor and a large capacitor charge over tens of seconds. A push button across the
capacitor empties it again.

**What it teaches.** The time constant at a pace you can watch on a meter, how a meter reading of a charging
capacitor is a curve, and how quickly the same capacitor empties through a small resistor.

{{ circuit("slow-rc", "A battery charges a capacitor through a large resistor. A push button across the capacitor, in series with a small resistor, empties it. The multimeter reads the point between the resistor and the capacitor.") }}

### What you need

{{ bom("slow-rc") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. The oscilloscope is used for the last measurement.

::: {.callout .safety}
C1 is an electrolytic capacitor, and it has a plus side and a minus side. Check its polarity before you connect the
battery. An electrolytic connected the wrong way round passes current, and with a strong source it can burst. We have not measured how this kit's capacitor behaves reversed, so do not test it. Here the {{ bt.volts }} battery is the source, so the plus leg, the one not beside the stripe, goes to row B, as step 2 shows.
:::

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push **R1** in with one leg in row A and the other in row B. Row A is where the battery's red wire goes.
2. Push **C1** in with its plus leg, the one not beside the stripe, in row B, and its minus leg in row C, the ground
   row.
3. Push **R2** in with one leg in row B and its other leg in row D.
4. Push **SW1** across the centre gap. Its four pins are joined in pairs. Use two diagonally opposite pins: one in
   row D, on the upper side of the gap, and the other on the lower side, in row C. A button turned a quarter turn is always closed, so C1 would never charge: keep the pins as this step sets them, the diagonal pair.
5. Join the two sides of row C with a jumper wire, so that C1's minus leg, the battery's black wire, the black lead
   and the button all share one ground.
6. Check every wire against the drawing. Then connect the battery last. Its red wire goes to row A, and its black wire to row C.

### Measure it

1. With both leads lifted, select DC volts, as in {{ ref("dmm-functions/dc-voltage", "DC voltage") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }} before the leads touch anything: the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Plug the black lead into COM
   and the red lead into VΩHz. Then connect the black lead to row C first, and the red lead to row B.
2. Start a session log, as in {{ ref("dmm-tools/logging", "Logging to a file") }}, and switch to the analog view, as in
   {{ ref("dmm-tools/analog", "The analog dial") }}, before you press the button. Clip the black lead on row C, and the red lead on row B, so that your hands are free for the button.
3. Press the button and hold it for about a second, to empty C1. The reading drops to about {{ c.pressed_voltage }}.
   Release it. The release starts the count, and the needle climbs from it.
4. One time constant after the release, {{ c.tau }} later, the reading should be close to {{ c.one_tau_voltage }}.
   After five time constants ({{ c.five_tau }}), it is close to the battery's voltage.
5. When the reading is steady, stop the log: press {{ key("REL") }} briefly on the meter's screen. While the status word
   shows REC, that key stops the recording and does not change the reading.
6. Reset the statistics at {{ menu("Measurement", "Statistics", "Reset statistics") }}, as in
   {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}. Press the button, hold it for about a second, and
   release it. The minimum ends near {{ c.pressed_voltage }}, and the maximum is the final voltage, close to the
   battery's voltage. Wait until the reading is steady again before you read the maximum.

### Watch it on the oscilloscope

1. Lift the meter leads and press {{ key("MODE") }} to go back to the scope. Clip the channel 1 probe to row B, and its
   ground clip to row C. Set the probe to X10, and channel 1 to match, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Set channel 1 to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}: on AC the steady level of the trace is lost. Set the
   volts per division so that the whole rise fits on the screen.
2. Set Roll mode as in {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}. Press and release the button as
   before: the trace falls at the press, and rises across the screen as the capacitor charges.
3. Look at the trace before and after the button, to compare the charge with the discharge. One time constant after the release, the level should be close to {{ c.one_tau_voltage }}, as the meter gave in step 4 above.

{{ figure("slow-rc-trace", "An expected trace in Roll mode: the voltage falls at the press of the button, then rises along a curve as C1 charges, with the level one time constant after the release marked. Drawn, not captured.") }}

| What | Worked out from the parts |
| --- | --- |
| Time constant | {{ c.tau }} |
| Time to reach half the battery's voltage, {{ c.half }} | {{ c.half_time }} |
| Reading after one time constant | {{ c.one_tau_voltage }} |
| Current at the start of charging | {{ c.start_current }} |
| Reading with the button pressed | {{ c.pressed_voltage }} |

The meter draws a little current itself. The manufacturer's manual does not give its input resistance, so the reading
may end a little lower than the table, and it may arrive a little sooner.

### When it goes wrong

- **The reading does not climb, and stays near {{ c.pressed_voltage }}.** The button is turned a quarter turn, and so
  it is always closed. Disconnect the battery first, and check with DC volts that C1 reads close to 0 V, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Then turn the button back a quarter turn, check the wiring against the
  drawing, the battery's wires included, and connect the battery last.
- **The reading starts near the battery's voltage.** C1 was not emptied. Press and hold the button for about a second,
  then release it to start the count.
- **The reading on the oscilloscope may differ from the table.** {% if board.probe is defined and board.probe.input_resistance is defined %}The probe is on X1, and its input, {{ board.probe.input_resistance }} (the first figure is the X1 input), loads the junction. {% endif %}Set the
  probe to X10 and the channel to match.
- **The reading is negative.** The leads are the wrong way round.
- **The reading takes much longer than the table.** R1, between rows A and B, may be the wrong resistor. Disconnect the
  battery, and hold the button for at least {{ c.drain_wait }} to empty C1. If the oscilloscope is showing, press
  {{ key("MODE") }} for the meter. With both leads lifted, select DC volts, check the
  three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to row C and then the red
  lead to row B, and check that C1 reads close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}.
  Lift the leads, and take R1 out of the circuit. Check it against the parts list with resistance: with both leads lifted,
  select it, check its symbol, unit and hint, clip the two clip leads' tips together to see a reading near zero, then push R1 into two empty rows, clip the black lead on one of those rows and the red lead on the other, and read it, and lift the leads again. Then put R1 back with the battery still disconnected, check the wiring against the drawing,
  connect the battery last, and time the charge again.

::: {.callout .try}
Replace **R1** with a smaller resistor from the resistor pack in the shopping list. If the oscilloscope is showing, press
{{ key("MODE") }} for the meter first. Then follow the steps in
{{ ref("bench/safe", "Stay safe while you build") }}: disconnect the battery, hold the button for at least {{ c.drain_wait }}, which
puts R2 across C1 and empties it. Then, with both leads lifted, select DC volts and check the three things in
{{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to row C and then the red lead to row B, and
check that the reading is close to 0 V. Then lift the leads, change R1, check the wiring against the drawing, and connect the
battery last. Predict whether the reading reaches half the battery's voltage sooner or later, then clip the black lead on row C, then the red lead on row B, and measure it. To put R1 back, do the same steps first: disconnect the battery, hold the button
for at least {{ c.drain_wait }}, check with DC volts that the reading is close to 0 V, lift the leads, change R1 back, check the
wiring against the drawing, and connect the battery last.
:::

**Read more.** {{ book("slow-rc") }}.
