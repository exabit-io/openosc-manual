{#! sources: circuits/circuits.yml (bounce); circuits/parts.yml (sw-push, r-10k, c-100n); tools/circuits.py (bounce_facts, draw_bounce); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: practice/building, practice/timer-oneshot, scope-first/probe, scope-first/run-stop, scope-trigger/edge, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-controls/horizontal, scope-controls/zoom-pan, scope-measure/cursors, scope-measure/xy-reference !#}
{% set c = circuits["bounce"].facts %}
{% set t = ex("tol-104") %}
A push button is a pair of springy contacts. When it is pressed, the contacts touch, spring apart and touch again
several times before they settle. A circuit that counts presses sees each of those contacts as a press. This circuit
shows the bounce, and then a capacitor that smooths the bounce on release.

**What it teaches.** What switch bounce looks like on the scope, why a resistor and a capacitor smooth it, and how a
rise-time trigger finds the smoothed edge.

{{ circuit("bounce", "A push button and its bounce. The battery feeds R1, and the button goes from the node to ground. Channel 1 looks at the node. The dashed capacitor is added in the second part.") }}

### What you need

{{ bom("bounce") }}

You also need both probes and the ground clip, as in {{ ref("practice/building", "How to build a circuit") }}. The
capacitor is added in the second part, after the first part is built and measured.

### Build it: the first part

1. Push the push button across the centre gap. It has four pins, joined in pairs, so use two diagonal pins, one from
   each side, as in {{ ref("practice/timer-oneshot", "One pulse from a push button") }}.
2. Check the button before anything else goes in. With both leads lifted, select continuity, as in
   {{ ref("dmm-first/continuity", "Find a broken wire") }}: the black lead in COM, the red lead in VΩHz, and the hint reads
   {{ says("COM+V") }}. Touch the leads to the rows of the two diagonal pins. It should stay silent with the button
   released, and beep while you press it. A beep means the resistance between the tips is below the meter's threshold. Then lift both leads before you place any part.
3. Put **R1** between the plus rail and the row where one pin of the button is. This row is the node.
4. Join the row of the button's other diagonal pin to the ground row with a jumper wire.
5. Clip the channel 1 probe to the node. Clip the ground clip to the ground row.
6. Check every wire against the drawing. Then connect the battery last: its red wire to the plus rail, its black wire to the ground row.

### Measure it: the first part

1. Set the channel 1 probe to X10, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Its input is in
   parallel with R1, so X10 changes the node least. Then press {{ key("MODE") }} for the meter. With both leads lifted, select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }} first. Then use clip leads, as
   {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains: clip the black lead on the ground row first, then the red lead on the
   node, with neither clip touching the other. Both hands are then free for the button. With the button
   released, the node reads close to the battery's voltage. With the button pressed, it reads close to zero. When the
   button is pressed, {{ c.pressed_current }} flows through R1 and the button.
2. Halfway between the node's two levels is {{ c.half }}. That is the trigger level to use.
3. Lift the meter leads and press {{ key("MODE") }} to go back to the scope: unless a program has turned on
   {{ ref("computer/remote#parallel", "parallel mode") }}, the oscilloscope captures nothing while the meter is on the screen.
   Trigger on channel 1, on the falling edge, at that level, as in {{ ref("scope-trigger/edge", "The edge trigger") }}.
   Set the mode to {{ says("Single") }}, as in {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}. Read the top line
   before you press the button. If it reads {{ says("SGL WAIT") }}, the scope is armed: press the button once, and the picture
   catches the press. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }} to arm it, and press the
   button only when the top line reads {{ says("SGL WAIT") }}. Make the time per division faster, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}, until the bounces separate, and zoom in on the edge, as in
   {{ ref("scope-controls/zoom-pan", "Zoom and pan") }}. The capture is already still: skip the first step of that section, because {{ key("HOLD") }} would run the scope again and release the capture at once. The time per division does not arm the scope, so before the next press
   read the top line again, and arm it as above, as in {{ ref("scope-first/run-stop", "Freeze and look") }}.
4. Measure the time from the first bounce to the last with two cursors, as in {{ ref("scope-measure/cursors", "Cursors") }}.
5. Use persistence to see many presses at once. Set the mode to {{ says("Normal") }}, because {{ says("Single") }} needs
   the top line read, and {{ key("HOLD") }} to arm it, before each press. Then set persistence to {{ says("Infinite") }}, as described in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}, and press several times. Each press
   bounces a little differently, and the overlaid picture shows where the bounces fall. Check: the overlaid traces start at
   the high level and end at the low level you read in step 1, and the bounces fall within the span
   of the two cursors you set in step 4. The expected picture is in the figure below.

{{ figure("bounce-press", "Expected: one press of the button, the node falling from the high level to the low level through several bounces. Drawn from the circuit's numbers, with the bounce times an illustration, not measured.") }}

### Build it: the second part

1. Disconnect the battery. Press the button once and let it go, so that the node empties. With both leads lifted, select DC volts and check the three
   things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to the ground row first, then the red
   lead to the node, and check that the node reads close to 0 V. Lift both leads, then put **C1** across the button: between
   the node and the ground row. It is a ceramic capacitor, so either leg can go to either row. Check its mark against the parts list. A ceramic capacitor can be {{ t.tolerance }} away
   from its mark, so the rise in the second part can be that much slower or faster than the figure.
2. Lift the meter leads from the node and the ground row, and press {{ key("MODE") }} to go back to the scope. Clip the probe to the node
   as before, check the wiring against the drawing, and connect the battery last.

### Measure it: the second part

1. Press the button. The node still drops at once, because the button empties C1 directly, with no resistor between.
   Let it go. The node now rises in one slow curve, from {{ c.low_level }} to {{ c.high_level }} in about {{ c.rise }}. The
   bounces are smoothed into that one curve, as the figure below shows.
2. The levels in the next step are a tenth and nine tenths of a new battery's voltage. If the node's upper level read
   lower in the first part, a used battery is the cause: set the low level to a tenth and the high level to nine
   tenths of what it read.
3. Set the trigger to the rise-time type, as in {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}:
   Type {{ says("Rise/fall time") }}, Source set to channel 1, {{ says("Slope") }} {{ says("Rise") }}, {{ says("Low level") }}
   {{ c.low_level }}, {{ says("High level") }} {{ c.high_level }}, and, on the panel's {{ says("Timing") }} page, {{ says("Time") }} {{ says("More than") }} with a
   {{ says("Lower limit") }} of {{ c.rise_limit }}. The trigger fires on the slow rise, not on the sharp edge that
   comes before it.
4. Set the time per division so that about {{ c.rise }} fills a few divisions: the whole rise must fit in the record, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}. Then set the pretrigger so that the rise sits near the middle
   of the picture: {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}.

{{ figure("bounce-smooth", "Expected: the node after the button is let go, the bounces of the first part smoothed into one slow rise between the two levels. Drawn from the circuit's numbers, not measured.") }}

### When it goes wrong

- **The node never changes, or is always high or always low.** The button's pins are a joined pair, or the node is not on
  the same row as one pin. Use two diagonal pins. With the battery disconnected, and C1 at close to 0 V as in
  {{ ref("bench/safe", "Stay safe while you build") }}, check R1 between the plus rail and the node, and the button
  between the node and the ground row.
- **No bounce shows.** Some buttons bounce very little. Press several times, reading the top line and arming the scope before each press, as in step 3, or change the
  button: disconnect the battery first, check with DC volts that C1 reads close to 0 V, as in
  {{ ref("bench/safe", "Stay safe while you build") }}, change it, check the wiring against the drawing, and
  connect the battery last. Then make the time per division faster.
- **The rise is still sharp when you let go.** C1 is not across the button. Disconnect the battery first, and check with DC
  volts that C1 reads close to 0 V, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then move it so that
  it joins the node to the ground row, and connect the battery last.
- **The rise takes more or less time than {{ c.rise }}.** C1 may not be the value in the parts list: check its mark. A
  ceramic capacitor can be {{ t.tolerance }} away from its mark. A used battery gives less than a new one, so set the
  two levels from what the node read, as step 2 of "Measure it: the second part" says.
- **The rise-time trigger never fires.** Check the levels and the limit: the low level is {{ c.low_level }} and the high
  level {{ c.high_level }}, or a tenth and nine tenths of the upper level your battery gives (step 2 of
  "Measure it: the second part"), and the lower limit is {{ c.rise_limit }}.

::: {.callout .try}
Press the button slowly, then quickly, with the same time per division. Compare the bounces of the two presses. Does a
quicker press bounce more or less, and why might that be?
:::

**Read more.** {{ book("bounce") }}.
