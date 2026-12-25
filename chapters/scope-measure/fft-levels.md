{#! sources: src:include/openosc/acquisition/spectrum_level.hpp; src:include/openosc/acquisition/spectrum_thd.hpp; src:src/acquisition/spectrum_thd.cpp; src:src/acquisition/spectrum.cpp; src:src/ui/scope/spectrum_drawing.cpp; issue:706; issue:708; locales/en.json; screenshot scope-fft-dbv; screenshot scope-fft-thdn !#}
{#! open: The dBV and dBu levels, THD, THD+N and SINAD have not been checked on an instrument against a calibrated source. !#}
A spectrum ({{ ref("scope-measure/math-fft", "MATH and FFT") }}) shows which frequencies a signal holds. It can also say how
strong a tone is, in volts, and how clean it is.

**What it is for.** Reading the size of one tone the way audio and radio data sheets give it, and putting a number on the
distortion and noise around it.

**When would I use it?** You feed a sine wave into an amplifier and want to know its output level and how much the
amplifier has bent it.

We have not checked these readings against a calibrated instrument. You can check the levels yourself with a square wave of
50 % duty from the generator ({{ ref("generator/what-for", "What a signal generator is for") }}): its strongest tone has an
RMS of about 0.45 times its peak-to-peak voltage, so 3 V peak to peak should read near +2.6 dBV.

::: {.callout .jargon}
**RMS** is the size of an alternating voltage as the steady voltage that would heat a resistor as much. For a sine it is
the peak divided by $\sqrt{2}$. **dB** (decibel) writes a ratio: 20 dB is ten times the voltage. A **harmonic** is a tone at two,
three, four times the frequency of the first one, the **fundamental**.
:::

### Levels in dBV and dBu

1. Connect the probe and get the signal on screen. Set the channel's probe row to match the switch on the probe
   ({{ ref("scope-first/probe", "The probe") }}).
2. Press {{ key("F4") }}, choose {{ says("FFT spectrum") }} and press {{ key("MENU") }}. The FFT settings open. On a view that
   already shows the spectrum, that row reads {{ says("FFT settings") }}.
3. Set {{ says("FFT scale") }} to {{ says("dBV") }} or {{ says("dBu") }}, and press {{ key("F4") }} until the picture is back.

| {{ says("FFT scale") }} | What 0 on it means |
| --- | --- |
| {{ says("dBFS") }} | A tone as large as the input can record |
| {{ says("dBV") }} | A tone of 1 V RMS at the probe tip |
| {{ says("dBu") }} | A tone of 0.775 V RMS at the probe tip |

$$L_{\mathrm{dBV}} = 20 \log_{10} \frac{V_{\mathrm{rms}}}{1\,\mathrm{V}}$$

For dBu, put 0.775 V in place of 1 V: the same tone then reads 2.2 dB higher. For example, a sine that swings from −1 V to
+1 V has an RMS of 0.707 V, which is −3.0 dBV, or −0.8 dBu.

The levels are of a **tone's RMS**, not its peak. The box above the plot shows {{ says("Pk") }}, the frequency of the
strongest tone and its level, and the top and bottom lines of the plot carry their levels. A level cursor that you move
shows its level in the same unit; the difference {{ says("dL") }} is in dB. Noise is spread over many frequencies, so each point of it reads lower than the noise as a whole.

{{ shot("meas-fft-dbv", "The spectrum on the dBV scale: the box above the plot gives the strongest tone's frequency and level. A made-up signal from the firmware's screen test.") }}

Set the probe row wrong, ×1 for ×10, and every level is 20 dB out. A channel without a calibration has no volts to go
on: the plot then stays in dBFS.

### Measure the distortion

1. Feed the circuit one clean sine wave and get its output on screen.
2. Open the FFT settings as above, and set the {{ says("THD") }} row to {{ says("THD") }}, {{ says("THD+N") }} or
   {{ says("SINAD") }}. It starts at {{ says("Off") }}.
3. Press {{ key("F4") }} until the picture is back, and read the line at the foot of the spectrum. In the
   {{ says("Y-T+FFT") }} view it can stand at the top left instead; the {{ says("Waterfall") }} view does not show it.
4. Measure the source alone the same way. Its own distortion, and the oscilloscope's, are part of every reading.

**{{ says("THD") }}**, total harmonic distortion, compares the harmonics with the fundamental:

$$\mathrm{THD} = \frac{\sqrt{V_2^2 + V_3^2 + V_4^2 + V_5^2}}{V_1} \cdot 100\,\%$$

$V_1$ is the fundamental and $V_2$ to $V_5$ its harmonics, each less the noise beside it. The readout names the harmonics
it used: `THD 0.52% H2` for the second alone, `H2-H5` for all four. Those above the top of the spectrum are left out.

**{{ says("THD+N") }}** counts everything from 20 Hz to 20 kHz except the fundamental: harmonics, noise and any other
line. $V_{\mathrm{rest}}$ is the RMS of all of it:

$$\mathrm{THD{+}N} = \frac{V_{\mathrm{rest}}}{V_1} \cdot 100\,\%$$

**{{ says("SINAD") }}** is the same measurement in dB, where a larger number is cleaner:

$$\mathrm{SINAD} = -20 \log_{10} \frac{\mathrm{THD{+}N}}{100\,\%}\ \mathrm{dB}$$

{{ shot("meas-fft-thdn", "THD+N at the foot of the spectrum, with the band it covered. A made-up signal from the firmware's screen test.") }}

This picture reads `THD+N 2.41% 25Hz-19.2kHz`. The two frequencies are the band that was really counted: it is narrower
than 20 Hz to 20 kHz when the spectrum ends below 20 kHz or its first point lies above 20 Hz. The same signal in SINAD:

$$-20 \log_{10} 0.0241 \approx 32.4\ \mathrm{dB}$$

In the two last choices, with no tone at all to be found, the line starts with `N` and gives the level of the noise in the
band, in the unit of the scale (dBFS on {{ says("Linear") }}). Use it to see how noisy an amplifier is with its input
joined to its own ground.

### What can go wrong {.checks}

Dashes (`THD --`, `THD+N --`, `SINAD --`) mean that the instrument will not guess.

| The cause | What to do |
| --- | --- |
| No tone stands clearly out of the noise (40 dB, a hundred times), or it is not one steady tone | Feed one clean, larger sine |
| The tone reaches the top of the input's range | More volts per division |
| Too few cycles: the tone is too close to 0 Hz. {{ says("Hann") }} needs about 10 in the piece the spectrum uses, {{ says("Blackman") }} 12, {{ says("Hamming") }} 32 | Lengthen the time per division, or set {{ says("FFT full rate") }} to {{ says("Off") }} |
| The second harmonic is above the top of the spectrum | Shorten the time per division |
| There is a line at half or a third of the tone's frequency, so the tallest line may itself be a harmonic | Check which frequency the signal really is |
| {{ says("FFT window") }} is {{ says("Rectangular") }} and the tone falls between two points of the spectrum | Use {{ says("Hann") }} |
| For THD+N and SINAD: the window is {{ says("Hamming") }}, or the tone is outside 20 Hz to 20 kHz | Use {{ says("Hann") }}; use THD for other frequencies |

With a number on the screen:

- **The plot reads dBFS although you chose dBV.** The channel has no calibration, and the badge at the top left then reads
  {{ says("AUTO RAW") }} or {{ says("TRIG'D RAW") }} while it runs. That is a fault to report:
  {{ ref("troubleshooting/symptoms#report", "Reporting a problem") }}.
- **A square wave shows a large THD.** That is correct: a square wave is made of harmonics. THD describes distortion only
  when you feed in a sine.
