{#! fingerprint: 07b0edfad6ab9989 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
F4 hold chooses what opens when you hold the F4 key on the oscilloscope's waveform screen. Each choice opens
a panel or a row where you can review its settings.

**The choices.**

- {{ says("Cursor settings") }} (the default).
- {{ says("Measurements") }}.
- {{ says("Acquisition") }}: the Acquisition panel, on its time per division row. The sample rate is shown
  there, but it cannot be set in that panel.
- {{ says("Record memory") }}: the same Acquisition panel, on its record memory row.
- {{ says("Interleave CH1") }}: opens {{ menu("Device", "Performance") }} in the settings, on the interleave row. It
  is shown only on a model that has the interleave control. Both models in this manual have it.

**When to change it.** Choose the panel you open most often. Keep Cursor settings if you measure with cursors.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Scope shortcuts", "F4 hold") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Display list) and press {{ key("MENU") }}. The choices open as a
   list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

With Cursor settings, pressing {{ key("F4") }} to go back returns you to the oscilloscope, with the first enabled
cursor selected. To go back to Cursor settings, choose it.
