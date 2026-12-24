{#! sources: circuits/circuits.yml (rectifier); tools/circuits.py (rectifier_facts: the ripple from one exact form; the seen_* figures are calculated from the generator height seen on one ZT-706S instrument); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/waveforms, generator/level-dac, generator/level-module, generator/background, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/math-fft, scope-first/probe, dmm-functions/dc-voltage, dmm-functions/ac-voltage, practice/building, dmm-first/battery, settings/device/power/generator-reference !#}
{% set c = circuits["rectifier"].facts %}
{% set tr = ex("tol-10k") %}
{% set tcn = ex("tol-104") %}
A diode lets through only one half of each cycle, and a capacitor holds the voltage between the peaks. A series
capacitor, C2, first removes the generator's steady part. The small wobble left is called ripple.

**What it teaches.** Half-wave rectification, centring a wave, and ripple.

{{ circuit("rectifier", "A rectifier with a series capacitor. The generator's wave goes through R3, C2 and the diode. C2 is drawn the way it goes for a positive average of the generator's wave: step 4 of Build it can turn it round. Channel 1 shows the wave at the diode's input, and channel 2 shows the output across R1 and C1.") }}

### What you need

{{ bom("rectifier") }}

You also need both probes and the multimeter.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. Take the supply away
before you push a part in or move a wire: see {{ ref("bench/safe", "Stay safe while you build") }}.

::: {.callout .safety}
An electrolytic capacitor connected the wrong way round passes current and is damaged, and with a strong source it can
burst. C2 is one, and it has a plus leg. Here the generator limits the current, to a figure we do not have, and R3 bounds
it at {{ c.gen_bound_per_volt }} for each volt of the generator's highest level. Steps 1 to 5 find which way round C2 goes before it is fitted.
:::

1. Push **R3**, {{ c.series_ohms }}, into the breadboard with its two legs in two different rows. The generator's lead will
   join one leg of it: that leg is the point marked GEN. R3 is the resistor in series with the generator.
2. Clip the channel 1 probe to the GEN leg of R3. Clip **both** ground clips to the ground row, and connect the generator's
   ground there too.
3. Last, connect the generator's signal lead to GEN, as in {{ ref("practice/building#generator", "How to build a circuit") }}.
   Set a sine wave of {{ c.f_fast }}, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
   {% if board.id == "zt703s" %}On the ZT-703S, choose the {{ says("High") }} profile, as in
   {{ ref("generator/level-dac", "Output level") }}.
   {% else %}On the ZT-706S, set the amplitude {% if board.observed is defined and board.observed.generator_sine is defined %}to {{ board.observed.generator_sine.setting }}{% else %}high{% endif %}, as in
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}Set channel 1 to DC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}, and read its
   {{ says("Avg") }} readout, as in {{ ref("scope-measure/readouts", "Choose the readouts") }}.
4. C2's plus leg goes to the more positive side. The input row, after C2, sits a little below zero, because the diode takes
   current only from the upper half of the wave: by {{ c.shift_ratio }} times the output.
   {% if board.id == "zt703s" %}If the reading is more negative than {{ c.shift_ratio }} times the output's height, the plus leg goes to the input row.
   Otherwise it goes to R3. On the ZT-703S nobody on this project has measured where the wave sits. The firmware drives that output from a
   converter's pin and a timer's pin, which cannot go below zero, but what the board does after the pin we do not know.
   {% else %}If the reading is above {{ c.turn_avg }}, the plus leg goes to R3. Below it, the plus leg goes to the input row.
   {% if board.observed is defined and board.observed.generator_sine is defined %}On the ZT-706S our one reading, on one instrument, is that the wave stands on the
   zero line, at {{ board.observed.generator_sine.lowest }} at its lowest, so the reading should be positive.{% endif %}
   {% endif +%}
5. Unclip the generator's signal lead from GEN. Switching the output off is not enough: while the oscilloscope
   is in use, the instrument can still put a 1 kHz square on the signal terminal, unless
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
6. Push **C2** in with one leg in the row of R3's other leg and the other leg in the input row, its plus leg where step 4
   said.
7. Push **R2** from the input row to the ground row.
8. Push **D1** in with its anode in the input row, and its stripe end, the cathode, in the output row, another
   free row.
9. Push **R1** from the output row to the ground row, and **C1** from the output row to the ground row. C1 is
   ceramic: it has no plus side.
10. Clip the channel 2 probe to the output row. Check every wire against the drawing.
11. Last, connect the generator's signal lead to GEN again, as in step 3.

R3 is in series with the generator's output, and it bounds every current through it: for each volt of the generator's
highest level, {{ c.gen_bound_per_volt }}. C2's charge, once, flows through R3 and R2.

Check before you go on: C2's plus leg is where step 4 said.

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
3. Channel 1 is on GEN: the generator's wave before R3 and C2.
   {% if board.id == "zt703s" %}On the ZT-703S, the level of the wave was read in step 3 of Build it.
   {% else %}On the ZT-706S it should stand on the zero line and not go below it.
   {% endif %}
   Move the probe to the input row, after C2: the wave is now centred on the zero line, or a little below it,
   because the diode takes current only from its upper half.
   {% if board.observed is defined and board.observed.generator_sine is defined %}Calculated for the
   {{ c.seen_pp }} peak to peak seen on one instrument, the shift below the zero line is about {{ c.seen_shift }}.
   {% endif %}
4. Unclip the generator's signal lead from the point marked GEN. Switching the output off is not enough: while the oscilloscope
   is in use, the instrument can still put a 1 kHz square on the signal terminal, unless
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
5. Discharge both capacitors. C1 empties through R1 by itself. C2 does not, once its lead is off: its free side leads nowhere.
   Push a {{ c.drain_r }} resistor across C2, one leg in each of its rows, leave it for at least {{ c.drain_wait }}, then take it out. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter.
   Select DC volts, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Connect the black lead to the ground row first, then the red lead to
   the output row, and read across C1: it should read close to 0 V. Lift both leads. Connect the black lead to the input row first,
   then the red lead to GEN, and read across R3 and C2: it should read close to 0 V. Lift both leads, and press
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
   The meter and the probes are on one circuit here, with one common: the ground row. The probes' ground clips are joined inside the instrument, and to the generator's ground. {% if board.observed is defined and board.observed.com_to_scope_ground is defined %}On one {{ board.label }}, a continuity test between COM and a probe's ground clip found {{ board.observed.com_to_scope_ground.probe_ground_clip }}, and between COM and the generator's ground terminal, {{ board.observed.com_to_scope_ground.generator_ground_terminal }}; which function was selected, and whether the instrument was on, was not recorded. One reading does not establish a joint either way{% else %}No source says whether the meter's black lead is joined to them too{% endif %}, so connect every return to the ground row and to nothing else: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

{{ figure("rectifier-trace", "The shape, expected: the wave after R3 and C2, centred a little below zero, and the output, which follows each top less the diode's drop and then falls slowly until the next top: the ripple. No heights are drawn, because the generator's level differs from board to board.") }}

### What the wobble is

While the diode is off, the load drains C1: in one time constant the output falls to {{ c.decay_tau }} of its peak.

::: {.callout .try}
If the multimeter is showing, lift both leads and press {{ key("MODE") }} for the oscilloscope. See why not every diode will do.
Before D1 comes out, repeat steps 4 and 5: unclip the generator's signal lead, since an output
marked Off can still leave the 1 kHz reference on the terminal, discharge both capacitors (for C2, push the {{ c.drain_r }} resistor across
it for at least {{ c.drain_wait }}), and check with DC volts that they read close to 0 V. Then fit a 1N5817 Schottky from the diodes pack in
place of D1, stripe to the output row, check its stripe against the drawing, and clip the generator's signal lead back on last.
Its peaks rise about {{ c.schottky_rise }}. Compare the wobble and the lowest level of channel 2 with the 1N4148's at both
frequencies, and write down what changes. To put the 1N4148 back, repeat steps 4 and 5 first, then fit it
with its stripe on the output row, and clip the lead on last.
:::

### When it goes wrong

- **With the 1N4148, channel 2 is far lower, or below zero.** D1 is the wrong way round. Before you touch D1, repeat steps 4 and
  5: unclip the generator's signal lead, since switching the output off is not enough and an output marked Off can still leave
  the 1 kHz reference on the terminal, and discharge both capacitors, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Then turn D1 so its stripe is on the output row, check the wiring,
  and clip the lead back on last.
- **Channel 1 shows a square wave where you expect your sine.** The generator's output is off, and the instrument is sending
  its 1 kHz reference square to the signal terminal. With the output off, that square is the reference, not a fault: it is
  there while the oscilloscope is in use and {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is on, and
  it is absent when that setting is off. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 2 stays near zero.** If channel 1 is flat too, nothing reaches the circuit: the signal lead is off, or the output is
  off and the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. Otherwise the peaks do not reach
  the diode's drop, about {{ c.diode_drop }}. Raise the level, as in step 1.
- **The DC reading is close to zero.** Check the three things: the top left reads {{ says("DC") }}, the unit beside the number
  is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. Use DC volts to read the mean of the output. If it stays close to zero, check the
  wiring and the way round of D1, as in the rows above.
- **The output falls a long way between its peaks at {{ c.f_slow }}.** That is the wobble at a low frequency,
  not a fault. See step 9.

The kit's resistors are {{ tr.tolerance }} (its shopping list says so); a ceramic C1 can be {{ tcn.tolerance }} off its mark, which moves the wobble. {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and we have not measured it, so the peak of
channel 1 is the only measure of the level you have.
{% else %}The ZT-706S amplitude is nominal, so the peak of channel 1 is the only measure of the level you have.
{% endif %}

**Read more.** {{ book("rectifier") }}.
