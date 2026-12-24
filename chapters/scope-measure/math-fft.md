{#! sources: src:src/acquisition/spectrum.cpp; wiki:Oscilloscope; wiki:USB-and-Remote-Mode; zoyi:safety instructions (PDF p6); release:v0.23.11; src:include/openosc/acquisition/spectrum_thd.hpp; src:src/acquisition/spectrum_thd.cpp; src:src/ui/scope/control_properties.cpp; src:src/ui/scope/control_groups.cpp; src:src/application/instruments/analyze_keys.cpp; src:src/ui/components/scope_footer.cpp; src:src/ui/scope/spectrum_drawing.cpp; locales/en.json; screenshots meas-fft, meas-ytfft !#}
**MATH** draws a third trace made from channel 1 and channel 2. **FFT** turns a waveform around: it
shows which frequencies are in it.

### Add or subtract two channels

Use it to see the difference between two points of a circuit, or the sum of two signals.

::: {.callout .safety}
To look at the difference between two points of a circuit, put **both ground clips on the circuit's
ground**, and the two probe **tips** on the two points. If you do not know which point is the circuit's ground, stop. **Never** put a ground clip on either of the
two points: the two clips are joined inside the instrument, so that can short the circuit. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

1. Switch on both channels. See {{ ref("scope-controls/vertical", "Volts per division") }}.
2. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("MATH") }}.
3. On that page, set {{ says("MATH") }} to {{ says("CH1+CH2") }} or {{ says("CH1-CH2") }}.
4. Press {{ key("F4") }} until you are back on the waveform.

A third trace appears, or {{ says("MATH N/A") }} if one channel is off. To change its size, press {{ key("F1") }} until the
MATH trace is selected, then {{ key("↑") }} or {{ key("↓") }}. {{ says("MATH coupling") }} on the
same page removes its steady offset with {{ says("Remove DC") }}. The difference is made from two inputs that share one
ground. Count the farthest each input gets from zero, either way, spikes included, as in
{{ ref("safety/limits", "What the inputs can take") }}, and keep it within that input's limit, even when the difference on the
screen is small.

### What a spectrum is

A waveform shows voltage against time. A **spectrum** shows strength against frequency. A pure tone
(a sine wave) is one tall spike at its own frequency. A square wave that is high for half of each cycle (a 50 % duty
cycle) has a spike at its frequency and smaller ones at three, five, seven times that frequency, and none at even
multiples. A noisy signal fills the bottom with grass.

::: {.callout .jargon}
**FFT** (fast Fourier transform) is the calculation that finds the frequencies in a waveform.
**dBFS** is a scale of strength measured downwards from the largest signal the instrument can record,
which is 0.
:::

### Look at one

Use the instrument's own test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}).

1. Get the square wave on screen.
2. Press {{ key("F4") }} and choose {{ says("FFT spectrum") }}, then press {{ key("MENU") }}. The
   screen switches to the FFT view, unless it already shows the spectrum, and the FFT settings open.
3. Check that {{ says("FFT source") }} names the channel with the signal. Press {{ key("F4") }} to close the settings,
   and again until you are back on the picture.

{{ shot("meas-fft", "A spectrum from the simulator, on the readouts page. The tallest spike is near the left edge; the dashed lines a and b are level cursors.") }}

The top line names the channel, window and number of points. The first page of the boxes above shows {{ says("Pk") }}, the frequency of the tallest
spike, and the frequency covered by one division. {{ key("REL") }} turns to the readouts page in the picture: frequency and peak to peak voltage. Count the spikes: on a good square wave they sit
at odd multiples of the first one.

The FFT settings are:

| Row | Choices, with the starting setting first |
|---|---|
| {{ says("FFT window") }} | {{ says("Hann") }}, {{ says("Rectangular") }}, {{ says("Hamming") }}, {{ says("Blackman") }} |
| {{ says("FFT scale") }} | {{ says("dBFS") }} or {{ says("Linear") }} |
| {{ says("FFT remove DC") }} | On or off. On takes out the steady part of the signal |
| {{ says("FFT full rate") }} | Off covers the whole capture; on uses one short stretch of it, for a wider range of frequencies |
| {{ says("FFT averages") }} | {{ says("Off") }}, 4, 16 or 64 pictures averaged |
| {{ says("THD") }} | {{ says("Off") }} or on. On shows the total harmonic distortion of the peak; see below |

The spectrum uses N points of the capture. N is 2048 for a long record, and the top line shows it. A shorter record uses
half as many, and so on, until N fits.

To see waveform and spectrum at once, press {{ key("F4") }}, choose {{ says("Display") }}, then
{{ says("View") }}, and set {{ says("View") }} to {{ says("Y-T+FFT") }}.

{{ shot("meas-ytfft", "Waveforms and spectrum together: the spectrum is the green trace along the bottom.") }}
 To leave the FFT, set
{{ says("FFT source") }} to {{ says("Off") }} or {{ says("View") }} to {{ says("Y-T") }}. {{ says("View") }} also offers {{ says("Waterfall") }}: {{ ref("scope-measure/waterfall", "The FFT waterfall") }}.

### Read the distortion

The THD readout gives the total harmonic distortion of the spectrum's peak: how much of its size is in its harmonics.

1. Press {{ key("F4") }} and choose {{ says("FFT settings") }}. That row reads {{ says("FFT settings") }} only on a view that
   already shows the spectrum: FFT, Y-T plus FFT or the waterfall. On Y-T or X-Y it reads {{ says("FFT spectrum") }}, and
   choosing it switches the view to FFT first. Set {{ says("THD") }} to {{ says("On") }}.
2. Read the readout. It gives the percentage and the harmonic range it covers, from H2 up to H5 at most. Only
   the second harmonic may be measured, and then it reads H2 alone. Noise is not counted.
3. A dash means there is no estimate. That happens for a weak or noisy tone, a peak at full scale, a peak too
   close to 0 Hz, a second harmonic above the shown band, and, with the Rectangular window, a tone that is not on a bin.

### If the spectrum looks odd

- **A tall spike at the far left.** That is the steady part of the signal. A wave that goes from a low level to a high one has one
  too. Its mean is $\text{low} + \text{duty} \cdot (\text{high} - \text{low})$: with the low at 0 V and 25 % duty, a quarter of the high level. Check that {{ says("FFT remove DC") }} is on.
- **Even multiples of the frequency.** The duty cycle is not 50 %. On the {{ says("Linear") }} scale of {{ says("FFT scale") }}, at 25 % duty the second spike is about 71 % as tall
  as the first, and the fourth is missing. Set the duty of the square wave as in
  {{ ref("generator/waveforms", "Set the duty of a square wave") }}.
- **A line in the wrong place.** Frequencies above half the sample rate cannot be shown. They fold back into the
  spectrum at a lower frequency, and the band close to the top is not shown, because aliases cannot be told apart there. The top quarter of the band is not shown only when the record is decimated ($d$ above 1). With {{ says("FFT full rate") }}
  on, or a record shorter than twice $N$ points, $d$ is 1.
  The sample rate is on the Acquisition panel: see {{ ref("scope-controls/horizontal", "Change the time per division") }}.
- **More detail after zooming.** Zooming a stopped trace adds no samples. The step between lines is the sample rate divided
  by $dN$ ($N$: the points on the top line; $d$: the decimation). With {{ says("FFT full rate") }} on, $d$ is 1: the sample rate
  divided by $N$, 2048 on a long record. With it off, $d$ is the points divided by $N$, rounded down: about one over the record
  length, so 10 ms gives 100 Hz.
- **Nothing at the frequency you expect.** The screen covers a limited range; change the time per division
  and look again.
