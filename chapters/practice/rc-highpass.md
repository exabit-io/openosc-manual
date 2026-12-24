{#! sources: circuits/circuits.yml (rc-highpass); tools/circuits.py (rc-highpass facts); course/examples.yml (gen-r1: the generator's level over R1; tol-10k and tol-104: the kit's resistor and ceramic capacitor tolerances); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: scope-bode/run, scope-controls/vertical, scope-trigger/edge, generator/waveforms, generator/background, scope-controls/horizontal, scope-measure/cursors, scope-measure/readouts, scope-first/auto-setup, scope-first/probe, dmm-functions/dc-voltage, generator/level-dac, generator/level-module !#}
{% set c = circuits["rc-highpass"].facts %}
{% set g = ex("gen-r1") %}
{% set tr = ex("tol-10k") %}
{% set tc = ex("tol-104") %}
A high-pass filter is the low-pass filter turned round. It lets quick changes through and holds back slow ones,
so a steady level does not come through at all.

**What it teaches.** Where to take a filter's output, why a steady level disappears, and what a sharp edge
looks like after a filter has passed it.

{{ circuit("rc-highpass", "A high-pass filter. The generator's signal goes into the capacitor. Channel 1 shows what goes in, and channel 2 shows what comes out, across the resistor.") }}

### What you need

{{ bom("rc-highpass") }}

You also need both probes, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. Take the supply away before you push a part in or move a wire: see
{{ ref("bench/safe", "Stay safe while you build") }}.

1. Push **C1** into the breadboard with its two legs in two different rows.
2. Push **R1** in with one leg in the row where one leg of C1 is, and its other leg in a free row. That
   free row is the ground of this circuit.
3. Clip the channel 1 probe to the free leg of C1, the point marked GEN. Clip the channel 2 probe to the row
   where C1 and R1 meet.
4. Clip **both** ground clips to the ground row, and connect the generator's ground there too.
5. Check every wire against the drawing.
6. Last, connect the generator's signal lead to the point marked GEN, as in
   {{ ref("practice/building#generator", "How to build a circuit") }}.

The generator's level over R1 is {{ g.current }} for each volt of it.

### Measure it at three frequencies

The cutoff frequency of these two parts is:

$$f = \frac{1}{2\pi R_1 C_1} = {{ c.cutoff | tex }}$$

Below it, the
filter holds the signal back. Above it, the signal passes.

1. Set the generator to a sine wave of {{ c.tenth }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
2. Let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}. Give both
   channels the same volts per division, as in {{ ref("scope-controls/vertical", "Change the volts per division") }}.
3. Look at channel 1 first. It is the only check of the level you have.
   {% if board.id == "zt703s" %}The volts the ZT-703S shows for its level are an estimate, and the manufacturer gives
   no voltage for it. Use Dedicated, not Low, which gives less swing. See
   {{ ref("generator/level-dac", "Output level") }}. We have no measured voltage to compare channel 1 with, so keep what it shows here for step 4.
   {% else %}The ZT-706S amplitude is set in volts, and it is nominal. If channel 2 stays small, set it higher. One ZT-706S set to a sine of {{ board.observed.generator_sine.setting }} read {{ board.observed.generator_sine.peak_to_peak }} peak to peak on another instrument; the amplitude on the screen is the module's nominal figure ({{ ref("generator/level-module", "Output level") }}), so use channel 1's own reading below.
   See {{ ref("generator/level-module", "Output level") }}.
   {% endif %}
4. Compare the two traces. At {{ c.tenth }}, channel 2 is about {{ c.share_tenth }} as high as channel 1.
   Change the generator to {{ c.cutoff }}, where it is about {{ c.share_cutoff }}, and then to
   {{ c.ten_times }}, where it is about {{ c.share_ten_times }}. Compare each time.
5. At {{ c.cutoff }}, channel 2 leads channel 1 by {{ c.lead_cutoff }}: its waves come earlier in the cycle.

### Measure it in one sweep

1. Run the analyzer, as in
   {{ ref("scope-bode/run", "Running a sweep") }}.
2. Read the curve from left to right. It starts low, rises past the cutoff and stays level. Points marked
   {{ says("low CH2") }} at the left are what the curve should show.

{{ figure("rc-highpass-bode", "An expected Bode curve of the high-pass filter: low at the left, rising past the cutoff, and level at the right. Drawn, not captured.") }}

### See the edge

A sharp edge makes the filter's output spike and then die away.

1. Set the generator to a square wave of {{ c.tenth }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and set its duty to {{ c.edges_duty }}, as in
   {{ ref("generator/waveforms", "Set the duty of a square wave") }}. The generator remembers the duty of an
   earlier exercise. At {{ c.edges_duty }}, each half-cycle is much longer than the time constant, so each edge gives
   one spike.
2. Look at channel 1 first: the square wave going in.
3. Trigger on channel 1 on the rising edge, with the level about halfway up its square wave, as in
   {{ ref("scope-trigger/edge", "Set up an edge trigger") }}, so that the picture stands still.
4. Set the time per division to {{ c.edges_division }} and the pretrigger to {{ c.edges_pretrigger }}, as in
   {{ ref("scope-controls/horizontal", "Change the time per division") }} and
   {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}. Both edges then fit on the screen.
5. Look at channel 2. At the rising edge it jumps up, and the falling edge comes {{ c.edges_apart }} later and jumps down, so you
   see one spike up and one down. Each falls back toward the level it had before.
6. For a closer look at one spike, set the time per division to {{ c.close_division }}. In one time constant the spike falls by
   most of its height.
7. Measure one spike's height, as in {{ ref("scope-measure/cursors", "Measure a height") }}, or with the
   readouts, as in {{ ref("scope-measure/readouts", "Choose the readouts") }}. Expect it to be about the whole
   step of channel 1's square wave.

{{ figure("rc-highpass-spike", "An expected trace of a square wave through the filter: channel 1 the square, channel 2 a spike at each edge, falling back toward zero. Drawn, not captured.") }}

### A steady level disappears

1. Set the generator to a sine wave of {{ c.tenth }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
2. Set both channels to DC coupling, as in {{ ref("scope-controls/vertical", "Open the channel panel") }}.
3. Compare them. {% if board.id == "zt703s" %}On the ZT-703S we have not measured the steady part of the wave, so compare the two channels as they appear on the screen.
   {% else %}Channel 1 should stand on the zero line and not go below it, and channel 2 should be centred on zero:
   the capacitor does not pass the steady part.

   Seen on one instrument: a {{ board.observed.generator_sine.setting }} sine at
   {{ board.observed.generator_sine.frequency }} read {{ board.observed.generator_sine.peak_to_peak }} peak to peak,
   standing on the zero line.
   {% endif %}
4. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC
   volts, as in {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then put the black lead on the ground row, and the red
   lead on the row where C1 and R1 meet. The reading is close to zero, because the filter has removed the steady part.
   The meter and the probes are on one circuit here, with one common. Never connect the meter's leads and a probe to
   two circuits at different potentials: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. A near-zero reading proves nothing by itself: step 3 shows whether channel 1 had a steady part.
   Then lift both leads and press {{ key("MODE") }} to go back to the scope.

### When it goes wrong

Before you move a wire or a part below, unclip the generator's signal lead, then drain C1: push a {{ c.drain_r }}
resistor into the two rows that C1's legs are in, and leave it there for at least {{ c.drain_wait }}. If the oscilloscope is showing, press {{ key("MODE") }} for the
multimeter, and check with DC volts, with the leads held as above, that C1 reads close to 0 V. Lift the meter leads and take the drain resistor off,
and only then make the change. When you have made it, check the circuit against the drawing, connect the signal lead
last, and press {{ key("MODE") }} to go back to the scope. The steps are in {{ ref("bench/safe", "Stay safe while you build") }}.


- **Channel 2 looks like channel 1 at every frequency.** R1 is not on the ground row, or both legs of C1 are in
  one row, which shorts C1.
- **Channel 2 is a flat line.** If channel 1 is flat too, nothing reaches the circuit: the signal lead is off, or the output is
  off and the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. Otherwise, before you move a leg, unclip the generator's signal lead, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Both legs of R1 may be in one row, which shorts R1, or the channel 2 probe is not on
  the row where C1 and R1 meet, or the lead is not on C1.
- **The readings are ten times off.** The probe's switch and the scope's setting do not match. See
  {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
- **The output is much smaller than expected.** The generator's level is low. Look at channel 1 first.
- **The spikes are not visible.** The time per division is too long. Set it to {{ c.close_division }}, the close view of one spike.
- **Only one spike shows in the wide view.** The duty is not {{ c.edges_duty }}, so the other edge is off the screen.
  Set the duty, as in {{ ref("generator/waveforms", "Set the duty of a square wave") }}.
- **Channel 1 shows a square wave of a frequency you did not set.** The generator's output is off, and the instrument is
  sending its reference square to the signal terminal. With the output off, that square is the reference, not a fault: it
  is there while the oscilloscope is in use and {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is on, and it
  is absent when that setting is off. Switch the output on, as in {{ ref("generator/background", "Keeping the output on") }}.

::: {.callout .try}
Set the generator to a square wave of {{ c.ten_times }}, and look at channel 2 against channel 1. The edges
stay sharp, and the flat tops slope toward zero, each falling by about {{ c.droop }} of the step between one edge and the next, at a duty of 50 %. If your picture differs, check the generator's setting and the probe's ratio first.
:::

{{ figure("rc-highpass-try", "An expected trace of the square through the filter at the try setting: the edges sharp, and the flat tops sloping toward zero. Drawn, not captured.") }}

The numbers are exact only as far as the parts are: a resistor is within {{ tr.tolerance }} of its value, but a
ceramic capacitor can be {{ tc.tolerance }} away, and the cutoff moves with it.

**Read more.** {{ book("rc-highpass") }}.
