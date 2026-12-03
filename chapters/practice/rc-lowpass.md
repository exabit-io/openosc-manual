{#! sources: circuits/circuits.yml (rc-lowpass); tools/circuits.py (rc_facts); book: The Art of Electronics, third edition, section 1.7.9, page 50 (read for the citation; nothing is copied); this manual: scope-bode/run, scope-measure/xy-reference, scope-measure/math-fft, generator/waveforms, scope-first/auto-setup !#}
{% set c = circuits["rc-lowpass"].facts %}
A filter lets some frequencies through and holds others back. This one is the simplest there is: one
resistor and one capacitor. Slow signals pass almost unchanged. Fast signals come out smaller, and
later.

**What it teaches.** What a cutoff frequency is, how to read a Bode plot, and how two channels show
that one signal lags behind another.

{{ circuit("rc-lowpass", "A low-pass filter. The generator's signal goes in at the left. Channel 1 shows what goes in, and channel 2 shows what comes out.") }}

### What you need

{{ bom("rc-lowpass") }}

You also need both probes and the lead for the generator output.

### Build it

How a breadboard joins its holes is in {{ ref("practice/building", "How to build a circuit") }}.

1. Push **R1** into the breadboard with its two legs in two different rows.
2. Put one leg of **C1** into the row where one leg of R1 is. Put its other leg into a free row. That
   free row is the ground of this circuit.
3. Connect the signal wire of the generator's lead to the free leg of R1. Connect its ground wire to the
   ground row.
4. Clip the channel 1 probe to the leg of R1 where the generator is. Clip the channel 2 probe to the
   row where R1 and C1 meet.
5. Clip **both** ground clips to the ground row.

### Measure it at three frequencies

Look at channel 1 first, before you compare anything: it shows what the generator really gives. Its
level differs between the two models and with the generator's settings.

The cutoff frequency of these two parts is 1 ÷ (2π × R × C), which is {{ c.cutoff }}.

1. Set the generator to a sine wave of {{ c.tenth }}, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on.
2. Let the oscilloscope find the picture: {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
   Give both channels the same volts per division, as in
   {{ ref("scope-controls/vertical", "Volts per division") }}.
3. Compare the two traces. Read the peak-to-peak value of each channel, as in
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
4. Change the generator to {{ c.cutoff }} and then to {{ c.ten_times }}, and compare again each time.

| Generator | Height of channel 2, as a share of channel 1 | What you see |
|----|-----|--------|
| {{ c.tenth }} | {{ c.share_tenth }} | The two traces lie on top of each other. |
| {{ c.cutoff }} | {{ c.share_cutoff }} | Channel 2 is lower and arrives an eighth of a cycle late ({{ c.lag_cutoff }}). |
| {{ c.ten_times }} | {{ c.share_ten_times }} | Channel 2 is a tenth as high and nearly a quarter of a cycle late. |

To measure the lag, put one time cursor on a peak of channel 1 and the other on the next peak of
channel 2, as in {{ ref("scope-measure/cursors", "Cursors") }}. At {{ c.cutoff }} the distance between them is
an eighth of one cycle.

Your numbers will differ a little. A resistor of this kind is within a hundredth of its value, but a
ceramic capacitor can be a fifth away from the value printed on it, and the cutoff moves with it.

### Measure it in one sweep

Three frequencies give three points. The Bode plot measures many frequencies one after the other and
draws the whole curve. What the curve means is in {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}.

1. Leave the circuit as it is and run the analyzer as in {{ ref("scope-bode/run", "Run a Bode plot") }}.
2. Read the curve from left to right. It runs level, bends, and then falls steadily.
3. Find the frequency where the curve has fallen by 3 dB from its level part. That is the cutoff: about
   {{ c.cutoff }} for these parts.

### See the lag as a shape

Switch the picture to XY, as in
{{ ref("scope-measure/xy-reference", "XY mode, reference traces and persistence") }}. Channel 1 now moves the
dot across and channel 2 moves it up and down. At {{ c.tenth }} the dot draws a slanted line: the two
signals rise and fall together. At {{ c.cutoff }} the line opens into an ellipse: channel 2 is late.

### A square wave through the filter

Set the generator to a square wave of 500 Hz. Channel 1 shows sharp corners. Channel 2 shows rounded
ones: the corners are made of high frequencies, and the filter holds those back. The spectrum shows
the same thing from the other side: see {{ ref("scope-measure/math-fft", "MATH and FFT") }}.

### When it goes wrong

- **Channel 2 looks the same as channel 1 at every frequency.** C1 is not connected. Check that one of
  its legs shares a row with R1 and the other is in the ground row.
- **Channel 2 is a flat line.** The row where R1 and C1 meet is joined to ground, or R1 is not
  connected to the generator.
- **The cutoff is ten times too high.** The capacitor is the wrong one. **104** is 100 nF. **103** is
  10 nF.
- **The traces jump or look noisy.** A ground clip is not on the ground row.

::: {.callout .try}
Swap R1 for a 10 kΩ resistor and run the Bode plot again. Ten times the resistance gives a tenth of
the cutoff frequency: about {{ c.bigger_r_cutoff }}. The whole curve moves to the left.
:::

**Read more.** {{ book("rc-lowpass") }}.
