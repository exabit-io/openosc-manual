{#! fingerprint: 84345fdb2f811c64 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/platform/idle_policy.hpp; src:src/application/power_policy.cpp; wiki:Settings-Menu !#}
Idle backlight sets how bright the screen is once the backlight timeout has run out. Off makes the
screen completely dark. A level of 5 % to 25 % keeps it dimly lit.

The level is never brighter than the working brightness set under
{{ menu("Display", "Brightness") }}. If the level is higher, the working brightness is used.

**When to change it.** Choose a dim level when you want a faint light while the instrument waits. Choose
Off for a dark screen. This row does nothing unless {{ menu("Device", "Power", "Backlight timeout") }}
is set to a time.

The choices are {{ says("Off") }} (the default), 5%, 10%, 15%, 20% and 25%.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Idle backlight") }} (Power is on the {{ row_page("settings/device/power") }} page of Device) and press {{ key("MENU") }}. The choices open
   as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the level you want.
4. Press {{ key("MENU") }} to choose it.

**What can go wrong.** With Off, the first key press after the screen has gone dark only lights the
screen. The key does not also do its job, so press it again. With a level of 5 % or more, the screen
stays visible, and the key works as usual.

To go back, choose Off.
