{#! fingerprint: 400c52f8f977fec8 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/power/battery.hpp; src:src/application/power_policy.cpp; src:src/application/settings_actions.cpp; wiki:Settings-Menu; zoyi:Safety Instructions (both manuals, "front or rear cover open") !#}
Battery gain is a calibration value. It corrects the battery level the instrument shows. It does not
change the battery itself, and it does not change when the instrument switches off for a low battery.

**What it corrects.** The gain scales the displayed battery voltage by a percentage. A gain of +1.0 %
makes every shown voltage 1 % higher. The battery level shown on the top bar changes with it, as the
volts, the percentage or the icon, chosen under {{ menu("Display", "Status bar", "Battery") }}.

**When to change it.** Only if the instrument's battery reading differs from a figure you can trust, taken with
a separate meter set to DC volts. The battery is inside the case, and the manufacturer says not to use the instrument with the
front or rear cover open. {% if board.inside is defined %}A reading with the case open and the instrument running is taken by one method only: {{ ref("opening/live", "Measure on the open board while it runs") }}. A metal probe that slips on the board with its cell in can short the cell, which is why that method has its rules. {{ ref("faults/power", "Power, start and charging") }} says whether the reading is needed at all.{% else %}Taking that reading means working on the battery inside the case with the power on, and a metal probe that slips can short the lithium cell. We have not opened a ZT-703S, so this manual gives no step for it. With the case closed there is no reference reading to compare.{% endif %} Without such a figure, leave the
gain at 0.0 %.

**Gain or offset?** One comparison cannot tell them apart, since either one can make a single reading agree. It
takes comparisons at two different battery levels to see whether the difference grows with the voltage.
Use {{ menu("Device", "Power", "Battery correction", "Battery offset") }} for a fixed difference instead.

The range is −10.0 % to +10.0 %. The default is 0.0 %.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Battery correction", "Battery gain") }}, on the {{ row_page("settings/device/power/battery-correction/battery-gain") }} page of its list (Power itself is on the {{ row_page("settings/device/power") }} page of Device), and press {{ key("MENU") }}. The value is now
   open for editing.
3. Press {{ key("→") }} or {{ key("←") }} to change the gain by 0.1 %. Press {{ key("↑") }} or
   {{ key("↓") }} to change it by 1 %.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to go back to the old value.

**What it does not change.** The low-battery shutdown always uses the factory scale. The gain
cannot make the instrument switch off earlier or later.
