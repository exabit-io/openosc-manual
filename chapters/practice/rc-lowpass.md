{#! sources: circuits/circuits.yml (rc-lowpass); tools/circuits.py (rc_facts); course/examples.yml (tol-10k: the kit's resistors' tolerance; tol-104: the ceramic capacitor's band); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: scope-bode/run, scope-bode/what-for, scope-measure/cursors, scope-measure/readouts, scope-measure/xy-reference, scope-measure/math-fft, generator/waveforms, scope-first/auto-setup, scope-controls/vertical !#}
{% set c = circuits["rc-lowpass"].facts %}
{% set tr = ex("tol-10k") %}
{% set tc = ex("tol-104") %}
A filter lets some frequencies through and holds others back. This one is the simplest there is: one
resistor and one capacitor. Slow signals pass almost unchanged. Fast signals come out smaller, and
later.

**What it teaches.** What a cutoff frequency is, how to read a Bode plot, and how two channels show
that one signal lags behind another.

{{ circuit("rc-lowpass", "A low-pass filter. The generator's signal goes in at the left. Channel 1 shows what goes in, and channel 2 shows what comes out.") }}

### What you need

{{ bom("rc-lowpass") }}

You also need both probes, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}. Take the supply away before you push a part in or move a wire: see
{{ ref("bench/safe", "Stay safe while you build") }}.

1. Push **R1** into the breadboard with its two legs in two different rows.
2. Put one leg of **C1** into the row where one leg of R1 is. Put its other leg into a free row. That
   free row is the ground of this circuit.
3. Clip the channel 1 probe to the leg of R1 where the generator is. Clip the channel 2 probe to the
   row where R1 and C1 meet.
4. Clip **both** ground clips to the ground row.
5. Last, connect the generator to the circuit as in {{ ref("practice/building#generator", "How to build a circuit") }}: its signal to
   the point marked GEN, its ground to the ground row. The point marked GEN is the free leg of R1, the one not in C1.

### Measure it at three frequencies

Look at channel 1 first, before you compare anything: it shows what the generator really gives. Its
level depends on the generator's settings.{% if board.observed is defined and board.observed.generator_sine is defined %} One ZT-706S set to a sine of {{ board.observed.generator_sine.setting }} read {{ board.observed.generator_sine.peak_to_peak }} peak to peak on another instrument; the amplitude on the screen is the module's nominal figure ({{ ref("generator/level-module", "Output level") }}), so use channel 1's own reading below.{% endif +%}

The cutoff frequency of these two parts is:

$$f = \frac{1}{2\pi R_1 C_1} = {{ c.cutoff | tex }}$$

1. Set the generator to a sine wave of {{ c.tenth }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
2. Let the oscilloscope find the picture: {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
   Give both channels the same volts per division, as in
   {{ ref("scope-controls/vertical", "Volts per division") }}.
3. Compare the two traces. Read the peak-to-peak value of each channel, as in
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
4. Change the generator to {{ c.cutoff }} and then to {{ c.ten_times }}, and compare again each time.
5. To measure the lag, put one time cursor on a peak of channel 1 and the other on the next peak of channel 2, as in
   {{ ref("scope-measure/cursors", "Cursors") }}. Then put the cursors on one whole cycle of channel 1, from one peak
   to the next. The lag is the first distance as a share of that cycle. At {{ c.cutoff }} that share is the same as
   {{ c.lag_cutoff }} out of 360°.

| Generator | Height of channel 2, as a share of channel 1 | What you see |
|----|-----|--------|
| {{ c.tenth }} | {{ c.share_tenth }} | The two traces lie on top of each other. |
| {{ c.cutoff }} | {{ c.share_cutoff }} | Channel 2 is lower, and it lags by {{ c.lag_cutoff }}. |
| {{ c.ten_times }} | {{ c.share_ten_times }} | Channel 2 is much lower. |

Your numbers will differ a little. A resistor of this kind is within {{ tr.tolerance }} of its value, but a
ceramic capacitor can be {{ tc.tolerance }} away from the value printed on it, and the cutoff moves with it.

### Measure it in one sweep

Three frequencies give three points. The Bode plot measures many frequencies one after the other and
draws the whole curve.

1. Leave the circuit as it is and run the analyzer as in {{ ref("scope-bode/run", "Running a sweep") }}.
2. Read the curve from left to right, as in {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}. It runs
   level, bends, and then falls steadily.
3. Find the frequency where the curve has fallen by 3 dB from its level part. That is the cutoff: about
   {{ c.cutoff }} for these parts.

### See the lag as a shape

1. Switch the picture to XY, as in
   {{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}. Channel 1 moves the dot
   across, and channel 2 moves it up and down.
2. Set the generator to {{ c.tenth }}. The dot draws a slanted line, or an ellipse so thin that it looks like one: the
   two signals rise and fall almost together.
3. Set the generator to {{ c.cutoff }}. The line opens into an ellipse: the two signals no longer rise and fall
   together. The ellipse does not show which one is late. The Y-T view does: channel 2.

{{ figure("rc-lowpass-xy", "Expected XY traces, channel 1 across and channel 2 up: a slanted line at a tenth of the cutoff, and an open ellipse at the cutoff. Drawn, not captured.") }}

4. Switch back to the {{ says("Y-T") }} view.

### A square wave through the filter

1. Set the generator to a square wave of {{ c.square }}, at a duty of 50 %, as {{ ref("generator/waveforms", "Set the duty of a square wave") }} shows. The duty is kept from the last exercise, and at 100 % there are no edges.
2. Look at the two channels. Channel 1 shows sharp corners. Channel 2 shows rounded ones: the corners are made of
   high frequencies, and the filter holds those back.
3. Show the spectrum of channel 1, then of channel 2, as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}.
   The lines of channel 2 above {{ c.cutoff }} are smaller than the same lines of channel 1.

{{ figure("rc-lowpass-square", "Expected traces of a square wave through the filter: channel 1 with sharp corners, channel 2 with rounded ones. Drawn, not captured.") }}

### When it goes wrong

Before you move a wire or a part below, unclip the generator's signal lead, then drain C1: push a {{ c.drain_r }} resistor into the two rows that C1's legs are in, and leave it there for at least {{ c.drain_wait }}. Then check with DC volts, with the leads held as above, that it reads close to 0 V. Take the drain resistor off before you connect the lead
again. The steps are in {{ ref("bench/safe", "Stay safe while you build") }}.


- **Channel 2 looks the same as channel 1 at every frequency.** C1 is not connected. Check that one of
  its legs shares a row with R1 and the other is in the ground row.
- **Channel 2 is a flat line.** If channel 1 is flat too, nothing reaches the circuit: the signal lead is off, or the output is
  off and the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. Otherwise, the row where R1 and C1 meet is joined to ground, or R1 is not connected to the generator. Before you move a leg,
  unclip the generator's signal lead, as in {{ ref("bench/safe", "Stay safe while you build") }}.
- **The cutoff is ten times too high.** The capacitor is the wrong one. Read its marking, and compare it with
  the parts list, which gives the marking of each capacitor.
- **The traces jump or look noisy.** A ground clip is not on the ground row.

::: {.callout .try}
Before you swap R1, unclip the generator's signal lead and drain C1 as under "When it goes wrong". If the oscilloscope is showing,
press {{ key("MODE") }} for the multimeter. With both leads lifted, select DC volts and check the three things in
{{ ref("dmm-first/battery#check", "Measure a battery") }}. Connect the black lead to the ground row first, then the red lead to the output
row, and check that C1 reads close to 0 V. Lift both leads, and press {{ key("MODE") }} for the oscilloscope. Swap R1 for a resistor
ten times as large, from the same pack, check the wiring against the drawing, clip the signal lead back on last, and run the Bode
plot again. Ten times the resistance gives a tenth of
the cutoff frequency: about {{ c.bigger_r_cutoff }}. The whole curve moves to the left.
:::

**Read more.** {{ book("rc-lowpass") }}.
