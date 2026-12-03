{#! sources: wiki:Oscilloscope; wiki:USB-and-Remote-Mode; zoyi:safety instructions (PDF p6); src:src/ui/scope/control_properties.cpp; src:src/ui/scope/control_groups.cpp; src:src/application/instruments/analyze_keys.cpp; src:src/ui/components/scope_footer.cpp; src:src/ui/scope/spectrum_drawing.cpp; locales/en.json; screenshots meas-fft, meas-ytfft !#}
**MATH** draws a third trace made from channel 1 and channel 2. **FFT** turns a waveform around: it
shows which frequencies are in it.

### Add or subtract two channels

Use it to see the difference between two points of a circuit, or the sum of two signals.

::: {.callout .safety}
To look at the difference between two points of a circuit, put **both ground clips on the circuit's
ground** and the two probe **tips** on the two points. **Never** put a ground clip on either of the
two points: the two clips are joined inside the instrument, so that can short the circuit. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

1. Switch on both channels. See {{ ref("scope-controls/vertical", "Volts per division") }}.
2. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("View") }}.
3. Set {{ says("MATH") }} to {{ says("CH1+CH2") }} or {{ says("CH1-CH2") }}.
4. Press {{ key("F4") }} until you are back on the waveform.

A green trace appears, labelled {{ says("MATH 1+2") }} or {{ says("MATH 1-2") }}. It reads
{{ says("MATH N/A") }} if one channel is off. To change its size, press {{ key("F1") }} until the
MATH trace is selected, then {{ key("↑") }} or {{ key("↓") }}. {{ says("MATH coupling") }} in the
same panel removes its steady offset with {{ says("Remove DC") }}.

### What a spectrum is

A waveform shows voltage against time. A **spectrum** shows strength against frequency. A pure tone
(a sine wave) is one tall spike at its own frequency. A square wave has a spike at its frequency and
smaller ones at three, five, seven times that frequency. A noisy signal fills the bottom with grass.

::: {.callout .jargon}
**FFT** (fast Fourier transform) is the calculation that finds the frequencies in a waveform.
**dBFS** is a scale of strength measured downwards from the largest signal the instrument can record,
which is 0.
:::

### Look at one

Use the instrument's own test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}).

1. Get the square wave on screen.
2. Press {{ key("F4") }} and choose {{ says("FFT spectrum") }}, then press {{ key("MENU") }}. The
   screen switches to the FFT view and the FFT settings open.
3. Check that {{ says("FFT source") }} names the channel with the signal, then press
   {{ key("F4") }} until you are back on the picture.

{{ shot("meas-fft", "A spectrum from the simulator. The tall spike near the left is the main frequency, shown above the grid as Pk. The dashed lines a and b are level cursors.") }}

The dashed lines in the picture are {{ ref("scope-measure/cursors", "cursors") }}.

The line near the top names the channel, window and number of points, with frequency running left to
right and level up and down. The boxes above show {{ says("Pk") }}, the frequency of the tallest
spike, and the frequency covered by one division. Count the spikes: on a good square wave they sit
at odd multiples of the first one.

The FFT settings are:

| Row | Choices, with the starting setting first |
|---|---|
| {{ says("FFT window") }} | {{ says("Hann") }}, {{ says("Rectangular") }}, {{ says("Hamming") }}, {{ says("Blackman") }} |
| {{ says("FFT scale") }} | {{ says("dBFS") }} or {{ says("Linear") }} |
| {{ says("FFT remove DC") }} | On or off. On takes out the steady part of the signal |
| {{ says("FFT full rate") }} | Off covers the whole capture; on uses one short stretch of it, for a wider range of frequencies |
| {{ says("FFT averages") }} | {{ says("Off") }}, 4, 16 or 64 pictures averaged |

The spectrum uses up to 2048 points of the capture.

To see waveform and spectrum at once, press {{ key("F4") }}, choose {{ says("Display") }}, then
{{ says("View") }}, and set {{ says("View") }} to {{ says("Y-T+FFT") }}.

{{ shot("meas-ytfft", "Waveforms and spectrum together: the spectrum is the green trace along the bottom.") }}
 To leave the FFT, set
{{ says("FFT source") }} to {{ says("Off") }} or {{ says("View") }} to {{ says("Y-T") }}.

### If the spectrum looks odd

- **A tall spike at the far left.** That is the steady part of the signal. Check that
  {{ says("FFT remove DC") }} is on.
- **Nothing at the frequency you expect.** The screen covers a limited range; change the time per division
  and look again.
