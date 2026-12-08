{#! fingerprint: ab5ab051b873e1d2 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:include/openosc/calibration/interleave_profile.hpp; src:src/application/settings_actions.cpp; src:locales/en.json; wiki:Calibration; release:v0.23.12 !#}
Offset sets the difference between the two converters that take turns on channel 1 when interleave is
on. The value is in ADC codes (see {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}).
A small difference
between the two converters shows as a fine comb on the trace.

::: {.callout .jargon}
**Offset.** A fixed difference added to a reading. Here it is the amount by which one converter reads
higher than the other, counted in ADC codes.
:::

**What it changes.** The offset applied to new channel 1 captures. Change it only when the trace shows the
comb while interleave is on, under {{ menu("Device", "Performance", "Interleave CH1") }}.
{{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }} finds the
value for you; this row is for setting it by hand.

The value can be from −16.0 to +16.0 codes, in steps of 0.1 code.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }} and press
   {{ key("MENU") }}. The value is now open for editing. It starts from the offset in force.
3. Press {{ key("→") }} or {{ key("←") }} to change it by 0.1 code. Press {{ key("↑") }} or {{ key("↓") }}
   to change it by the same amount.
4. Press {{ key("MENU") }} to finish. The new value applies to new captures at once, as a preview. It
   is not saved yet. Press {{ key("F4") }} during the edit to go back to the old value.

The row then shows the value in force, for example `-0.3 codes`.

**To keep the preview**, go to {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }}. To drop
it, choose {{ menu("Device", "Scope calibration", "Interleave offset", "Cancel") }}. A preview you leave
without saving stays in force until you choose Cancel, reload the calibration, or restart the instrument.

**What can go wrong.** The field stops at ±16.0 codes. If a zero or gain calibration or an offset measurement
is still running, the screen says {{ says("Finish the calibration first") }}.

{{ board.status }}
