{#! sources: circuits/circuits.yml (tank); tools/circuits.py (tank_facts); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: generator/background, generator/waveforms, generator/level-dac, generator/level-module, scope-first/auto-setup, scope-controls/horizontal, scope-bode/run, scope-measure/cursors, scope-measure/readouts, scope-measure/math-fft, scope-trigger/edge, dmm-functions/resistance; release:v0.23.12 !#}
{% set c = circuits["tank"].facts %}
A coil and a capacitor together prefer one frequency. A signal at that frequency passes through best;
a signal at any other frequency is held back. The pair also rings. A sudden change sets it swinging at
that same frequency, and the swing dies away.

**What it teaches.** The frequency at which a coil and a capacitor pass a signal best, how to find it
with a sweep, what the resistor in front of them does to the peak, and what ringing looks like. A real
coil has wire resistance, which lowers and widens the peak.

{{ circuit("tank", "A coil and a capacitor after a resistor. The generator's signal goes in at the left. Channel 1 shows what goes in, and channel 2 shows the coil and the capacitor together.") }}

### What you need

{{ bom("tank") }}

You also need both probes and the two clip leads from the kit, which hold the meter's tips on the coil (see {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}). How the generator joins the circuit is in {{ ref("practice/building#generator", "How to build a circuit") }}.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. The coil
has two wire leads, one at each end. Before you fit a part, follow {{ ref("bench/safe", "Stay safe while you build") }}:
no supply connected and the generator's signal lead unclipped.

1. Measure the coil's resistance with the multimeter, as in {{ ref("dmm-functions/resistance", "Resistance") }}. Push the coil's two
   leads into two free rows. Lift both meter
   leads, then select {{ says("Resistance") }}, and check the three things: the top left names resistance, the unit beside the number is Ω, and
   the hint at the top reads {{ says("COM+V") }}. Connect black to COM first, then red to the VΩHz jack. Clip the black lead on the row of one coil lead and the red lead on the row of the other, as {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} says. Note the reading, then lift both clips, and take the coil out. A small kit coil is about
   {{ c.coil_resistance }}, and the figures below are for one. Small coils vary, so yours is the one that counts.
   A coil with less resistance rings longer and peaks higher.
2. Push **R1** into the breadboard with its two legs in two different rows. Call the row of its left leg
   the input row, and the row of its right leg the middle row.
3. Push one lead of **L1** into the middle row and the other into the ground row.
4. Push the two legs of **C1** the same way: one into the middle row, one into the ground row. **C1** is a
   ceramic capacitor, so either way round is right.
5. Clip the channel 1 probe to the input row, and the channel 2 probe to the middle row.
6. Clip **both** ground clips to the ground row. Check all the wiring against the drawing.
7. Last, connect the generator to the circuit as in {{ ref("practice/building#generator", "How to build a circuit") }}: its signal to the point marked GEN, its ground to the ground row. The generator's signal lead goes on last, after everything else is in place.

The generator is this circuit's only source, so R1 is the only limit on what flows through its output. The coil joins the middle row to the ground row by its wire resistance, {{ c.coil_resistance }} for a small kit coil. The generator's steady level, its average, therefore drives {{ c.dc_current_per_volt }} through R1 and the coil for each volt of that average, and the most the output can ever give is {{ c.gen_bound_per_volt }} for each volt of its highest level, over R1. 

### Measure it

If the meter is still on the screen, lift its leads and press {{ key("MODE") }} to go back to the scope.

1. Set the generator to a sine wave, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and
   switch its output on. Check that the output reads {{ says("On") }} on the generator screen, and that its symbol shows
   in the top bar of the oscilloscope, as in {{ ref("generator/background", "Tell whether the output is on") }}.
   Then look at channel 1 first: its height and shape are what the generator really puts out, whatever
   its screen says.
{% if board.id == "zt703s" %}
   On the ZT-703S, the level is a range of DAC codes, and the volts shown for it are an estimate; see
   {{ ref("generator/level-dac", "The level on the ZT-703S") }}.
{% else %}
   On the ZT-706S, the amplitude is set in volts; see
   {{ ref("generator/level-module", "The amplitude on the ZT-706S") }}.
{% endif %}
2. Set the frequency to {{ c.resonance }}. Let the oscilloscope find the picture, as in
   {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}. One cycle takes {{ c.period }}, so
   choose a time per division that fits several cycles across the screen, as in
   {{ ref("scope-controls/horizontal", "Time per division") }}.
3. Compare channel 2 with channel 1. At resonance, channel 2 is about {{ c.peak_share }} of channel 1 for that
   coil, because the coil's wire resistance takes some of the signal. Read both heights with
   {{ ref("scope-measure/readouts", "Automatic measurements") }}. Your own ratio is the gain at this frequency.
4. Move the frequency to {{ c.tenth }}, then to {{ c.ten_times }}. Compare channel 2 each time. It falls
   on both sides of the peak, to about {{ c.tenth_share }} of channel 1 at {{ c.tenth }} and about {{ c.ten_times_share }} at {{ c.ten_times }}.

### Measure it in one sweep

Three points show a peak. A Bode plot measures many frequencies in turn and draws the whole curve.

1. Leave the circuit as it is and run the analyzer, as in {{ ref("scope-bode/run", "Running a sweep") }}. The peak is
   narrow, so set {{ says("Points/decade") }} to its largest choice, and Start and Stop close around the peak, for example
   {{ c.sweep_start }} and {{ c.sweep_stop }}. Use {{ c.sweep_wide }} as the stop if the two 3 dB points are not both inside. With few points the two 3 dB
   points are found less exactly.
2. Read the curve from left to right. It rises to a peak and falls on both sides.
3. The peak is at {{ c.resonance }}, for these parts. For an ideal coil, with no wire resistance, Q is about
   {{ c.q_ideal }}, and the peak is about {{ c.bandwidth_ideal }} wide between the two points where it has
   fallen by 3 dB. With the {{ c.coil_resistance }} coil, Q is about {{ c.q_real }} and the width about
   {{ c.bandwidth_real }}. Quote a width only when both 3 dB points are inside the sweep. Your coil may differ: measure the peak, and use your own
   figures.

{{ figure("tank-response", "Expected: channel 2 as a share of channel 1 against frequency, on a log scale, low far below and far above the resonance and rising to a peak at it. The dashed line marks the width of the peak. Worked from the kit's values, not measured.") }}

### See the ringing

1. Set the generator to a square wave, as in {{ ref("generator/waveforms", "Waveform and frequency") }}.
   Set {{ says("Duty") }} to 50 %, as in {{ ref("generator/waveforms", "Set the duty of a square wave") }}: the instrument keeps a duty you set for another circuit, and with another duty the edges you need may not be there.
   Set its frequency to {{ c.tenth }}, so that each edge has time to ring out. Look at channel 1 first.
2. Hold the picture still with the edge trigger on channel 1, as in
   {{ ref("scope-trigger/edge", "The edge trigger") }}.
3. Look at channel 2 at the sharp edges. After each edge it swings at {{ c.resonance }}, and the swing dies
   away. A real coil damps the swing, so you may see only a few swings, perhaps just one or two.
4. Use the cursors, as in {{ ref("scope-measure/cursors", "Cursors") }}, to measure the time of one swing,
   and check that it matches the period above.
5. Take the FFT of channel 2, with its source set to channel 2, as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}. The strongest lines sit near {{ c.resonance }}, the
   frequency the pair rings at, though not exactly on it. A short picture gives a broad spectrum.

{{ figure("tank-ring", "Expected: channel 2 just after a rising edge of the square, swinging at the resonance and dying away within a few periods to the small steady drop across the coil's wire. Worked by stepping the circuit's equations, not measured.") }}

### When it goes wrong

Before you check any lead or part, disconnect every supply the drawing shows, as in {{ ref("bench/safe", "Stay safe while you build") }}.

- **Channel 2 is the same height as channel 1 at every frequency.** Neither L1 nor C1 is connected to the
  middle row. Check that both of their leads are in the middle row and in the ground row.
- **Channel 2 is flat.** The middle row is joined to the ground row, or R1 is not connected to the
  generator. Check the output first: with it off, the 1 kHz reference can reach channel 2 through R1, and that is not the tank.
- **The peak is not at {{ c.resonance }}.** The coil and the capacitor are not exact, so the peak can sit
  well away from the figure. Find the peak and use it. The figure is a guide.
- **Channel 1 is a square wave, not your sine.** The generator's output is off. While the oscilloscope is in use and the
  output is off, the instrument puts a 1 kHz square on the generator's signal terminal, unless
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. That square is the reference,
  not your signal. Switch the output on, and check the top bar again, as in step 1 of the measurements.

::: {.callout .try}
Before each swap, follow {{ ref("bench/safe", "Stay safe while you build") }}: disconnect every supply the drawing
shows, and check with DC volts that the points you touch read close to 0 V. Swap R1 for the {{ c.big_r1 }} resistor from the same pack: the peak should come to about {{ c.big_peak_share }} of channel 1, with a Q of about
{{ c.big_q }}. Then do the same before you swap in the {{ c.small_r1 }} one, which should give about {{ c.small_peak_share }} and a Q of about
{{ c.small_q }}, and compare. When you put R1 back, do the same, then check the wiring against the drawing and connect
the generator last, as in step 7.
:::

**Read more.** {{ book("tank") }}.
