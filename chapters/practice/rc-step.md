{#! sources: circuits/circuits.yml (rc-step); tools/circuits.py (rc_facts); course/examples.yml (tol-104: the ceramic capacitor's band); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: generator/background, generator/waveforms, generator/level-dac, generator/level-module, scope-first/probe, scope-first/auto-setup, scope-first/what-it-shows, scope-first/first-signal, scope-controls/horizontal, scope-controls/vertical, scope-measure/cursors, scope-measure/readouts, scope-trigger/edge, files/screenshots, files/captures, dmm-functions/capacitance, safety/usb-not-isolated; zoyi:serial-output (ZT-703S manual, PDF p32) !#}
{% set c = circuits["rc-step"].facts %}
{% set t = ex("tol-104") %}
A resistor and a capacitor make a slow circuit. When the generator's square wave steps up, the capacitor fills
through the resistor, and its voltage rises along a curve.

**What it teaches.** The time constant, and how a capacitor's voltage follows a step.

{{ circuit("rc-step", "A resistor and a capacitor fed by the generator. Channel 1 looks at the generator's signal and channel 2 at the capacitor.") }}

### What you need

{{ bom("rc-step") }}

You also need both probes, and two clip leads from {{ ref("bench/kit", "What to buy") }}; {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. How the generator and the probes join
the breadboard is in {{ ref("practice/building", "How to build a circuit") }}.

::: {.callout .safety}
An external voltage on the generator's output port reaches the generator's own circuit, and we have not measured what that does there. Do not apply one.{% if board.manual.generator_caution %} That is the ZT-706S manual's caution ({{ ref("safety/limits", "What the inputs can take") }} shows its wording).{% else %} The ZT-706S manual says so and the ZT-703S manual does not mention it ({{ ref("safety/limits", "What the inputs can take") }} shows the wording); the prohibition stands for both.{% endif %} Unplug the USB cable before you start, as
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} explains.
{% if board.manual.generator_caution %}
The generator output and the oscilloscope inputs share one ground, as the ZT-706S manual says.
{% else %}
The ZT-703S manual says that the ground of its serial output, which is the signal generator output port, is the same as
the ground of the oscilloscope probe.
{% endif %}
:::

### Build it

1. Check **C1** on its own first, out of the circuit, with nothing connected to it. With both leads lifted, select capacitance, as in
   {{ ref("dmm-functions/capacitance", "Capacitance") }}: the top left shows the capacitor symbol, the hint reads
   {{ says("COM+V") }}, and the unit at the top right is F. Then connect the black lead to one leg of C1 first, and the red lead to the other, read the value, check that it lies between {{ t.low }} and {{ t.high }}, the band its print allows ({{ t.tolerance }}), and lift the leads before you build: the next meter check selects its function again.
2. Push **R1** into the breadboard, with one leg in row A and the other in row B.
3. Push **C1** in with one leg in row B and the other in row C, the ground row.
4. Clip the channel 1 probe to the point marked GEN, which is row A, the free leg of **R1**. Clip the channel 2 probe to
   row B, where R1 and C1 meet. Set the switch as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
5. Clip **both** ground clips to row C.
6. Check every wire against the drawing. Then connect the generator last, as in
   {{ ref("practice/building#generator", "How to build a circuit") }}: its signal to the point marked GEN, its ground to the ground row.

### Look at channel 1 first

The generator's level depends on its setting, so look at it first.

1. Set the generator to a square wave, and its frequency to {{ c.square }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}. Check that {{ says("Duty") }} is at the half-way setting that makes a square wave, as in
   {{ ref("generator/waveforms", "Set the duty of a square wave") }}: the instrument keeps a duty you set for another
   circuit. Keep the frequency at or below {{ c.square_max }}, so that each half of the wave lasts at least
   {{ c.five_tau }}, which is five time constants.
2. Switch the generator's output on, as in {{ ref("generator/background", "Keeping the output on") }}.
3. Press {{ key("MODE") }} to go back to the scope. Turn both channels on, and let Auto Setup find the picture: {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}. If channel 1 shows
   nothing, see {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. With the output off, a flat channel 1
   can be normal when the {{ says("1 kHz reference") }} setting is off, the oscilloscope is not in use, a zero calibration runs, or the
   multimeter's serial output is on.
4. Set the level until the square is clear. Set the volts per division for channel 1 as in
   {{ ref("scope-controls/vertical", "Volts per division") }}, so that the square fills about half the screen.
{% if board.id == "zt706s" %}
   On this model the level is an amplitude in volts. Open the Params panel and set the Amplitude row, as in
   {{ ref("generator/level-module", "Output level") }}.
{% else %}
   On this model the level is a range of DAC codes, and the volts the Params panel shows for it are an estimate. Choose a
   level as in {{ ref("generator/level-dac", "Output level") }}, and look at the wave on the screen.
{% endif %}
5. Count how many divisions tall the square is on channel 1, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.
   Multiply that count by the volts per division you set. The result is the level this circuit receives.{% if board.id == "zt706s" %} One ZT-706S set to a sine of {{ board.observed.generator_sine.setting }} read {{ board.observed.generator_sine.peak_to_peak }} peak to peak on another instrument; the amplitude on the screen is the module's nominal figure ({{ ref("generator/level-module", "Output level") }}), so use channel 1's own reading below.{% endif +%}

### Watch the capacitor charge

1. Set channel 2 to the same volts per division as channel 1.
2. Set the time per division so that one half of the square wave fills the screen, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}.
3. Trigger on channel 1, as in {{ ref("scope-trigger/edge", "The edge trigger") }}.
4. Channel 2 rises along a curve toward the top of the square, and falls when channel 1 falls.
5. Put one cursor on the rising edge of channel 1, and the other on the point where channel 2 has climbed
   {{ c.one_tau_share }} of the way up, as in {{ ref("scope-measure/cursors", "Cursors") }}. The time between them is
   one time constant, which should be {{ c.tau }}.
6. Move one cursor to the point where channel 2 has climbed a tenth of its height, and the other to nine tenths. The time
   between them is the rise time, which should be {{ c.rise }}.
7. Five time constants after the edge, channel 2 looks level with the top of the square. By then it has reached
   {{ c.five_tau_share }} of its height, too close to the top to put a cursor on.

{{ figure("rc-step-charge", "An expected trace: channel 2 charging through R1 after the step, with one time constant and the rise time from a tenth to nine tenths marked. Drawn, not captured.") }}

| What | Worked out from the parts |
| --- | --- |
| Time constant: channel 2 reaches {{ c.one_tau_share }} of its height | {{ c.tau }} |
| Rise time: from a tenth to nine tenths of its height | {{ c.rise }} |
| Highest square frequency | {{ c.square_max }} |

A ceramic capacitor can be {{ t.tolerance }} away from its printed value, so the time you measure can differ by about that
much.

### Trigger and keep the picture

1. Try a rise-time trigger on channel 2, as in {{ ref("scope-trigger/advanced", "Rise/fall time") }}. Set the slope to
   {{ says("Rise") }}, and {{ says("Source") }} to {{ says("CH2") }}. Set the {{ says("Low level") }} at a tenth of its
   height and the {{ says("High level") }} at nine tenths, and, on the panel's {{ says("Timing") }} page, {{ says("Time") }} to {{ says("More than") }} with a
   {{ says("Lower limit") }} a little below the rise time you measured. Then set {{ says("Source") }} back to
   {{ says("CH1") }} and the type to the edge trigger.
2. Read the frequency of channel 1 in {{ ref("scope-measure/readouts", "Automatic measurements") }}. It should match
   {{ c.square }}.
3. To keep the picture, save a screenshot, as in {{ ref("files/screenshots", "Screenshots") }}, or save the waveform
   for a spreadsheet, as in {{ ref("files/captures", "Saving waveforms") }}.

### When it goes wrong

- **Channel 1 shows a square wave of a frequency you did not set.** The generator's output may be off. With the output
  off, a square on channel 1 is the reference, not your wave: switch the output on and check that it reads
  {{ says("On") }}. See {{ ref("generator/background", "Keeping the output on") }}. With the output off, no square at all
  is normal when the {{ says("1 kHz reference") }} setting is off, the oscilloscope is not in use, a zero calibration runs, or the
  multimeter's serial output is on.
- **Channel 2 is the same as channel 1 at every frequency.** C1 is not connected. One leg must be in row B and the
  other in row C.
- **Channel 2 is flat.** R1 and C1 do not meet in one row, or a ground clip is not on row C. If the output is off,
  a flat channel 2 can be normal when the {{ says("1 kHz reference") }} setting is off, the oscilloscope is not in use, a zero
  calibration runs, or the multimeter's serial output is on. Switch the output on before you look for a fault.
- **The curve slides across the screen.** The trigger is not on channel 1. Set the edge trigger as in step 3 of
  "Watch the capacitor charge".
- **The picture is ten times too large or too small.** The probe switch does not match the setting on the instrument.
  See {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
{% if board.id != "zt706s" %}
- **The edges are stepped.** Unless the Square out row says {{ says("PWM always") }}, this frequency is made from DAC
  samples. The row changes only with the Dedicated level. See {{ ref("generator/level-dac", "Output level") }}.
{% endif %}

::: {.callout .try}
Replace **R1** with a larger resistor from the resistor pack. If the oscilloscope is showing, press {{ key("MODE") }} for the meter
first. Then follow the steps in
{{ ref("bench/safe", "Stay safe while you build") }}: unclip the generator's signal lead, push another resistor of
{{ c.drain_r }} into the two rows that C1's legs are in, leave it there for at least {{ c.drain_wait }}, and, with both leads lifted, select DC volts and check the three things in
{{ ref("dmm-first/battery#check", "Measure a battery") }}, clip the black lead on the ground row and then the red lead on C1's row,
and check that C1 reads close to 0 V. Lift the meter leads and press {{ key("MODE") }} to go back to the scope.
Then change R1, check the wiring against the drawing, connect the generator last, and work out the new time constant first, before you measure the time to reach
{{ c.one_tau_share }} again. To put R1 back, do the same steps first: unclip the generator's signal lead, push a resistor of
{{ c.drain_r }} into the two rows that C1's legs are in, and leave it there for at least {{ c.drain_wait }}, check with DC volts that C1 reads close to 0 V, lift the leads, then
change R1 back, check the wiring against the drawing, connect the generator last, and press {{ key("MODE") }} to go back to the scope.
:::

**Read more.** {{ book("rc-step") }}.
