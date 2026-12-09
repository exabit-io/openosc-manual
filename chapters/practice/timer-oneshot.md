{#! sources: circuits/circuits.yml (timer-oneshot); tools/circuits.py (oneshot_facts); book: The Art of Electronics, third edition, section 7.2.1, part E, page 460, and section 10.4.1, page 729 (read for the citation; nothing is copied); docs/SCOPE_TRIGGERS.md (pulse width fires on the trailing crossing); this manual: practice/building, practice/timer-astable, scope-first/probe, scope-first/auto-setup, scope-first/run-stop, scope-controls/vertical, scope-controls/horizontal, scope-controls/zoom-pan, scope-controls/roll, scope-measure/cursors, scope-trigger/edge, scope-trigger/modes, scope-trigger/pretrigger, scope-trigger/advanced !#}
{% set c = circuits["timer-oneshot"].facts %}
The same 555 timer can also make a single pulse. A push button starts it, and one resistor and one capacitor set how
long the pulse lasts. Press the button, and the output goes high and lights the LED. Let go, and the output goes low
again after the pulse. If you hold the button longer than the pulse, the output stays high until you let go.

**What it teaches.** How a timer makes a pulse of a set length from a button press, which parts set that length, and how
to catch one pulse on the scope with a trigger.

{{ circuit("timer-oneshot", "A 555 timer that makes one pulse. The button pulls the trigger pin low. Channel 1 shows the output, and channel 2 the trigger pin. The pulse lights the LED. The battery, with a capacitor across it, is drawn beside the circuit.") }}

### What you need

{{ bom("timer-oneshot") }}

You also need both probes and the ground clips, as in {{ ref("practice/building", "How to build a circuit") }}.

### Build it

Use the chip's orientation from {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}: the notch at the
top, pin 1 at the top left, and pin 8 facing pin 1.

1. Push the 555 into the breadboard across the centre gap, so that no two pins share a row.
2. Join pin 8 and pin 4 to the +9 V rail. Join pin 1 to the ground row.
3. Put **R1** between the +9 V rail and pin 2. Pin 2 is the trigger pin, and it stays high until the button is pressed.
   Put **SW1** between pin 2 and the ground row. A four-pin push button joins its pins in pairs, so use two diagonal
   pins, one from each side. They are apart until the button is pressed, and a pair of joined pins would be closed all
   the time.
4. Put **R2** between the +9 V rail and pin 7. Join pin 6 to pin 7 with a wire. Put **C1** between that junction and the
   ground row. It is an electrolytic capacitor with a plus side and a minus side. The plus leg goes to the junction, and
   the leg beside the stripe, which is minus, goes to the ground row.
5. Put **R3** between pin 3 and **D1**, with D1's longer leg towards R3 and its shorter leg in the ground row. Leave pin 5
   empty: the short line at pin 5 in the drawing is only the pin's end, and nothing joins it.
6. Put **C2** across the battery: between the +9 V rail and the ground row, close to the chip.
7. Clip the channel 1 probe to pin 3 and the channel 2 probe to pin 2. Clip both ground clips to the ground row.
8. Connect the battery last: its red wire to the +9 V rail, its black wire to the ground row.

### Measure it

1. Before you measure, turn both channels on, and set the channel 2 probe to X10, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Set both channels to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}: on AC the steady voltages and the thresholds are lost.
   Then select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }} before the probes
   touch the chip: pins 4 and 8 at the +9 V rail, pin 1 at the ground row.
2. Lift the meter leads and press {{ key("MODE") }} to go back to the scope: unless a program has turned on
   {{ ref("computer/remote#parallel", "parallel mode") }}, the oscilloscope captures nothing while the meter is on the screen.
   Auto Setup has nothing to fit while both channels are flat, so set the scales by hand. Set the volts per division
   so that the 9 V supply fits the grid: {{ ref("scope-controls/vertical", "Volts per division") }}. Set the time per
   division so that the whole pulse fits on the grid with room after its end: {{ ref("scope-controls/horizontal", "Time per division") }}.
3. Set the trigger to channel 2 on the falling edge, and set the mode to Single, as in
   {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}. Read the top line before you make the event. If it reads
   {{ says("SGL WAIT") }}, the scope is armed: press the button on the circuit. The oscilloscope catches the pulse and stops,
   and the top line reads {{ says("SINGLE") }}. If it reads {{ says("SINGLE") }} or {{ says("STOP") }} before you press, press
   {{ key("HOLD") }} to arm it, and press the button only when the top line reads {{ says("SGL WAIT") }}, as in
   {{ ref("scope-first/run-stop", "Freeze and look") }}.
4. Measure the pulse with two cursors, from the rising edge of channel 1 to the falling edge, as in
   {{ ref("scope-measure/cursors", "Cursors") }}. The reading should be close to {{ c.pulse }}. The capacitor is
   electrolytic, and it can be a fifth away from its marked value, so the pulse can be a little longer or shorter. A short
   tap gives one pulse of that length. Holding the button longer than the pulse keeps the output high until you let go,
   and the pulse then lasts as long as your hold.
5. Watch the timing capacitor. First disconnect the battery. Select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}, and check that C1 reads close to 0 V, as in
   {{ ref("practice/building#safe", "Stay safe while you build") }}. Then move the channel 2 probe from pin 2 to the junction of
   R2, C1 and pins 6 and 7, and connect the battery last. Press {{ key("MODE") }} to go back to the scope: unless a program
   has turned on {{ ref("computer/remote#parallel", "parallel mode") }}, the oscilloscope captures nothing while the meter is
   on the screen. Set the trigger to channel 1 on the rising edge, as in {{ ref("scope-trigger/edge", "The edge trigger") }},
   because channel 2 no longer shows the button's edge. Then read the top line. If it reads {{ says("SGL WAIT") }}, press the
   button. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }}, and press the button only when the top
   line reads {{ says("SGL WAIT") }}. The voltage climbs during the pulse and reaches {{ c.two_thirds }}, and then the output goes low. Zoom in on the rising edge of the captured picture
   to see the climb: {{ ref("scope-controls/zoom-pan", "Zoom and pan") }}. Zoom and pan are refused in Roll, so keep Roll off
   for this step.
6. To catch the pulse with a trigger rather than by hand, use a pulse-width trigger on channel 1: set the polarity to
   positive, the level halfway between the output's low and its high, the time condition to more than, and the lower limit
   to {{ c.pulse_limit }}. Use Normal or Single mode; in Single, read the top line before you press the button, as in step 3. The pulse-width trigger
   fires when the pulse ends, so the pulse lies before the trigger point. Set the pretrigger to 75 %: three quarters of the
   screen then lies before the trigger point, which holds the whole pulse. For a trigger on the leading edge, 25 % puts
   three quarters of the screen after it. See {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}. The trigger settings are in
   {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}.
7. Before Roll, press {{ key("F3") }} to select the Trigger card, then {{ key("MENU") }} to open its panel. Set the mode to
   {{ says("Auto") }} and the type to {{ says("Edge") }}, and press {{ key("F4") }} to close the panel. The top line reads
   {{ says("TRIG'D") }} when the scope runs and triggers, or {{ says("AUTO") }} when it runs without a trigger. Then set the
   scope to {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower, with {{ says("Rolling") }} reading
   {{ says("Auto") }}. The picture scrolls, and the top line reads {{ says("ROLL") }}. If it reads {{ says("STOP") }} at any
   point, press {{ key("HOLD") }}. That is Roll mode: see {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.

### When it goes wrong

- **The LED is lit all the time.** The button's two pins are a joined pair, which is always closed. Disconnect the battery
  first, and check with DC volts that C1 reads close to 0 V, as in {{ ref("practice/building#safe", "Stay safe while you build") }}.
  Then turn the button and use two diagonal pins, and connect the battery last.
- **The LED never lights.** Pin 2 is not reached, or the button is not making contact. With the battery disconnected, and C1 at close to 0 V as in
  {{ ref("practice/building#safe", "Stay safe while you build") }}, check R1 and the button's pins with resistance: select it,
  check its symbol, unit and hint, and touch the tips together first to see a reading near zero. Then lift the leads, and
  check that the LED's longer leg is towards R3 before you connect the battery last.
- **The output stays high while you hold the button.** That is the chip, not a fault. The output goes low only after you let go.
- **The pulse is far from {{ c.pulse }}.** The capacitor is the wrong one, or the wrong way round. C1 is electrolytic:
  its plus leg goes to the junction. A capacitor can be a fifth away from its mark, so a reading near that is normal. To change C1, disconnect the battery
  first, check with DC volts that C1 reads close to 0 V, as in {{ ref("practice/building#safe", "Stay safe while you build") }},
  and connect the battery last.
- **The trigger does not fire on the pulse.** Check that the trigger is on channel 2 with the falling edge, or on channel
  1 with the rising edge, and that the pulse-width limit is shorter than {{ c.pulse }}.
- **The chip gets warm.** At once, take the battery's clip off. Do not touch the chip until it has cooled. Then check for 0 V
  as in {{ ref("practice/building#safe", "Stay safe while you build") }}. With the battery still off, check the chip's direction against the drawing, and the battery's
  wires. Only then connect the battery again, and check that pin 8 is at the +9 V rail and pin 1 at the ground row. If the
  chip warms again, take the battery's clip off at once, and stop.

::: {.callout .try}
Press the button for a short tap, then hold it, and compare the two pulses on channel 1. Then say what ends each one:
the timing, or your finger.
:::

**Read more.** {{ book("timer-oneshot") }}.
