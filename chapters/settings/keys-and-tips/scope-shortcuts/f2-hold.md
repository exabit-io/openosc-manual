{#! fingerprint: ebcd602b0537de76 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
F2 hold sets what holding the F2 key does on the oscilloscope's waveform screen.

**The choices.** The same eleven as for F1: {{ says("Probe / MATH") }}, {{ says("AC/DC / MATH") }}, {{ says("Home view") }}, {{ says("Reset zoom & pan") }}, {{ says("Pretrigger + Level 50%") }}, {{ says("Cursor settings") }}, {{ says("Measurements") }}, {{ says("Acquisition") }}, {{ says("Record memory") }}, {{ says("Recorder") }} and {{ says("Interleave CH1") }}.
{{ ref("settings/keys-and-tips/scope-shortcuts/f1-hold", "F1 hold") }} says what each one does.

The default is {{ says("Home view") }}.

**When to change it.** Choose {{ says("Reset zoom & pan") }} if you want to reset the view but keep where each
channel's zero line sits.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "F2 hold") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of Keys & tips) and press {{ key("MENU") }}. The choices open as a
   list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To use it, hold {{ key("F2") }} on the oscilloscope.

To go back, choose {{ says("Home view") }}.
