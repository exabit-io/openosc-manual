{#! fingerprint: 36ec80177413384b !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; wiki:Controls; wiki:Settings-Menu !#}
Power-off hold sets how long you must hold the red {{ key("POWER") }} key to switch the instrument off.
A shorter hold is quicker. A longer hold is less likely to switch the instrument off by accident.

**When to change it.** Choose a shorter hold if two seconds feel too long. Choose a longer one if the
instrument switches off by accident.

The choices are 1 s, 1.5 s and 2 s. The default is 2 s.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Power-off hold") }}, on the {{ row_page("settings/device/power/power-off-hold") }} page of its list (Power itself is on the {{ row_page("settings/device/power") }} page of Device), and press {{ key("MENU") }}. The choices open as
   a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the time you want.
4. Press {{ key("MENU") }} to choose it.

**How it works.** Hold {{ key("POWER") }}. The screen shows a bar, labelled
{{ says("Hold to power off") }}, that fills as you hold. Keep holding until the hold time has passed,
and the instrument switches off. Release the key before then to cancel.

The settings are saved when the instrument switches off.

To go back, choose 2 s.
