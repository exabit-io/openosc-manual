{#! fingerprint: 432efa01f1b91ec7 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:src/ui/editors/gain_progress.cpp; src:locales/en.json; wiki:Calibration !#}
Start measurement begins a gain measurement for the channel and range you chose. The measurement corrects
the scale of that range, using a DC voltage you know. The rows above it set what is measured: Channel, V/div,
Reference at tip, and the probe ratio that the Probe row shows. Reference step only sets the size of each arrow
step while you edit the reference; the measurement does not use it.

**What it changes.** Only when you save the result: the gain of the chosen channel and range is replaced
and stored in `scope_gain.json`. Running it again replaces the value; it does not add to it.

**Before you start.** Select the oscilloscope as the instrument, set the probe ratio and the reference, check that
Expected span reads 40 to 110 codes, and have the reference voltage ready. The generator is switched off, and it stays off after the run.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Start measurement") }} and press {{ key("MENU") }}.
3. The screen asks for the tip to be grounded. The question reads `CONNECT CH1 TIP TO GND`, with the channel
   number of the channel you chose. The first choice is {{ says("Cancel") }}. Press {{ key("↓") }} to
   select {{ says("Stop GEN / measure") }}, then press {{ key("MENU") }}.
4. Keep the probe tip on ground while the instrument measures the zero.
5. When the screen asks you to apply the reference to the tip, connect the reference voltage to the tip.
   Then choose {{ says("Reference applied") }} and press {{ key("MENU") }}. Without an answer, the run ends
   after 300 seconds.
6. Wait while the instrument measures the reference. It checks that the reading is steady and inside the
   range of the converter.
7. Read the review. It shows the measured span, the reference, the new gain and the gain in force. Choose
   {{ says("Save") }} to keep it, or Cancel to throw it away.

**What can go wrong.** A reference of the wrong sign, a reading that is not steady, or a signal at the
converter's limit stops the run, and nothing is saved. A gain outside 0.8 to 1.25 is also refused. For the
whole procedure, see {{ ref("calibration/how", "Running the calibrations") }}.

**How to undo it.** Choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}.
