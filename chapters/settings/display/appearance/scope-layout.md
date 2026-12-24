{#! fingerprint: f29d31cd8af6876c !#}
{#! sources: src:src/application/instruments/layout_keys.cpp; src:include/openosc/settings/screen_arrangement.hpp; src:include/openosc/settings/instrument_preferences.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Scope layout sets the order of the three blocks on the oscilloscope screen: the measurements, the waveform and the
buttons. The default order is measurements, waveform, buttons.

**When to change it.** Change it when you want the waveform higher or lower on the screen, or the measurements where you
look first.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Scope layout") }} (Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}. The panel {{ says("SCOPE LAYOUT") }} opens. Its rows are the positions, Position 1 and so on.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach a position, then press {{ key("MENU") }}. The blocks open as a list.
4. Press {{ key("↑") }} or {{ key("↓") }} to choose the block for that position, then press {{ key("MENU") }}. The other positions shift to match.

Each change is kept at once, and the oscilloscope screen is redrawn in the new order. Press {{ key("F4") }} to leave the panel.

**What can go wrong.** A wrong order is easy to undo: choose the blocks again.
