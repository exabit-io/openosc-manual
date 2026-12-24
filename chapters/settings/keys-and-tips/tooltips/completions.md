{#! fingerprint: 166731c336a06653 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Completions is the notice that says an operation finished as expected, for example
{{ says("Trigger centered") }} or a file that has been saved.

**When to change it.** Turn it off if you do not need the confirmation. The operation still finishes the same way.

The choices are {{ says("Off") }} and {{ says("On") }} (the default).

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Tooltips", "Completions") }} (Tooltips is on the {{ row_page("settings/keys-and-tips/tooltips") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose On.
