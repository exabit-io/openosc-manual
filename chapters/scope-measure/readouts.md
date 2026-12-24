{#! sources: wiki:Oscilloscope; wiki:Controls; src:include/openosc/acquisition/measurements.hpp; src:include/openosc/acquisition/readouts.hpp; src:src/acquisition/measurements.cpp; src:src/ui/components/readout_text.cpp; src:src/ui/components/footer_pages.cpp; src:include/openosc/ui/editors/measurement_editor.hpp; locales/en.json; screenshot trig-edge-just-right !#}
Counting divisions works, but the oscilloscope can do the arithmetic. **Readouts** are numbers
computed from the picture and shown above the grid, in the colour of their channel. Use them when
you want the frequency or size of a signal without estimating.

{{ shot("trig-edge-just-right", "The readout boxes above the grid, channel 1 on the left and channel 2 on the right. This simulator picture has no numbers to show, so they read two dashes.") }}

At first each channel shows its frequency ({{ says("f") }}) and its peak to peak voltage
({{ says("Vpp") }}). Press {{ key("REL") }} to turn the page: with both channels on, the next page
shows two more per channel, {{ says("RMS") }} and {{ says("Duty") }}. With one channel on, all four
fit on one page.

### Choose the readouts

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. If {{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("F4") }} selects
   the {{ says("Cursor") }} card instead; then press {{ key("MENU") }}.
2. Choose {{ says("Measurements") }} and press {{ key("MENU") }}. The {{ says("Channel") }} row says which channel the readout rows below it edit.
3. Choose a row such as {{ says("CH1 readout 1") }} and press {{ key("MENU") }}.
4. Pick a measurement and press {{ key("MENU") }}. Choose {{ says("Off") }} to leave a place empty.
5. Press {{ key("F4") }} twice: once back to {{ says("ANALYZE") }}, once to the waveform.

### What each one means

| Name in the list | On screen | What it is |
|---|---|---|
| Frequency | f | Repeats per second |
| Period | T | Time of one repeat |
| Peak to peak | Vpp | Highest point minus lowest point |
| Maximum, Minimum | Max, Min | The highest and lowest point |
| Mean | Avg | The average voltage |
| RMS | RMS | The effective voltage, offset included |
| AC RMS | AC | The same with the average taken out |
| Duty | Duty | Share of each repeat the signal is high |
| Pulses (rising edges) | n | Rising edges counted in the picture |
| Hardware frequency / FCNT | FC | The {{ ref("scope-measure/counter", "frequency counter") }} |
| Amplitude (Top - Bottom) | Amp | Top minus bottom |
| Top (robust high), Bottom (robust low) | Top, Bot | Highest and lowest level, ignoring a stray spike |

::: {.callout .jargon}
**RMS** (root mean square) is the steady voltage that would heat the same resistor just as much as your wiggly one. It is a size, never negative.
:::

A cramped box may use shorter names. {{ says("Amp") }} leaves out a stray spike that
{{ says("Vpp") }} includes. If the two differ a lot, look for one on the trace.

{{ says("Measure over") }} chooses what is measured: {{ says("Screen (visible window, fast)") }},
the starting setting, or {{ says("Full record (every point)") }}, which takes longer.

### When a readout lies

| You see | It means | Try |
|---|---|---|
| {{ says("--") }} | It cannot be measured | Show a few whole repeats |
| {{ says("~") }} after the name | An estimate. With under eight points per repeat, frequency comes from the spectrum | Use a faster time per division |
| {{ says(">") }} or {{ says("<") }} after the name | The signal goes off the instrument's range, so the true value is beyond this | Use more volts per division |
| {{ says("?") }} after the name | As above, for average and RMS values | Use more volts per division |

Two more traps give believable but wrong numbers:

- **The probe ratio.** Every voltage is multiplied by it. A new instrument starts at 1:1; if your
  probe switch is at X10, set the ratio to 10:1. See {{ ref("scope-first/probe", "The probe") }}.
- **Only what is visible.** With the screen setting, zooming or moving the picture changes the numbers.

::: {.callout .try}
Count the divisions of one repeat of the test signal, work out the period, and compare it with the
{{ says("T") }} readout. Choose {{ says("Period") }} for one place first.
:::
