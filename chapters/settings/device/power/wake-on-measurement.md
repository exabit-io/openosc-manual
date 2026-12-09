{#! fingerprint: 65f967afa820976c !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/application/measurement_wake.hpp; src:src/application/power_policy.cpp; src:src/instrument/scope_capture.cpp; wiki:Settings-Menu !#}
Wake on measurement lets a measurement count as activity. The screen returns to its working brightness,
and the auto power-off timer starts again. The measurement does not count as a key press, and no key
needs to be pressed.

This is useful when you watch a reading or a trace for a long time without touching the keys.

**The choices.**

- {{ says("Off") }}: only key presses count. This is the default.
- {{ says("DMM") }}: a multimeter reading counts when it changes by at least 10 % of the full scale of
  its range. This works only in the multimeter. The millivolt functions do not count.
- {{ says("Scope") }}: a new record from a real trigger counts. This works only in the oscilloscope.
  An Auto timeout, a forced capture or a Roll record does not count.
- {{ says("Both") }}: both rules apply, to the instrument on the screen.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Wake on measurement") }} (Power is on the {{ row_page("settings/device/power") }} page of Device) and press {{ key("MENU") }}. The choices open
   as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose Off.
