{#! fingerprint: b3f4eefdcfd6e36d !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Expected span is a read-only row. It shows how many ADC codes the reference voltage gives on the chosen
range, using the built-in scale. A gain measurement needs between 40 and 110 codes. A negative reference gives
negative codes, and then the limit is between −40 and −110 codes.

::: {.callout .jargon}
**ADC code.** One step of the converter's number scale. The converter turns the voltage into a number,
and the number is counted in codes. More codes means a larger voltage on the screen.
:::

**What the row shows.**

- A number of codes between 40 and 110, or between −40 and −110: the reference is usable.
- {{ says("No factory scale") }}: the instrument has no built-in scale to compare with.
- A number under 40 or over 110: the reference is too small or too large for this range. The row says
  which, for example `N codes (under 40)`.

**What to do.** If the row is outside 40 to 110, choose another range in
{{ menu("Device", "Scope calibration", "Gain", "V/div") }}. Or apply a different voltage, measure it with a
multimeter, and enter that figure in {{ menu("Device", "Scope calibration", "Gain", "Reference at tip") }}. Do not
change the figure without changing the voltage: the gain is computed from it. The Start measurement row
refuses to run until the span is in range, and says {{ says("Expected span must be 40..110 codes") }}.
