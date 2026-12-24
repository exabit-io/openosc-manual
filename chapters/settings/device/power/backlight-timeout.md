{#! fingerprint: 20c4600a3212bdae !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/platform/idle_policy.hpp; src:src/application/power_policy.cpp; wiki:Settings-Menu !#}
Backlight timeout sets how long the screen stays at its working brightness when no key is pressed. When the
time runs out, the screen moves to the idle level set by {{ menu("Device", "Power", "Idle backlight") }}.

**When to change it.** Set a time to save battery, or when the instrument stands on a bench and the
screen does not need to stay bright. Leave it Off if the screen should always stay at its working brightness.

The choices are {{ says("Off") }} (the default), 30 s, 60 s, 120 s, 5 min, 10 min and 30 min.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Backlight timeout") }} (Power is on the {{ row_page("settings/device/power") }} page of Device) and press {{ key("MENU") }}. The choices
   open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the time you want.
4. Press {{ key("MENU") }} to choose it.

**How it behaves.** The timer starts again after every key press. Any key press brings the screen
back to the brightness set under {{ menu("Display", "Brightness") }}. A measurement that counts as
activity under {{ menu("Device", "Power", "Wake on measurement") }} does the same.

With Off, the screen never dims on its own. The Idle backlight row has no effect while this is Off.

To go back, choose Off.
