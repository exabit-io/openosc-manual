{#! sources: circuits/circuits.yml (rectifier); tools/circuits.py (rectifier_facts, one exact ripple form); book: The Art of Electronics, third edition, cited through book() and read for the citation, nothing copied; this manual: generator/waveforms, generator/level-dac, generator/level-module, generator/background, scope-first/auto-setup, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/math-fft, dmm-functions/dc-voltage, dmm-functions/ac-voltage !#}
{% set c = circuits["rectifier"].facts %}
A rectifier passes only one direction of a wave. A diode lets through the part of each cycle that pushes the
right way, and a capacitor holds the peak between those parts. What comes out is a nearly steady level with a
small wobble on it. The wobble is called ripple.

**What it teaches.** How a diode and a capacitor make a steady level from a wave, and how to measure ripple.

{{ circuit("rectifier", "A rectifier and its smoothing capacitor. The generator's signal goes through the diode. Channel 1 shows the signal that goes in, and channel 2 shows the level that comes out, across the resistor and the capacitor.") }}

### What you need

{{ bom("rectifier") }}

You also need both probes and the multimeter.

### Build it

How a breadboard joins its holes is in {{ ref("practice/building", "How to build a circuit") }}.

1. Push **D1** into the breadboard with its two legs in two different rows. It has a stripe at one end.
   The stripe is the cathode: put the stripe end in the output row, which also holds R1 and C1.
2. Push **R1** in with one leg in the output row and its other leg in the ground row. The ground row is
   another free row.
3. Push **C1** in with its plus leg in the output row and its minus leg in the ground row. The minus leg
   is the one beside the stripe on the can.
4. Connect the generator to the circuit as in {{ ref("practice/building", "How to build a circuit") }}: its signal to the point marked GEN, its ground to the ground row. The point marked GEN is the free leg of D1, the one without the stripe.
5. Clip the channel 1 probe to the free leg of D1, and the channel 2 probe to the output row. Clip
   **both** ground clips to the ground row.

### Measure it

1. Set the generator to a sine wave of {{ c.f_fast }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, switch its output on, and let
   {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }} find the picture.
2. Set the level. {% if board.id == "zt703s" %}The ZT-703S level is a profile with no measured voltage. Use
   Dedicated, not Low, which gives less swing. See {{ ref("generator/level-dac", "Output level") }}.
   {% else %}The ZT-706S amplitude is set in volts, and it is nominal. If channel 2 stays low, set it higher.
   See {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
3. Look at channel 1 first. It is the only check of the level you have. Find its zero line. If the wave sits
   above it, there is no negative half to block, but the capacitor still holds the peaks, and the wobble still
   appears.
4. Set both channels to DC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}, so the
   steady level stays on the screen. Set the time per division so that a few cycles fill the screen, as in
   {{ ref("scope-controls/horizontal", "Change the time per division") }}: one cycle at {{ c.f_fast }} lasts
   {{ c.period_fast }}.
5. Look at channel 2. It is a steady level with a small wobble, lower at the top than channel 1, because the
   diode takes off part of each peak. Measure the wobble with the readouts, as in
   {{ ref("scope-measure/readouts", "Choose the readouts") }}: read channel 2's {{ says("Vpp") }} and its
   {{ says("Top") }}, and divide the first by the second. At {{ c.f_fast }} it should be about {{ c.ripple_fast }}
   of the peak.
6. Set the generator to a sine wave of {{ c.f_slow }} and look at channel 2 again. One cycle now lasts
   {{ c.period_slow }}, and the output falls a long way between its peaks. The wobble should be about
   {{ c.ripple_slow }}. Expect your measured figure to come out a little lower than the calculation.
7. Set the generator back to a sine wave of {{ c.f_fast }}. Show the spectrum of channel 2 as in
   {{ ref("scope-measure/math-fft", "MATH and FFT") }}, with channel 2 as its source. The wobble shows as a line at
   {{ c.f_fast }}.
8. Press {{ key("MODE") }} to get the multimeter, and set it to DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}. The red lead goes to the output row, and the black lead
   to the ground row. Its reading should be close to the level of channel 2.
9. Press {{ key("F1") }} again for AC volts, as in {{ ref("dmm-functions/ac-voltage", "How to measure") }}. Move the
   red lead to the input row. The reading is the input's RMS, which is well below its peak.

These figures are estimates for this half-wave rectifier, which discharges once in each cycle.

### What the wobble is

While the diode is off, the load drains the capacitor. The time constant is {{ c.tau }}, and in one time
constant the output falls to {{ c.decay_tau }} of its peak.

::: {.callout .try}
Put a larger electrolytic capacitor from the same pack in place of C1, with the same legs, and measure the
wobble at {{ c.f_fast }} again. It is smaller.
:::

### When it goes wrong

- **Channel 2 is far lower than channel 1, or below zero.** D1 is the wrong way round. Switch the output off
  first, then turn D1 round, so its stripe is on the output row.
- **Channel 1 shows a square wave at 1 kHz, not your sine.** The generator's output is off, and the screen is
  sending its test square. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 2 is well below the top of channel 1.** The diode is a silicon one (1N4148 or 1N4007), or the level
  is low. {% if board.id == "zt703s" %}Use Dedicated, not Low.
  {% else %}Raise the amplitude.
  {% endif %}
- **The DC reading is close to zero.** The meter is on AC volts. AC volts block a steady level, so the output
  reads nearly nothing. Use DC volts for the output.
- **The output falls a long way between its peaks at {{ c.f_slow }}.** That is the wobble at a low frequency,
  not a fault. See step 6 of the measurement.
- **The electrolytic gets warm.** It is the wrong way round. Turn it the right way.

The numbers are exact only as far as the parts are: a resistor is within a hundredth of its value, but an
electrolytic can be a fifth away. {% if board.id == "zt703s" %}The ZT-703S level is a caption and has not been
measured, so the peak of channel 1 is the only measure of the level you have.
{% else %}The ZT-706S amplitude is nominal, so the peak of channel 1 is the only measure of the level you have.
{% endif %}

**Read more.** {{ book("rectifier") }}.
