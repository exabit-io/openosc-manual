{#! sources: wiki:Oscilloscope; src:include/openosc/ui/scope/counter_text.hpp; src:src/ui/components/scope_footer.cpp; src:include/openosc/acquisition/measurements.hpp; src:src/ui/scope/controls.cpp; locales/en.json !#}
Your oscilloscope has two ways to find a frequency.

- The **readout** {{ says("f") }} works it out from the picture it captured.
- The **hardware counter** is a separate circuit that counts the signal's repeats as they happen.

Use the counter when you want a steady, precise number for a repeating signal, such as checking a
crystal-driven clock. It keeps counting even while the screen is stopped with {{ key("HOLD") }}.

### Show the counter on the waveform

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}.
2. Choose {{ says("Measurements") }}, then {{ says("Frequency counter") }}.
3. Set {{ says("Counter") }} to {{ says("CH1") }} or {{ says("CH2") }}.
4. Press {{ key("F4") }} until you are back on the waveform.

The counter's reading now sits over the waveform. It reads {{ says("no signal") }} when nothing is
being counted, and a {{ says("?") }} after the number means the count is not settled yet or is not
confirmed.

### Or as a readout

Choose {{ says("Hardware frequency / FCNT") }} as one of your
{{ ref("scope-measure/readouts", "readouts") }}. It appears as {{ says("FC") }}.

| Shown | Meaning |
|---|---|
| {{ says("FC") }} | The counter's value |
| {{ says("FCf") }} | The count was filtered: bounces or very narrow pulses were removed |
| {{ says("FC?") }} | The count is not confirmed |

A {{ says("FC?") }} can also mean that the counter and the readout from the picture disagree. Check
that the signal is clean and that the trigger holds it still, then compare again.

### Settings in the same place

| Row | What it does |
|---|---|
| {{ says("Readings averaged") }} | 1, 3 or 10 settled readings are averaged |
| {{ says("Decimals") }} | {{ says("Auto") }}, or a fixed number from 2 to 6 |
| {{ says("Clock correction") }} | Adjusts the counter to match a reference, up to ±1000 ppm. Leave it at zero unless you own a better reference |
| {{ says("No edges counted") }} | What to show when the counter finds none: {{ says("No signal") }} (the starting setting) or {{ says("Trace f (~)") }}, an estimate from a recent waveform, marked {{ says("~") }} |
| {{ says("CH1 below 5 kHz") }} | {{ says("Gate") }} (the starting setting) or {{ says("Timed edges") }}, which times slow signals on CH1 between edges for finer resolution. CH2 always counts |

::: {.callout .jargon}
**ppm** means parts per million: 1 ppm of 1 MHz is 1 Hz.
:::

::: {.callout .try}
Turn the counter on for the channel with the test signal and compare it with the {{ says("f") }}
readout. Then press {{ key("HOLD") }}: the readout freezes with the picture, the counter does not.
:::
