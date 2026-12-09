{#! sources: circuits/circuits.yml (amplifier); tools/circuits.py (amplifier_facts: a design estimate that assumes a fixed base-emitter drop and ignores base current); book: The Art of Electronics, third edition, cited through book() and read for the citation, nothing copied; this manual: generator/waveforms, generator/background, generator/level-dac, generator/level-module, dmm-functions/dc-voltage, scope-controls/vertical, scope-measure/readouts, scope-measure/math-fft, scope-bode/run, scope-first/probe !#}
{% set c = circuits["amplifier"].facts %}
A transistor can make a small wave bigger. This is the simplest amplifier that works: one transistor, a few
resistors and one capacitor. The small wave goes into the base, and a bigger copy comes out of the collector,
turned upside down.

**What it teaches.** How a transistor's base voltage sets how much current flows, why the output is inverted,
and how two resistors set the gain.

{{ circuit("amplifier", "A one-transistor amplifier. The generator's signal is made smaller by R5 and R6, then goes into the base through C1. Channel 1 shows the reduced signal, and channel 2 shows the collector, where the bigger copy comes out.") }}

### What you need

{{ bom("amplifier") }}

You also need both probes and the multimeter.

With the flat face of the 2N3904 towards you and its legs pointing down, the legs are the emitter, the base
and the collector, from left to right. Other transistors have other pins: check the part's sheet.

### Build it

How a breadboard joins its holes is in {{ ref("practice/building#holes", "How to build a circuit") }}.

1. Push **Q1** into the breadboard with its three legs in three different rows: the emitter, the base and the
   collector.
2. Push **R4** from the emitter row to the ground row.
3. Push **R3** from the collector row to a free row, the supply row. The battery's red wire joins that row last.
4. Push **R1** from the supply row to the base row, and **R2** from the base row to the ground row.
5. Push **R5** in with one leg free for the generator and the other in a free row, the input row. Push **R6**
   from the input row to the ground row.
6. Push **C1** in with its plus leg in the base row and its minus leg in the input row. C1 is an electrolytic:
   its plus leg is the longer one.
7. Connect the generator to the circuit as in {{ ref("practice/building#generator", "How to build a circuit") }}: its signal to the point marked GEN, its ground to the ground row. The point marked GEN is the free leg of R5.
8. Clip the channel 1 probe to the input row, where R5, R6 and C1 meet. Clip the channel 2 probe to the
   collector row. Clip **both** ground clips to the ground row.
9. Connect the battery last: its red wire to the supply row, and its black wire to the ground row.

### Measure it

1. Set the generator to a sine wave of {{ c.f_test }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
   {% if board.id == "zt703s" %}The ZT-703S makes its wave from a level profile, and the manufacturer gives no
   voltage for it. Start with Low. The ZT-703S has no amplitude knob: if channel 1 is much bigger than about
   {{ c.ch1_target }} peak to peak, change the profile or set Custom codes. See
   {{ ref("generator/level-dac", "Output level") }}.
   {% else %}The ZT-706S sets its amplitude in volts, and the amplitude is nominal on this model. Start with a
   small amplitude. See {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
2. Look at channel 1 first. It is the reduced signal, the wave that goes into the base. It should be about
   {{ c.ch1_target }} peak to peak.
3. Set both channels to AC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}, and give
   both the same volts per division, as in {{ ref("scope-controls/vertical", "Change the volts per division") }}.
   The collector sits at a steady level, so AC coupling keeps channel 2 on the screen.
4. Look at channel 2. It is a bigger copy of channel 1, turned upside down. Read both peak-to-peak heights with
   {{ ref("scope-measure/readouts", "Choose the readouts") }}, and divide channel 2 by channel 1. The answer is
   about {{ c.gain }}, so channel 2 should read about {{ c.out_expected }} peak to peak. Your answer will differ a
   little: the gain of a transistor varies from one part to the next.
5. Press {{ key("MODE") }} to get the multimeter, set it to DC volts as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Touch the red lead to the base row, then to the emitter
   row, then to the collector row. The black lead stays in the ground row. The base is about {{ c.base }}, the
   emitter about {{ c.emitter }}, and the collector about {{ c.collector }}. The emitter's current is about
   {{ c.current }}. Your readings will differ a little from these. Lift the leads and press {{ key("MODE") }} to go back to
   the scope.
6. Run the sweep as in {{ ref("scope-bode/run", "Run a Bode plot") }}, with the level set small first. The sweep
   {% if board.id == "zt703s" %}has its own Drive row on the ZT-703S{% else %}uses the generator's amplitude on the ZT-706S{% endif %}.
7. Show the spectrum of channel 2 as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}. With a small input, the
   output shows one line at the input's frequency.

### When it goes wrong

Before you move a part or a wire for any of these, disconnect every source and check for 0 V, as in
{{ ref("practice/building#safe", "Stay safe while you build") }}. For the DC volts readings below, set up the meter as in
step 5 above, with the supplies on. Each time you have used the meter, lift its leads and press {{ key("MODE") }} to go back to the scope.

- **Channel 1 shows a 1 kHz square where you expect your sine.** The generator's output is off, and that square is
  the {{ ref("settings/device/power/generator-reference", "1 kHz reference") }}, not a fault. Switch the output on,
  as in {{ ref("generator/background", "Keeping the output on") }}.
- **Channel 1 is flat.** The output is off with 1 kHz reference switched off, or the signal lead is not on the
  terminal or not on R5.
- **Channel 2 shows no wave, and the collector reads close to the battery's voltage on DC volts.** The transistor
  is off. Check the base on DC volts: it should be about {{ c.base }}.
- **Channel 1 shows the wave, channel 2 does not, and the collector reads about {{ c.collector }} on DC volts.** C1
  is not in, so the base gets no signal.
- **The output is not inverted.** Check the transistor's legs against the description above.
- **The transistor gets hot.** Take the battery off at once, and unclip the generator's signal lead. Do not touch the
  transistor until it has cooled. Then check which way round the battery is: its red wire goes to the supply row.
- **Channel 2 looks rounded off at the fast end of a sweep.** The probe's own capacitance can do that at a
  high collector resistance. Try the X10 setting on channel 2, as in
  {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

::: {.callout .try}
Turn the generator's level down until channel 2 is a small wave. The gain has not changed, so the output is
smaller in the same proportion as the input.
:::

**Read more.** {{ book("amplifier") }}.
