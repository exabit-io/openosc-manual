{#! fingerprint: ec9876f40f9925e1 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:include/openosc/acquisition/ranges.hpp; src:src/application/settings_actions.cpp; wiki:Calibration !#}
V/div chooses the range to correct: the input's own range, before the probe ratio. With a 1:1 probe it is the
V/div the screen shows. With a 10:1 probe the screen shows ten times this value. A gain correction applies to
one range only, so you repeat the measurement for each range you use.

The eleven ranges run from 20 mV/div to 10 V/div. The default is 100 mV/div.

**When to change it.** Choose the range you use most for your measurements, then measure its gain. A
reference voltage must give 40 to 110 ADC codes on the range, counted without the sign, so a large reference
needs a large range. The {{ menu("Device", "Scope calibration", "Gain", "Expected span") }} row shows whether the
choice is good.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "V/div") }} and press {{ key("MENU") }}. The
   ranges open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the range you want.
4. Press {{ key("MENU") }} to choose it.

**What can go wrong.** The Gain in force row shows the correction that is now active for the range you
chose. It reads `x1.0000` when there is no correction. Each range has its own value, so a range that
has not been measured can still read `x1.0000` after you measured another.
