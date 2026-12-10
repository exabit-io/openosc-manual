{#! sources: circuits/circuits.yml (timer-astable); tools/circuits.py (astable_facts); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: scope-trigger/edge, scope-measure/readouts, scope-measure/counter, scope-measure/xy-reference, scope-controls/roll, scope-first/probe !#}
{% set c = circuits["timer-astable"].facts %}
{% set n = ex("ds-ne555") %}
{% set tc = ex("tol-103") %}
The 555 is a small chip that makes pulses. Wired like this, it needs no input: it switches its output
on and off by itself for as long as it has power. Two resistors and one capacitor set how fast.

**What it teaches.** Triggering on a signal that is not the generator's, reading frequency and duty
from the screen, and watching two points of one circuit at the same moment.

{{ circuit("timer-astable", "A 555 timer that runs by itself. The numbers beside the chip are its pin numbers. Channel 1 shows the output, and channel 2 shows the capacitor that sets the timing.") }}

### What you need

{{ bom("timer-astable") }}

### Build it

Count the chip's leads as {{ ref("chips/pins", "How the leads of a chip are counted") }} says. The sheet's pin table is
{{ n.pins }} ({{ n.pins_condition }}, page {{ n.pins_page }}).

1. Push the 555 into the breadboard across the gap in the middle, so that no two pins share a row.
2. Join pin 8 and pin 4 to the row for +9 V. Join pin 1 to the ground row.
3. Put **R1** between +9 V and pin 7, and **R2** between pin 7 and pin 6.
4. Join pin 6 to pin 2 with a wire.
5. Put **C1** between pin 2 and ground, and **C2** between pin 5 and ground.
6. Put **C3** between the +9 V row and the ground row, as close to the chip as you can. It keeps the
   chip's own switching from disturbing its supply.
7. Clip the channel 1 probe to pin 3 and the channel 2 probe to pin 2. Clip both ground clips to the
   ground row.
8. Check every wire against the drawing. Then connect the battery last: its red wire to the +9 V row, its black wire to the ground row.

### Measure it

1. Turn both channels on, and set both to match the switch on your probes, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Set both channels to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}, so that the steady voltages and the thresholds show.
   Then let Auto Setup find the picture.
2. Trigger on channel 1, as in {{ ref("scope-trigger/edge", "The edge trigger") }}. The picture stands still.
3. Read the frequency and the duty of channel 1, as in
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
4. Look at channel 2. The capacitor's voltage climbs while the output is high and falls while it is low.

| What | Worked out from the parts |
|-----|-----|
| Frequency | {{ c.frequency }} |
| One cycle | {{ c.period }} |
| Output high for | {{ c.high }}, which is {{ c.duty }} of the cycle |
| Output low for | {{ c.low }} |
| Capacitor swings between | about {{ c.third }} and {{ c.two_thirds }} |

C1 can be {{ tc.tolerance }} away from its mark, which is {{ tc.low }} to {{ tc.high }}. Expect your frequency to differ from this by about that, in the opposite direction: a capacitor that
is a little above its mark gives a lower frequency, and the capacitor decides most of the difference.

The chip switches its output low when the capacitor reaches the threshold level, {{ n.thres_share }}, and high again
when it has fallen to the trigger level, {{ n.trig_share }} (page {{ n.thres_share_page }}). With both channels on the screen you can see that happen: each turn of
channel 2 lines up with an edge of channel 1.

{{ figure("timer-astable-wave", "Expected: the capacitor on channel 2 between its two levels, and the output on channel 1 beneath it, high while the capacitor charges and low while it empties. Drawn from the kit's values and the sheet's equations, not measured.") }}

### Count it instead of estimating it

1. Show the frequency counter, as in {{ ref("scope-measure/counter", "The frequency counter") }}.
2. Compare its reading with the frequency from the picture, and with {{ c.frequency }} above. The counter
   measures the signal itself, and the picture only estimates it, so the counter's is the better of the two.

### See how steady it is

1. Switch on persistence, as in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}. Each new trace is then drawn
   over the old ones instead of replacing them.
2. Look at the edges of channel 1 that are far from the trigger point. They grow a little thicker.
3. Switch persistence off again, so that old traces no longer stay on the screen.

### Slow it down until you can see it

1. Disconnect the battery. With both leads lifted, select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to the ground row first, then the red lead
   to C1, and check that C1 reads close to 0 V, as in
   {{ ref("bench/safe", "Stay safe while you build") }}. Lift the meter leads and press {{ key("MODE") }} to go back to the scope before any part comes out.
2. Swap C1 for the larger electrolytic capacitor from the variations in the parts list. This kind has a plus
   side and a minus side: the leg beside the stripe is minus and goes to ground.
3. Put the resistor from the variations and the LED in a chain from pin 3 to ground. The LED's shorter leg goes to
   ground.
4. Check the new parts and their wiring against the drawing, then connect the battery. The LED now blinks: one cycle takes about {{ c.blink_period }}.
5. A signal this slow suits Roll mode, where the trace moves across the screen like a paper chart:
   see {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.

### When it goes wrong

- **Nothing on channel 1.** Check that the battery's clip is on. Then check pin 8 and pin 4 at +9 V and pin 1 at ground. With both leads lifted, select DC volts and check the three things in
  {{ ref("dmm-first/battery#check", "Measure a battery") }} first, with the black lead on the ground row and the red lead on each pin in turn. Then check that the chip is the right way round.
- **The output stays high or stays low.** Pin 6 and pin 2 are not joined, or C1 is not connected.
- **The frequency is far off.** A resistor is the wrong value. Disconnect the battery. If the oscilloscope is showing, press
  {{ key("MODE") }} for the meter. With both leads lifted, select DC
  volts, check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to the
  ground row and then the red lead to C1, and check that C1 reads close to 0 V, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Lift the leads, and take R1 and R2 out of the circuit. Push
  each into two free rows and measure it with resistance: with both leads lifted, select resistance, check its symbol, unit and hint, touch
  the tips together to see a reading near zero, then clip the black lead on the row of one leg and the red lead on the row of the other, as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} says, and read it. Lift both clips.
  Then reinstall both resistors with the battery still disconnected, check the wiring against the drawing, connect the battery
  last, press {{ key("MODE") }} to go back to the scope, and measure the frequency again.
- **The picture will not stand still.** The trigger is on channel 2 or its level is outside the signal.
- **The chip gets warm.** A chip taking far more current than it should can get hot enough to burn. At once, take the battery's clip off, and touch the chip only after it has cooled. Then check for 0 V
  as in {{ ref("bench/safe", "Stay safe while you build") }}. With the battery still off, check the chip's direction
  against the drawing (the notch), and the battery's wires. Only then connect the battery again, and check pins 8 and 4
  against ground. If the chip warms again, take the battery's clip off at once, and stop.

::: {.callout .try}
Disconnect the battery. With both leads lifted, select DC volts and check the three things in
{{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to the ground row first, then the red lead to
C1, and check that C1 reads close to 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}. Lift the meter leads and press {{ key("MODE") }} to go back to the scope. Then swap R2
for a resistor ten times its value, from the same pack, check the wiring against the drawing, and connect the battery last. Before you measure, say whether the high
time gets longer or shorter, and why. Then measure it and compare it with the high time above. To put the original R2 back, disconnect the battery, check
that C1 reads close to 0 V as before, swap the resistor back, check the wiring against the drawing, and connect the battery last.
:::

**Read more.** {{ book("timer-astable") }}.
