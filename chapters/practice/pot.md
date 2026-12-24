{#! sources: circuits/circuits.yml (pot); tools/circuits.py (pot_facts); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: dmm-functions/dc-voltage, dmm-tools/ranges, dmm-tools/hold, dmm-tools/relative, dmm-tools/statistics, dmm-tools/analog, scope-controls/roll, practice/building !#}
{% set c = circuits["pot"].facts %}
A potentiometer is a resistor with a knob. Turning the knob moves a contact along the resistor, so the voltage at
the middle leg changes smoothly between the two ends. It is a voltage divider that you can turn.

**What it teaches.** That a voltage can be set by hand, that a meter reading follows the knob, and why the reading
here never quite reaches the battery's voltage.

{{ circuit("pot", "A potentiometer in series with a resistor and a battery. The multimeter reads the middle leg against the battery's negative side.") }}

### What you need

{{ bom("pot") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. The oscilloscope's probes are used for the last measurement.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push **RV1** into the breadboard, with each of its three legs in a different row. The middle leg is the wiper: the
   arrow in the drawing points to it. Either outer leg can be the top, the one that **R1** joins. The other outer leg
   is the bottom.
2. Push **R1** in with one leg in the row of RV1's top leg. Call the row of its other leg row A.
3. Connect the battery last. Its red wire goes to row A, and its black wire to the row of RV1's bottom leg.

### Measure it

1. With both leads lifted, set the multimeter to DC volts, as in {{ ref("dmm-first/battery#check", "Measure a battery") }} and
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. Plug the black lead into
   COM and the red lead into VΩHz. The top left reads {{ says("DC") }}, the unit is {{ says("V") }}, and the hint reads
   {{ says("COM+V") }}; if not, move the red lead to the V jack and press {{ key("F1") }} until all three are right. The meter chooses its range by itself, as in
   {{ ref("dmm-tools/ranges", "Auto and manual range") }}.
2. Clip the black lead on the bottom row, then the red lead on the middle leg's row. The clip leads stay on the jumper wires for the rest of this section, so both hands are free for the knob and the buttons. Turn the knob fully one way. The reading
   is near zero at one end of the travel and near {{ c.top }} at the other. Which end is which depends on the outer
   leg you chose as the top.
3. Turn the knob fully to the other end. R1 takes its share of the battery's voltage, and {{ c.current }} flows
   through both.
4. Turn the knob to the middle of its travel. The reading should be close to {{ c.middle }}.
5. Press {{ key("HOLD") }} to freeze the reading at any position, as in
   {{ ref("dmm-tools/hold", "The four HOLD modes") }}. Press {{ key("HOLD") }} again to release it before the next step.
6. Turn the knob to one end and press {{ key("REL") }}, as in
   {{ ref("dmm-tools/relative", "Relative measurement") }}. The reading then shows the change from that position. Press
   {{ key("REL") }} again to clear it.

### Watch the change

1. With the leads still on the circuit, reset the statistics at {{ menu("Measurement", "Statistics", "Reset statistics") }}, as in
   {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}. Turn the knob slowly from one end to the other,
   pausing for a few seconds at each end so that the meter takes several readings there. The minimum and the maximum
   should match the two ends.
2. For a smooth needle instead of digits, use the analog dial, as in {{ ref("dmm-tools/analog", "The analog dial") }}: a red needle on the scale of the range the meter is on.
3. Lift the meter leads from the circuit, then press {{ key("MODE") }} to leave the multimeter for the oscilloscope. Disconnect
   the battery. Clip the channel 1 probe to the middle leg, and its ground clip to the bottom row, the row the battery's black
   wire goes to. Then connect the battery last, as in {{ ref("practice/building#supply", "How to build a circuit") }}. Set channel 1
   to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}: on AC the steady level of the trace is lost. Set the volts
   per division so that the whole swing of the knob fits on the screen. Set the time per division to {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower, then set
   Roll mode as in {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}: the {{ says("Rolling") }} row on {{ says("Auto") }}, the
   trigger mode {{ says("Auto") }} with the {{ says("Edge") }} type, and the oscilloscope running: the top line reads
   {{ says("ROLL") }} once the picture scrolls, not {{ says("STOP") }}. Turning the knob slowly draws a trace that rises and
   falls across the screen, like a chart.

{{ figure("pot-roll-trace", "An expected trace in Roll mode: the knob turned slowly from one end of its travel to the other and back, with the top and the bottom readings marked. Drawn, not captured.") }}

| What | Worked out from the parts |
| --- | --- |
| Reading with the knob at the top | {{ c.top }} |
| Reading with the knob in the middle | {{ c.middle }} |
| Current through R1 and the potentiometer | {{ c.current }} |

### When it goes wrong

- **The reading never changes.** The red lead is on an outer leg. Disconnect the battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}, then move the
  red lead to the middle leg: only the middle leg moves with the knob.
- **The reading is negative.** The battery's wires or the meter's leads are the wrong way round. Disconnect the battery
  first, as in {{ ref("bench/safe", "Stay safe while you build") }}, then swap them.
- **The reading jumps as you turn the knob.** The legs of the potentiometer are loose in the breadboard. Disconnect the
  battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}, then press each leg firmly into its row.
- **The top reading is less than the battery's voltage.** That is expected. R1 is in series with the potentiometer, so
  the figure above is the most the reading can reach.

::: {.callout .try}
Disconnect the battery. With both leads lifted, select DC volts (the top left reads {{ says("DC") }}, the unit {{ says("V") }}, the
hint {{ says("COM+V") }}) and check that the points you will touch read close to 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}. Then replace **R1** with a larger resistor from the resistor pack in
the shopping list, and connect the battery last. Predict the top reading before you measure it. It falls, because R1 takes more of the battery's voltage.
:::

**Read more.** {{ book("pot") }}.
