{#! fingerprint: f4d6225fb1fdd3b7 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:include/openosc/ui/settings/calibration_rows.hpp; src:src/application/zero_calibration.cpp; wiki:Calibration !#}
Reference at tip is the exact DC voltage you will apply to the probe tip during a gain measurement. You
type in the voltage you measured with a multimeter, for example 3.300 V from a regulated supply. Its sign is the
one the meter shows with its black lead on the source's return, the point where the probe's ground clip goes.

**Entering it.** The value has a resolution of 1 mV, and the row shows it in volts with three decimals, for
example `3.300V`. It can be positive or negative. The field accepts values up to ±400 V. That is only the range
of the field, not what the input can take: see {{ ref("safety/limits", "What the inputs can take") }}. The default
is 3.300 V.

**When to change it.** Set it to the voltage that the supply really gives, as measured with a multimeter. Never
change it only to make a figure fit. The value must give 40 to 110 ADC codes on the chosen range, counted without
the sign, see
{{ menu("Device", "Scope calibration", "Gain", "Expected span") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Reference at tip") }} and press {{ key("MENU") }}.
   The value is now open for editing.
3. Press {{ key("→") }}, {{ key("←") }}, {{ key("↑") }} or {{ key("↓") }} to change it by the size set in
   {{ menu("Device", "Scope calibration", "Gain", "Reference step") }}.
4. Press {{ key("MENU") }} to keep the value. Press {{ key("F4") }} to go back to the old one.

**What can go wrong.** A wrong reference gives a wrong gain. The gain is only as accurate as the voltage
you enter, so measure that voltage first. With this instrument's own meter, select DC volts and check the three
things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, then take the meter's leads off and press
{{ key("MODE") }} to go back to the scope before the probe goes on.
