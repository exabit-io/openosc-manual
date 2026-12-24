{#! sources: docs/GENERATOR_SWEEP_BURST.md; src:include/openosc/generator/program.hpp; src:src/generator/waveform.cpp; src:src/ui/editors/generator_editor.cpp; screenshot generator-program-703; screenshot generator-sweep-703; screenshot generator-burst-703 !#}
A **sweep** moves the frequency of the wave steadily from one value to another, over a time you choose. A **burst**
sends a few cycles of the wave, then a pause, and repeats that group. Both are made by the DAC of the ZT-703S. The
ZT-706S has neither.

**What it is for.** A sweep shows you where a circuit or a filter starts to respond, when you do not yet know the
frequency to look at: you watch the output on the oscilloscope while the frequency runs through the range. A burst gives
a short group of cycles and then a rest, so that you can see how a circuit answers one event.

**When would I use it.** You want to see roughly how a circuit responds across a range of frequencies. For exact
numbers at each frequency, use the {{ ref("scope-bode", "Bode analyzer") }} instead.

{{ shot("generator-program-703", "The PARAMETERS panel of the ZT-703S, page 3 of 4. The row Sweep / Burst reads Sweep Linear. That row opens the page for both programs.") }}

::: {.callout .jargon}
**Linear** means the frequency rises by the same amount each moment. **Logarithmic** (Log) means it rises by the same
ratio each moment, so a sweep from 100 Hz to 10 kHz spends as much time between 100 Hz and 1 kHz as between 1 kHz and 10 kHz.
:::

### Set up a sweep

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F1") }} and choose a built-in shape. A sweep
   does not run with {{ says("Arbitrary") }}.
2. Press {{ key("F3") }} to open the Params panel. Choose the {{ says("Sweep / Burst") }} row and press {{ key("MENU") }}.
3. Choose {{ says("Sweep") }}, press {{ key("MENU") }}, pick {{ says("Linear") }} or {{ says("Log") }} with
   {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to keep it.
4. Choose {{ says("Sweep start") }} and {{ says("Sweep stop") }}, and set the two frequencies. Every row of this page is changed
   as in step 3, the way of every menu ({{ ref("tour/panels", "Moving around") }}): {{ key("MENU") }} opens the row, the arrow
   keys change it, {{ key("MENU") }} keeps it and {{ key("F4") }} gives the change up. The two frequencies move in steps of the
   1-2-5 series.
5. Choose {{ says("Sweep time") }} to set how long one pass takes, from 0.1 s to 600 s.
6. Choose {{ says("Direction") }}: {{ says("Up") }}, {{ says("Down") }} or {{ says("Up-down") }}. Up-down takes twice the
   sweep time for a round trip.
7. Press {{ key("F4") }} to go back to the Params panel, and {{ key("F4") }} again to go back to the generator screen. There,
   press {{ key("F4") }}, which reads {{ says("Output") }}, to start the sweep.

{{ shot("generator-sweep-703", "The Sweep / Burst page of the ZT-703S, with Sweep set to Linear, Sweep start at 100Hz and Sweep stop at 10kHz.") }}

While it runs, the generator screen shows the word {{ says("Sweep") }} above the frequency it is making. Measure the
actual output on CH1, not the screen's figure.

### Set up a burst

1. Open the {{ says("Sweep / Burst") }} page as above. Choose {{ says("Burst") }} and turn it on.
2. Choose {{ says("Burst cycles") }}: the number of active periods, from 1 to 36.
3. Choose {{ says("Burst idle") }}: the pause after each group, from 0 to 35 periods. At 0 the groups follow each other.
   Cycles and pause together make at most 36 periods: more cycles shorten the pause.
4. Press {{ key("F4") }} twice to go back to the generator screen, and press {{ key("F4") }}, which reads
   {{ says("Output") }}, to start the burst.

{{ shot("generator-burst-703", "The Sweep / Burst page of the ZT-703S with Burst on. Burst cycles reads 3 and Burst idle reads 4, and a sine wave shows the group and its pause.") }}

During the pause a sine rests at the middle of its range, and every other shape at its lowest code.

Enabling a burst turns the sweep off, and enabling a sweep turns the burst off. Each keeps its own settings, so you can
switch back without setting them again.

::: {.callout .try}
Set a Linear sweep from 100 Hz to 10 kHz with a sweep time of 10 seconds, and start it. Connect the generator's output to
CH1 and tap {{ key("MODE") }} for the oscilloscope, as in {{ ref("generator/what-for", "Feed the signal into the oscilloscope") }}:
the generator keeps running. Watch the wave become denser as the frequency rises. Then turn Burst on with 3 cycles and 4 idle periods. At 1 kHz the
group is 3 ms of signal and 4 ms of pause, repeating every 7 ms.
:::

### What the limits say

- **The highest frequency.** A sweep or a burst runs on the DAC, and its limit depends on the processor's clock, which
  {{ ref("settings/device/performance/run-mode", "Run mode") }} sets and shows. At the 200 MHz clock, sine and positive sine go no
  higher than 223.214 kHz. At 280 or 360 MHz, sine reaches 344 kHz and positive sine 294 kHz. Half sine reaches 129 kHz,
  and the other shapes reach 100 kHz at all three clocks. The list stops at the highest frequency of the shape and clock.
- **A slower profile.** If you change Run mode to a clock that cannot play the saved sweep, the output stops. Reduce
  {{ says("Sweep stop") }}, or return to a profile that can play it, before you start again.
- **Steps.** The sweep moves in steps. The timer advances about every 10 ms, and the frequency readout updates about every
  100 ms. A busy screen or a file operation can delay a step, so some frequencies can be skipped. That is how the sweep is
  made, not a fault.
- **Editing.** Changing the fixed frequency on the Wave panel ends the sweep. Selecting Arbitrary or a frequency preset
  also returns the output to continuous operation.

### When it goes wrong

- **The output stops when you press Output.** The saved sweep goes higher than the current clock profile can play. See the
  limit above.
- **The sweep does not reach the stop frequency.** The sweep time or the timer steps may be too short for the range. Some
  frequencies are skipped at the top of a fast sweep.
- **The pause is shorter than you set.** Cycles and pause together are limited to 36 periods. Choose fewer cycles.
