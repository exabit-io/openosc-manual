{#! sources: circuits/circuits.yml (opamp); tools/circuits.py (opamp_facts: gain and bias from the parts; the top from the data sheet's gain bandwidth; the low corner from the two capacitors and the bias resistors); circuits/parts.yml (u-opamp: Texas Instruments data sheet SLOS068AB); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/waveforms, generator/background, generator/level-dac, generator/level-module, dmm-functions/dc-voltage, scope-controls/vertical, scope-measure/readouts, scope-measure/math-fft, scope-bode/run, scope-first/probe !#}
{% set c = circuits["opamp"].facts %}
{% set x = ex("ohm-loop-10k") %}
{% set l = ex("ds-lm358") %}
{% set g = ex("ds-zoyi-zt706s") %}
An op-amp is a chip with two inputs and one output. Two resistors around it decide how much bigger its output
is than its input, and here the wave comes out about {{ c.gain }} times bigger, the same way up. The chip runs
from one battery, so the wave rides on a middle level, half the supply.

**What it teaches.** How two resistors set the gain of an op-amp, why a single supply needs a bias at half its
voltage and how a capacitor passes a wave and blocks the steady level.

{{ circuit("opamp", "A non-inverting op-amp amplifier on one supply. The generator's signal is made smaller by R5 and R6, and reaches the plus input through C1. Channel 1 shows the reduced signal, and channel 2 shows the output.") }}

### What you need

{{ bom("opamp") }}

You also need both probes and the multimeter.

The LM358 holds two op-amps; this circuit uses one. Tie off the other, as step 6 of the build shows.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push the LM358 across the gap in the breadboard, its leads counted as {{ ref("chips/pins", "How the leads of a chip are counted") }} says.
   The sheet's pin table is {{ l.pins }} ({{ l.pins_condition }}, page {{ l.pins_page }}).
2. Join pin 8 to the supply row, and pin 4 to the ground row. Push **C3** between the supply row and the ground row.
3. Push **R3** from the supply row to a free row, the bias row, and **R4** from the bias row to the ground row.
   Join the bias row to pin 3.
4. Push **C1** in with its plus leg in the bias row and its minus leg in a free row, the input row. Push **R6**
   from the input row to the ground row. Push **R5** with one leg free for the generator and the other in the
   input row.
5. Push **R2** from pin 1 to pin 2. Push **R1** from pin 2 to a free row, and **C2** from that row to the ground
   row, with its plus leg in R1's row.
6. Tie off the second op-amp: join pin 7 to pin 6, and join pin 5 to the bias row. Its output then follows
   its own input, which is held at the middle, so it sits still.
7. Clip the channel 1 probe to the input row, where R5, R6 and C1 meet. Clip the channel 2 probe to pin 1.
   Clip **both** ground clips to the ground row, and connect the generator's ground there too.
8. Check every wire against the drawing.
9. Connect the battery: its red wire to the supply row, and its black wire to the ground row.
10. Last, connect the generator's signal lead to the point marked GEN, the free leg of R5, as in
    {{ ref("practice/building#generator", "How to build a circuit") }}.

The generator's lead meets R5, and C1 follows it, so no steady voltage of the circuit has a path to the generator's output.
The most that could flow through the output, with C1 shorted, is the supply's {{ x.volts }} over R5's {{ x.ohms }}:
{{ x.current }}.

The manufacturer's manual for the ZT-706S says of the generator's output: "{{ g.generator_output }}" (page {{ g.generator_output_page }} of its PDF). The ZT-703S manual does not mention it. We have no figure for the output's resistance, or for the current it can take. In this circuit the generator's lead goes on last and comes off first, and the order keeps C1's charge from passing through the output in either direction. The figures that follow are the circuit's own charge, worked from the parts with the output at rest and its own resistance left out. On connection, with the battery on and the lead already clipped on, C1 would charge through R5 and the output: up to {{ c.charge_peak }}, for about {{ c.charge_five }}. On disconnection, with the battery off and the lead still on, C1 would empty back through R5 and the bias resistor: up to {{ c.empty_peak }}, over in about {{ c.empty_five }}. We have no figure for the chip's own input with its supply off, and these figures leave it out. {% if board.observed is defined %}The instrument's own 1 kHz square is a further current: it is on the signal terminal while the output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off, and at the height read once on one ZT-706S ({{ board.observed.probe_reference.peak_to_peak }}) it would drive about {{ c.reference_peak }} through R5 while it is high, worked as one step across R5 with R6 and the bias resistors behind C1.{% else %}The instrument's own 1 kHz square is a further current: it is on the signal terminal while the output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. We have no reading of its height on this model, so we give no figure.{% endif +%}

### Measure it

1. Set both probes to X1, and the channels to match, as in
   {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}: at X10, channel 1's small wave is hard to
   read. Set both channels to AC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}. Set
   channel 1 to {{ c.ch1_division }} per division and channel 2 to {{ c.out_division }} per division, as in
   {{ ref("scope-controls/vertical", "Change the volts per division") }}.
2. Set the generator to a sine wave of {{ c.f_test }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}.
   {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and the manufacturer gives
   no voltage for it. Start with Low. See {{ ref("generator/level-dac", "Output level") }}.
   {% else %}The ZT-706S sets its amplitude in volts, and the amplitude is nominal on this model. R5 and R6 make the
   signal about {{ c.reduction }} times smaller, so start with an amplitude of about {{ c.gen_start }}. See
   {{ ref("generator/level-module", "Output level") }}.
   {% endif %}Switch the output on. Trigger on channel 1, with the level inside its wave, as in
   {{ ref("scope-trigger/edge", "Set up an edge trigger") }}.
3. Look at channel 1 first. It is the reduced signal, the wave going into pin 3. Read its peak-to-peak height, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}, and adjust the generator while you read it, until it is
   about {{ c.ch1_target }} peak to peak; it need not be exact.
   {% if board.id == "zt703s" %}On the ZT-703S, change the Amplitude row on the Params panel a step at a time: the
   level then reads Custom. If you cannot get close, use the figure channel 1 reads. If a wave runs off the grid, give its channel more volts per
   division.
   {% endif %}
4. Look at channel 2. The output sits on the middle level, about {{ c.bias }}, and it is the same shape as channel 1,
   the same way up. AC coupling takes the middle level out of the picture, so the wave sits on the zero line.
   Read its peak-to-peak height. It should be about {{ c.gain }} times what channel 1 reads: for {{ c.ch1_target }} in,
   about {{ c.out_expected }} out. Keep it under about {{ c.out_limit }} peak to peak.
5. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC volts
   as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Put the black lead on the ground row. Then touch the red
   lead to pin 3 and to pin 1. Both should read about {{ c.bias }}. Lift both leads and press {{ key("MODE") }} to go
   back to the scope.
6. Run a Bode plot as in {{ ref("scope-bode/run", "Running a sweep") }}. The low end of the response is about
   {{ c.low_cutoff }}, so set Start below it. The top depends on which LM358 you have. Texas Instruments gives a
   typical gain-bandwidth of {{ c.gbw }} for its LM358 and {{ c.gbw_b }} for its LM358B: at this gain, a top of
   about {{ c.bandwidth }} or {{ c.bandwidth_b }}. Other makers' parts differ. Set Stop well above the higher
   figure, and keep the level small. On the curve, find where the gain has fallen 3 dB below its flat part. That
   is your chip's top.
7. Show the spectrum of channel 2 as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}. With a small level, the
   output shows one line at the input's frequency. Extra lines mean the output is distorted.

{{ figure("opamp-trace", "Expected, each channel on its own scale: the small input on channel 1 above, and the output on channel 2 below, in step with it and taller. Drawn from the circuit's numbers, not measured.") }}

### Before you change anything

C2 can stay charged after the battery is off. So before you move a part or a wire, follow
{{ ref("bench/safe", "Stay safe while you build") }}, and for C2 push a spare {{ c.drain_r }} resistor from
the row where R1 and C2 meet to the ground row. Leave it there for at least {{ c.drain_wait }}, and take it out. If the
oscilloscope is showing, press {{ key("MODE") }} for the multimeter, and check on DC volts that C2 reads close to 0 V.
Lift the meter leads before you make the change. When you have made it, check the circuit against the drawing, connect the battery and, last, the generator's
signal lead.

### When it goes wrong

For the DC volts readings below, set up the meter as in step 5 of Measure it, with the supplies on. Each time you have used the meter, lift its leads and press {{ key("MODE") }} to go back to the scope.

- **The chip gets warm.** A chip taking far more current than it should can get hot enough to burn. Unclip the generator's signal lead and take the battery off at once, and touch the chip only
  after it has cooled. Then follow "Before you change anything" above, and check that its notch is at the top and that
  pins 8 and 4 are on their rails.
- **Channel 1 is flat.** The output is off with
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} switched off, or the signal lead is not on
  the terminal or not on R5.
- **Channel 2 shows no wave, and pin 1 reads near 0 V or near the supply on DC volts.** The output is stuck at a
  rail: the chip is the wrong way round, pin 8 or pin 4 is not on its rail, or pin 2 is not joined to R1 and R2.
  Check pin 8 on DC volts: it should read the battery's voltage.
- **Channel 2 shows a 1 kHz square, not your sine.** The generator's output is off, and the chip is amplifying the
  1 kHz reference: not a fault. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 1 shows the wave, channel 2 does not, and pin 1 reads about {{ c.bias }} on DC volts.** C1 is not in, so
  the input gets no signal.
- **The tops of channel 2 are flat.** The divider should keep the input small, so check R5 and R6 against the
  drawing.
- **The output drifts after power-on,** while C2 charges.

::: {.callout .try}
Unclip the generator's signal lead and take the battery off, and empty C2 as under "Before you change anything"
above. Lift the meter leads, replace R2 with a plain wire and check the circuit. Press {{ key("MODE") }} to go back to
the scope, then connect the battery and, last, the generator's lead. The op-amp now copies its input at the same size,
which is how a follower works. Give channel 2 the same volts per division as channel 1, and compare the two. To put R2
back, go through the same steps.
:::

**Read more.** {{ book("opamp") }}.
