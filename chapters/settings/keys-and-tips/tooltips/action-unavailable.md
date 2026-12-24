{#! fingerprint: c923fd8a4e15cd40 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:src/application/settings/actions.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Action unavailable is the short notice that says why an action was refused, for example
{{ says("Select Scope first") }} when you try to calibrate with the oscilloscope not selected.

**When to change it.** Turn it off if these notices distract you. The action is still refused; the notice
only tells you the reason.

The choices are {{ says("Off") }} and {{ says("On") }} (the default).

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Tooltips", "Action unavailable") }} (Tooltips is on the {{ row_page("settings/keys-and-tips/tooltips") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open
   as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose On.
