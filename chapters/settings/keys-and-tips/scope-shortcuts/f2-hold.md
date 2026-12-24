{#! fingerprint: c0403676876ef629 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
F2 hold sets what holding the F2 key does on the oscilloscope's waveform screen.

**The choices.**

- {{ says("Home view") }} (the default): both zero lines are centred, and the pan and the zoom are reset.
- {{ says("Reset zoom & pan") }}: the zoom and the pan are reset, and the channels keep their zero positions.

**When to change it.** Choose Reset zoom & pan if you want to reset the view but keep where each channel's zero
line sits.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Scope shortcuts", "F2 hold") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Display list) and press {{ key("MENU") }}. The choices open as a
   list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To use it, hold {{ key("F2") }} on the oscilloscope.

To go back, choose Home view.
