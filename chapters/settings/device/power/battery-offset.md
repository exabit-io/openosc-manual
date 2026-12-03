{#! fingerprint: 6010100f4bf25ee6 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/power/battery.hpp; src:src/application/power_policy.cpp; src:src/application/settings_actions.cpp; wiki:Settings-Menu !#}
Battery offset is a calibration value. It corrects the battery level the instrument shows by adding a
fixed number of millivolts (mV). A millivolt is a thousandth of a volt. Like the gain, it changes only
what is shown, not the battery.

**What it corrects.** The offset is added to the displayed battery voltage. An offset of +20 mV makes
every shown voltage 20 mV higher. The battery level on the top bar changes with it, as the volts, the
percentage or the icon, chosen under {{ menu("Display", "Battery") }}.

**When to change it.** Only when the battery reading on the instrument differs from a reference
multimeter by a fixed amount. Measure the battery with the multimeter first, then set the offset so the
instrument shows the same voltage. Use {{ menu("Device", "Power", "Battery gain") }} for a difference that
grows with the voltage.

The range is −250 mV to +250 mV. The default is 0 mV.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Battery offset") }} and press {{ key("MENU") }}. The value is now
   open for editing.
3. Press {{ key("→") }} or {{ key("←") }} to change the offset by 5 mV. Press {{ key("↑") }} or
   {{ key("↓") }} to change it by 50 mV.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to go back to the old value.

**What it does not change.** The low-battery shutdown always uses the factory scale. The offset
cannot make the instrument switch off earlier or later.
