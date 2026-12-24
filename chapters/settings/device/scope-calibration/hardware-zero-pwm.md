{#! fingerprint: 460530efb7a4e342 !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/zero_calibration.cpp; src:src/calibration/zero_selection.cpp; src:locales/en.json; wiki:Calibration !#}
Hardware zero (PWM) corrects the zero of both oscilloscope inputs. Each input has an analog offset: a
small voltage that the input circuit adds to the signal. This procedure sets that offset so that a
grounded input reads exactly zero.

::: {.callout .jargon}
**PWM.** Pulse-width modulation: a signal whose pulses are wider or narrower to set a level. The
instrument uses it to set the offset.
:::

**What it changes.** The offset of both channels, on every range and at every position. The result is
stored in a calibration file, `scope_pwm.json`.

**When to change it.** Use it when a grounded input no longer sits on zero, and the trace is clearly off
the centre line. Calibrate the software zero only for a small drift, and use this row first. For the
reasons, see {{ ref("calibration/when", "When to calibrate") }}.

**Warning.** This procedure takes any DC voltage on an input as an offset. If an input is not really
grounded, the run either fails or stores a wrong zero. Take both probes off any circuit, and connect each probe tip
to its own ground clip before you start.

1. Hold {{ key("MENU") }} to open Settings. The oscilloscope must be the selected instrument, or the
   screen says {{ says("Select Scope first") }}.
2. Choose {{ menu("Device", "Scope calibration", "Hardware zero (PWM)") }} and press {{ key("MENU") }}.
3. The screen asks {{ says("GROUND BOTH SCOPE INPUTS?") }} and says
   {{ says("Any DC on an input is taken as offset") }}. The first choice is {{ says("Cancel") }}. Press
   {{ key("↓") }} to select {{ says("Stop GEN / set offset PWM") }}, then press {{ key("MENU") }}.
4. Keep both inputs grounded while the progress panel runs. The project's wiki puts a run at about 15 seconds. The generator
   output is switched off and stays off. Once the run is over, while the oscilloscope is in use, the instrument can put its 1 kHz square back on the generator's signal terminal, unless
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
5. Wait for the result. Running it again gives the same result. Corrections do not add up.

**How to undo it.** Choose {{ menu("Device", "Scope calibration", "Use factory zero") }}. It turns off the
hardware zero and the software zero. The values stay in the files, and a new zero run switches the
correction on again.

**What can go wrong.** While the hardware zero is in force, a software zero run is refused with
{{ says("Hardware zero in force: use factory zero first") }}. A run that moves the zero too far from the
built-in value stops, and nothing is saved. For the full procedure, see
{{ ref("calibration/how", "Running the calibrations") }}.
