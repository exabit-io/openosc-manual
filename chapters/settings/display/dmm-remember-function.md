{#! fingerprint: 6e953fa1899d0121 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/settings_actions.cpp; src:src/application/instruments/meter_keys.cpp; wiki:Settings-Menu; wiki:Multimeter !#}
DMM: remember function makes the multimeter return to the function you last used in a group when you come back to
that group. Each of the multimeter's F1 to F4 keys opens a group of functions. Without this row, returning to a group
brings you back to that group's first function. The remembered functions last only until the instrument is switched
off.

**The choices.** {{ says("Off") }} (the default) and {{ says("On") }}.

**When to change it.** Turn it on when you switch between groups and want each group to return to where you left
it. For example, with both leads lifted, press F2 for the Diode group, then F1 for voltage; pressing F2 again then returns to Diode, not to
that group's first function.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "DMM: remember function") }}, on the {{ row_page("settings/display/dmm-remember-function") }} page of the Display list ({{ key("↓") }}), and press {{ key("MENU") }}. The row flips to the
   other choice at once.

To go back, press {{ key("MENU") }} on the row again.
