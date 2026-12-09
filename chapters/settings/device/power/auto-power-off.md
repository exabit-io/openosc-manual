{#! fingerprint: 7ed1aa27a72f98ac !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/platform/idle_policy.hpp; src:src/application/power_policy.cpp; locales/en.json; wiki:Settings-Menu !#}
Auto power off switches the instrument off after a set time with no activity. It protects the battery
when you forget to switch the instrument off.

**When to change it.** Choose a time that suits how you work. Choose Off if the instrument must stay on
until you switch it off yourself.

The choices are {{ says("Off") }} (the default), 15 min, 30 min and 60 min.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Auto power off") }} (Power is on the {{ row_page("settings/device/power") }} page of Device) and press {{ key("MENU") }}. The choices open as
   a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the time you want.
4. Press {{ key("MENU") }} to choose it.

**Warning.** Twenty seconds before it switches off, the screen says
{{ says("Idle power off in 20 seconds") }}. Press any key to keep the instrument on.

**What keeps it on.** Work in progress keeps the instrument on, and the timer waits. This includes a
USB connection to a computer, Remote control, generator output, a recording, Auto Setup, a calibration,
and saving or viewing screenshots. External power does not keep it on: a charger on its own lets the
timer run.

**Older settings.** A settings file from an older version may hold a time that is not in this list. The
row then shows it as, for example, `1 min (old)`. It stays that way until you choose one of the four
times above.
