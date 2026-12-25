{#! fingerprint: 6a91d716e73940bf !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
F4 hold chooses what holding the F4 key does on the oscilloscope's waveform screen. Each choice opens
a panel or a row where you can review its settings.

**The choices.** The same eleven as for F1: {{ says("Probe / MATH") }}, {{ says("AC/DC / MATH") }}, {{ says("Home view") }}, {{ says("Reset zoom & pan") }}, {{ says("Pretrigger + Level 50%") }}, {{ says("Cursor settings") }}, {{ says("Measurements") }}, {{ says("Acquisition") }}, {{ says("Record memory") }}, {{ says("Recorder") }} and {{ says("Interleave CH1") }}.
{{ ref("settings/keys-and-tips/scope-shortcuts/f1-hold", "F1 hold") }} says what each one does.

The default is {{ says("Cursor settings") }}.

**When to change it.** Choose the panel you open most often. Keep Cursor settings if you measure with cursors.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "F4 hold") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open as a
   list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

With Cursor settings, pressing {{ key("F4") }} to go back returns you to the oscilloscope, with the first enabled
cursor selected. To go back to Cursor settings, choose it.
