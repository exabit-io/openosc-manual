{#! fingerprint: 577fb7a8f4eef0c2 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:src/application/settings_actions.cpp; src:include/openosc/settings/preferences.hpp; wiki:Settings-Menu !#}
Swap CH1/CH2 changes which name and colour each input has on the oscilloscope screen. With it On, the signal on
input 1 is labelled CH2 and the signal on input 2 is labelled CH1.

**When to change it.** Turn it on when you want the signal on input 2 to be shown as CH1.

This is only a display change. It does not change what the inputs measure, the capture or the readings.
A held record is relabelled too.

The choices are {{ says("Off") }} (the default) and {{ says("On") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "Swap CH1/CH2") }} and press {{ key("MENU") }}.
3. The row changes at once. Press {{ key("F4") }} to go back to the previous menu.

To go back, choose it again.
