{#! sources: circuits/circuits.yml (pwm); tools/circuits.py (rc_facts, pwm facts); book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; this manual: generator/background, generator/waveforms, generator/level-module, scope-first/auto-setup, scope-trigger/edge, scope-trigger/modes, scope-measure/readouts, scope-measure/cursors, scope-measure/math-fft, scope-controls/vertical, dmm-functions/dc-voltage, dmm-tools/statistics; release:v0.23.12 !#}
{% set c = circuits["pwm"].facts %}
{% set g = ex("pwm-load") %}
{% set r = ex("tol-10k") %}
{% set e = ex("tol-1u") %}
{% set fw = ex("firmware") %}
A pulsed output does one of two things: it is high, or it is low. Measured slowly, it looks like a
steady voltage between those two levels. The part of each cycle spent high sets where that voltage sits.
A resistor and a capacitor smooth the pulses, so that the steady voltage shows up on the capacitor.

**What it teaches.** That the fraction of a cycle spent high gives a steady level, how long that level
takes to settle, and why the high and low levels must be measured before the steady level can be predicted.

{{ circuit("pwm", "A low-pass network. The generator's square wave goes in at the left. Channel 1 shows the pulses. Channel 2 shows the capacitor, where the steady level builds up.") }}

### What you need

{{ bom("pwm") }}

You also need both probes. How the generator joins the circuit is in {{ ref("practice/building#generator", "How to build a circuit") }}.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push **R1** into the breadboard with its two legs in two different rows. Call the row of its left leg
   the input row, and the row of its right leg the middle row.
2. Push **C1** into the breadboard with its plus leg in the middle row and its minus leg in the ground row.
   **C1** is an electrolytic capacitor, and it must go in this way round. The leg beside the stripe on its
   side is minus. Reversed, it can be damaged, so check the stripe before you switch on.
3. Clip the channel 1 probe to the input row, and the channel 2 probe to the middle row.
4. Clip **both** ground clips to the ground row.
5. Check every wire against the drawing. Then connect the generator last, as in
   {{ ref("practice/building#generator", "How to build a circuit") }}: its signal to the point marked GEN, its ground to the ground row.

### What flows through the output

R1 is the only part between the generator and the rest of the circuit, and the generator is the circuit's only source,
so R1 is enough: no capacitor is needed in series, because no other source can make a steady path to GEN. What flows
is the generator's own load. The largest current is the high level you read in step 2 of "Measure it" below, over R1: {{ g.current }} for each
volt of it, when the output goes high into an empty C1. It falls as C1 charges, and it is the current the instrument supplies.

### Measure it

The resistors of the pack are within {{ r.tolerance }} of their value. The electrolytic capacitor can be {{ e.tolerance }}
away from its printed value, and the time it takes to settle moves with it. Treat the figures below as a
guide, and check them against your own parts.

1. Set the generator to a square wave at {{ c.pwm_hz }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on. Set the duty to the middle of its range first, using the steps in {{ ref("generator/waveforms", "Waveform and frequency") }}, so that Auto Setup finds both edges. Check that the
   output reads {{ says("On") }}, and that its symbol shows in the top bar, as in
   {{ ref("generator/background", "Tell whether the output is on") }}. Turn both channels on. Look at channel 1
   first, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
{% if board.id == "zt703s" %}
   On the ZT-703S, keep the square at this frequency.
{% else %}
   On the ZT-706S, the amplitude sets the height of the square; see
   {{ ref("generator/level-module", "The amplitude on the ZT-706S") }}.
{% endif %}
2. Read the low and the high level on channel 1, with channel 1 on DC coupling. The bottom of the square is
   the low level, and the top is the high level. Do not assume the low level is zero volts. Read both with
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
   {% if board.id == "zt703s" %}Check: the high level is above the low one, and the same in every period.{% else %}Check: the gap between
   the two levels is near the amplitude the generator is set to. That amplitude is nominal ({{ ref("generator/level-module", "Output level") }}): one instrument, set to a sine of {{ board.observed.generator_sine.setting }}, read {{ board.observed.generator_sine.peak_to_peak }} peak to peak. Use the levels you read.{% endif +%}
3. Check that the duty is still in the middle of its range, as step 1 set it.
4. The capacitor settles quickly to its steady level, so there is no rise to see. The climb is in the first figure below. Set up the trigger first:
   channel 2, a rising edge at a level below the steady value, as in
   {{ ref("scope-trigger/edge", "The edge trigger") }}, and the mode {{ says("Single") }}. Set the time per
   division so that the climb, which takes about {{ c.five_tau }}, fits across the screen. Then empty C1. Follow the
   steps in {{ ref("bench/safe", "Stay safe while you build") }}: unclip the generator's signal lead, push a
   resistor of {{ c.drain_r }} in across C1, and leave it there for at least {{ c.drain_wait }}. Its legs hold it, so no hand is needed. Then press {{ key("MODE") }} for the meter. Select DC
   volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }} first. Connect the black lead
   to the ground row, then the red lead to C1's plus leg, and check that C1 reads close to 0 V. Take the resistor away, lift
   the meter leads, and press {{ key("MODE") }} to go back to the scope: unless a program has turned on
   {{ ref("computer/remote#parallel", "parallel mode") }}, the oscilloscope captures nothing while the meter is on the screen.
   Read the top line. If it reads {{ says("SGL WAIT") }}, the scope is armed. If it reads {{ says("SINGLE") }} or {{ says("STOP") }},
   press {{ key("HOLD") }} to arm it, and read the top line again. Only when it reads {{ says("SGL WAIT") }}, clip the
   generator's signal lead back on. The capacitor climbs, and the armed trigger catches the climb.
5. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }} before the leads touch anything: the top left reads {{ says("DC") }}, the unit
   is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Connect the black lead to the ground row first, then the red lead to the middle row. Wait
   {{ c.five_tau }} after any change of duty before you read. Turn the meter's statistics on, as in
   {{ ref("dmm-tools/statistics", "Statistics") }}, and read the average once it settles. {{ place("average") }}The steady level is the low level plus the duty times the difference between high and low, give or take the ripple:

   $$V_{\mathrm{low}} + D\,(V_{\mathrm{high}} - V_{\mathrm{low}})$$

   Here $V_{\mathrm{low}}$ and $V_{\mathrm{high}}$ are the low and high levels, and $D$ is the duty, written as a fraction: a duty of one half is 0.5. When the reading is taken, lift the meter leads.

   Check: read the duty on channel 1's duty readout, as {{ ref("scope-measure/readouts", "Choose the readouts") }} explains, and use that duty in the sum:

   $$V_{\mathrm{low}} + D\,(V_{\mathrm{high}} - V_{\mathrm{low}})$$

   The reading lies within the ripple of that sum, with the levels from step 2. Only if it does not, look for a fault.
6. Lift the meter leads, if they are still connected, and press {{ key("MODE") }} to go back to the scope. The climb is captured, and the top line reads {{ says("SINGLE") }}. Read the climb with the cursors now if you need it, because a change in the trigger panel arms the scope again and releases the captured climb.
   The wobble repeats, so set the trigger for a repeating signal: in the trigger panel, set the type to {{ says("Edge") }}
   and the mode to {{ says("Auto") }}. The top line reads {{ says("TRIG'D") }} when the scope runs and triggers, or
   {{ says("AUTO") }} when it runs without a trigger. If it reads {{ says("STOP") }}, press {{ key("HOLD") }}. Then the steady
   level has a small wobble. To see it, set channel 2 to AC coupling and turn down its volts per
   division, as in {{ ref("scope-controls/vertical", "Vertical") }}: fewer volts per division makes the wobble
   look bigger. The wobble comes once every {{ c.period_pwm }}. At half duty it is about {{ c.ripple }} of the
   difference between the high and low levels. Measure it with the cursors, as in
   {{ ref("scope-measure/cursors", "Cursors") }}, and compare it with that figure. The wobble is in the second figure below.
7. Take the spectrum of channel 2 at its steady level, as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}. The peak sits at {{ c.pwm_hz }}, the frequency of the
   wobble.

{{ figure("pwm-climb", "Expected: channel 2 climbing from the low level to the steady level over about five time constants of the circuit, with the trigger level marked. Drawn from the circuit's numbers, not measured.") }}

{{ figure("pwm-wobble", "Expected: channel 1, the square, and below it channel 2 on its own scale, at its steady level with its small wobble, one period marked. Drawn from the circuit's numbers, not measured.") }}

### When it goes wrong

- **Channel 2 is zero.** The middle row is joined to the ground row, or R1 is not joined to the point marked GEN.
- **Channel 2 shows the same pulses as channel 1.** C1 is not in the ground row, so nothing smooths the pulses.
- **The meter's reading keeps creeping.** It has not settled. Wait about {{ c.five_tau }} after the change.
- **Nothing changes when you change the duty.** The output is off. Switch the output on, and check that it reads
  {{ says("On") }}, as in step 1. A square with the output off is the instrument's {{ fw.reference_hz }} reference, not your
  wave, as {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} explains.
- **The steady level is not the battery's voltage times the duty.** This circuit is not run from the battery. The level
  comes from the pulses, which step 2 measures.
- **C1 is warm, or smells.** At once, unclip the generator's signal lead from the circuit: switching the output off is not
  enough. Do not touch C1 until it has cooled. Then follow the steps in
  {{ ref("bench/safe", "Stay safe while you build") }}. Where they say to put a resistor across a capacitor, push one of
  {{ c.drain_r }} in across C1 and leave it for at least {{ c.drain_wait }}, and, with both leads lifted, select DC volts, check the three things in
  {{ ref("dmm-first/battery#check", "Measure a battery") }}, connect the black lead to the ground row and then the red lead to
  C1, and check that it reads close to 0 V. It is probably the wrong way
  round, so check its stripe. Then check the wiring against the drawing, and clip the generator's signal lead back on last.

::: {.callout .try}
Set the duty near one end of its range, then near the other. Once the reading has settled, the steady
level should follow the duty in proportion, between the low and the high level you measured.
:::

**Read more.** {{ book("pwm") }}.
