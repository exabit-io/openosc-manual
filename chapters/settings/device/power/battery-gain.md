{#! fingerprint: 966e29affbb4ce06 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/power/battery.hpp; src:src/application/power_policy.cpp; src:src/application/settings_actions.cpp; wiki:Settings-Menu !#}
Battery gain is a calibration value. It corrects the battery level the instrument shows. It does not
change the battery itself, and it does not change when the instrument switches off for a low battery.

**What it corrects.** The gain scales the displayed battery voltage by a percentage. A gain of +1.0 %
makes every shown voltage 1 % higher. The battery level shown on the top bar changes with it, as the
volts, the percentage or the icon, chosen under {{ menu("Display", "Battery") }}.

**When to change it.** Only when the battery reading on the instrument differs from a reference
multimeter. Measure the battery with the multimeter first, then set the gain so the instrument shows the
same voltage. Use {{ menu("Device", "Power", "Battery offset") }} for a fixed difference instead.

The range is −10.0 % to +10.0 %. The default is 0.0 %.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Battery gain") }} and press {{ key("MENU") }}. The value is now
   open for editing.
3. Press {{ key("→") }} or {{ key("←") }} to change the gain by 0.1 %. Press {{ key("↑") }} or
   {{ key("↓") }} to change it by 1 %.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to go back to the old value.

**What it does not change.** The low-battery shutdown always uses the factory scale. The gain
cannot make the instrument switch off earlier or later.
