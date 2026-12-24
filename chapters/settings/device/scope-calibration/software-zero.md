{#! fingerprint: 9b5d7bf57270a0a4 !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Software zero corrects the zero in the measured data, instead of changing the analog offset of the
inputs. It suits a small drift of the zero. Use {{ menu("Device", "Scope calibration", "Hardware zero (PWM)") }}
for a larger error.

**What it changes.** The zero of both channels, applied to the data the instrument measures. The result
is stored in a calibration file, `scope_zero.json`.

**When to change it.** Use it when the zero has drifted a little. Do not use it while a hardware zero is in
force: the instrument refuses the run until you undo that.

**Warning.** The run does not check your connections for you. Disconnect both inputs before you start. A
signal on an input can stop the run.

1. Hold {{ key("MENU") }} to open Settings. The oscilloscope must be the selected instrument.
2. Choose {{ menu("Device", "Scope calibration", "Software zero") }} and press {{ key("MENU") }}.
3. The screen asks {{ says("DISCONNECT SCOPE INPUTS?") }}, with {{ says("Stop GEN / calibrate") }} and
   {{ says("Checks CH1/CH2 across all ranges") }}. The first choice is {{ says("Cancel") }}. Press
   {{ key("↓") }} to select {{ says("Stop GEN / calibrate") }}, then press {{ key("MENU") }}.
4. Wait while the run measures every range. The generator output is switched off and stays off. Once the run is
   over, while the oscilloscope is in use, the instrument can put its 1 kHz square back on the generator's signal terminal, unless
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.

**How to undo it.** Choose {{ menu("Device", "Scope calibration", "Use factory zero") }}. It turns off both the
hardware zero and the software zero. The values stay in the files.

**What can go wrong.** If the input is unsteady, or the error is too large, the run stops and nothing is
saved. The previous correction stays in force. For the full procedure, see
{{ ref("calibration/how", "Running the calibrations") }}.
