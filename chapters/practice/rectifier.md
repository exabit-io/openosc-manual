{#! sources: circuits/circuits.yml (rectifier); tools/circuits.py (rectifier_facts: the ripple from one exact form; the seen_* figures are calculated from the generator height seen on one ZT-706S instrument); book: The Art of Electronics, third edition, cited through book() and read for the citation, nothing copied; this manual: generator/waveforms, generator/level-dac, generator/level-module, generator/background, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/math-fft, scope-first/probe, dmm-functions/dc-voltage, dmm-functions/ac-voltage, practice/building, dmm-first/battery, settings/device/power/generator-reference !#}
{% set c = circuits["rectifier"].facts %}
A diode lets through only one half of each cycle, and a capacitor holds the voltage between the peaks. A series
capacitor, C2, first removes the generator's steady part. The small wobble left is called ripple.

**What it teaches.** Half-wave rectification, centring a wave, and ripple.

{{ circuit("rectifier", "A rectifier with a series capacitor. The generator's wave goes through C2 and the diode. Channel 1 shows the wave at the diode's input, and channel 2 shows the output across R1 and C1.") }}

### What you need

{{ bom("rectifier") }}

You also need both probes and the multimeter.

### Build it

How a breadboard joins its holes is in {{ ref("practice/building#holes", "How to build a circuit") }}. Take the supply away
before you push a part in or move a wire: see {{ ref("practice/building#safe", "Stay safe while you build") }}.

1. Push **C2** into the breadboard with its two legs in two different rows. Its plus leg is the one toward the
   generator. Its other leg goes into the input row.
2. Push **R2** from the input row to the ground row.
3. Push **D1** in with its anode in the input row, and its stripe end, the cathode, in the output row, another
   free row.
4. Push **R1** from the output row to the ground row, and **C1** from the output row to the ground row. C1 is
   ceramic: it has no plus side.
5. Clip the channel 1 probe to the input row, and the channel 2 probe to the output row. Clip **both** ground clips
   to the ground row.
6. Last, connect the generator to the circuit as in {{ ref("practice/building#generator", "How to build a circuit") }}: its
   signal to the point marked GEN, its ground to the ground row. The point marked GEN is the free leg of C2, the plus one.

Check before you go on: C2's plus leg faces the generator.

### Measure it

1. Set the generator to a sine wave of {{ c.f_fast }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
   {% if board.id == "zt703s" %}On the ZT-703S, choose the {{ says("High") }} profile, as in
   {{ ref("generator/level-dac", "Output level") }}.
   {% else %}On the ZT-706S, set the amplitude {% if board.observed is defined and board.observed.generator_sine is defined %}to {{ board.observed.generator_sine.setting }}{% else %}high{% endif %}, as in
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
2. Look at channel 1 first. Set both channels to DC coupling, as in
   {{ ref("scope-controls/vertical", "Open the channel panel") }}. Set channel 2's probe to X10 and the channel's probe ratio to {{ says("10:1") }}, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}: an X1 probe would load R1; X10 loads it far less.
3. Put the channel 1 probe on the free leg of C2: the generator's wave before C2.
   {% if board.id == "zt703s" %}On the ZT-703S nobody on this project has measured where it sits: note where it is before you move the probe.
   {% else %}On the ZT-706S it should stand on the zero line and not go below it.
   {% endif %}
   Move the probe to the input row, after C2: the wave is now centred on the zero line, or a little below it,
   because the diode takes current only from its upper half.
   {% if board.observed is defined and board.observed.generator_sine is defined %}Calculated for the
   {{ c.seen_pp }} peak to peak seen on one instrument, the shift below the zero line is about {{ c.seen_shift }}.
   {% endif %}
4. Unclip the generator's signal lead from the point marked GEN. Switching the output off is not enough: while the oscilloscope
   is in use, the instrument can still put a 1 kHz square on the signal terminal, unless
   {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is switched off.
5. Discharge both capacitors. C1 empties through R1 by itself. C2 does not, once its lead is off: its free side leads nowhere.
   Hold a {{ c.drain_r }} resistor across C2 for at least {{ c.drain_wait }}, then take it off. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter.
   Select DC volts, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Connect the black lead to the ground row first, then the red lead to
   the output row, and read across C1: it should read close to 0 V. Lift both leads. Connect the black lead to the input row first,
   then the red lead to the point marked GEN, and read across C2: it should read close to 0 V. Lift both leads, and press
   {{ key("MODE") }} to get the oscilloscope back.
6. Take C1 out. Check the wiring against the drawing, and clip the generator's signal lead back on to GEN. Set the time per
   division so that a few cycles fill the screen, as in {{ ref("scope-controls/horizontal", "Change the time per division") }}.
   Channel 2 shows only the upper halves.
7. Give both channels the same volts per division and the same zero line, as in
   {{ ref("scope-controls/vertical", "Change the volts per division") }} and
   {{ ref("scope-controls/vertical", "Move the wave up or down") }}. Compare the peaks. The peak on channel 2 is lower
   than the peak on channel 1 by about the diode's drop, {{ c.diode_drop }}.
8. Before you put C1 back, repeat steps 4 and 5: unclip the generator's signal lead, drain C2, and check that the output row reads close
   to 0 V. Put C1 back, check the wiring against the drawing, and clip the signal lead back on to GEN. Channel 2 is now a steady
   level with a wobble. Measure the wobble with the readouts, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}: read channel 2's {{ says("Vpp") }} and its
   {{ says("Top") }}, and divide the first by the second. At {{ c.f_fast }} it should be about {{ c.ripple_fast }}.
   The figures let C1 drain for a whole cycle. The diode refills it during part of each cycle, so expect a little less.
   {% if board.observed is defined and board.observed.generator_sine is defined %}Calculated for the same
   generator, with C1 fitted, the peaks are about {{ c.seen_input_peak }} on channel 1 and
   {{ c.seen_output_peak }} on channel 2.
   {% endif %}
9. Set the generator to a sine wave of {{ c.f_slow }} and look at channel 2. One cycle now lasts
   {{ c.period_slow }}, and the output falls a long way between its peaks. The wobble should be about
   {{ c.ripple_slow }}. Expect a little less.
10. Set the generator back to {{ c.f_fast }} and show channel 2's spectrum, as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}: the wobble is a line at {{ c.f_fast }}.
11. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. Select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Connect the black lead to the ground row first, then the red lead to the
   output row. It should read close to the level of channel 2. Then lift both leads, select AC volts, as in
   {{ ref("dmm-functions/ac-voltage", "How to measure") }}, and check that the top left reads {{ says("AC") }}, the unit beside the number is
   {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Connect the black lead to the ground row first, then the red lead to the
   input row: that is the input's RMS, well below its peak. Lift both leads again after the reading.
   The meter and the probes are on one circuit here, with one common. Never connect the meter's leads and a probe to
   two circuits at different potentials: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

### What the wobble is

While the diode is off, the load drains C1: in one time constant the output falls to {{ c.decay_tau }} of its peak.

::: {.callout .try}
If the multimeter is showing, lift both leads and press {{ key("MODE") }} for the oscilloscope. See why not every diode will do.
Before D1 comes out, repeat steps 4 and 5: unclip the generator's signal lead, since an output
marked Off can still leave the 1 kHz reference on the terminal, discharge both capacitors (for C2, hold the 10 kΩ resistor across
it for at least {{ c.drain_wait }}), and check with DC volts that they read close to 0 V. Then fit a 1N5817 Schottky from the diodes pack in
place of D1, stripe to the output row, check its stripe against the drawing, and clip the generator's signal lead back on last.
Its peaks rise about {{ c.schottky_rise }}, but it leaks backwards, so the wobble grows, and at the slow frequency channel 2 dips
below zero. How much depends on the diode and its temperature. To put the 1N4148 back, repeat steps 4 and 5 first, then fit it
with its stripe on the output row, and clip the lead on last.
:::

### When it goes wrong

- **With the 1N4148, channel 2 is far lower, or below zero.** D1 is the wrong way round. Before you touch D1, repeat steps 4 and
  5: unclip the generator's signal lead, since switching the output off is not enough and an output marked Off can still leave
  the 1 kHz reference on the terminal, and discharge both capacitors, as in
  {{ ref("practice/building#safe", "Stay safe while you build") }}. Then turn D1 so its stripe is on the output row, check the wiring,
  and clip the lead back on last.
- **Channel 1 shows a square wave where you expect your sine.** The generator's output is off, and the instrument is sending
  its 1 kHz reference square to the signal terminal. With the output off, that square is the reference, not a fault: it is
  there while the oscilloscope is in use and {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is on, and
  it is absent when that setting is off. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 2 stays near zero.** If channel 1 is flat too, nothing reaches the circuit: the signal lead is off, or the output is
  off and the {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is switched off. Otherwise the peaks do not reach
  the diode's drop, about {{ c.diode_drop }}. Raise the level, as in step 1.
- **The DC reading is close to zero.** Check the three things: the top left reads {{ says("DC") }}, the unit beside the number
  is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Use DC volts to read the mean of the output. If it stays close to zero, check the
  wiring and the way round of D1, as in the rows above.
- **The output falls a long way between its peaks at {{ c.f_slow }}.** That is the wobble at a low frequency,
  not a fault. See step 9.

A resistor is within a hundredth of its value; a ceramic C1 can be a fifth off, which moves the wobble. {% if board.id == "zt703s" %}The ZT-703S level is a caption and has not been measured, so the peak of
channel 1 is the only measure of the level you have.
{% else %}The ZT-706S amplitude is nominal, so the peak of channel 1 is the only measure of the level you have.
{% endif %}

**Read more.** {{ book("rectifier") }}.
