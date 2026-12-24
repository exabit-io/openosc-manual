{#! fingerprint: ffd6af795c73b3b9 !#}
{#! sources: src:src/application/instruments/layout_keys.cpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Controls; wiki:Settings-Menu !#}
Generator layout is not a choice. It opens a panel, GENERATOR LAYOUT, in which you set the order of the
blocks on the generator screen: the frequency, the preview of the waveform, and the buttons. The default order
is frequency, preview, buttons.

**When to change it.** Change it when you want the control you use most at the top of the generator screen.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Generator layout") }}, on the {{ row_page("settings/display/appearance/generator-layout") }} page of the Display list ({{ key("↓") }}), and press {{ key("MENU") }}. The panel
   {{ says("GENERATOR LAYOUT") }} opens. Its rows are the positions, Position 1 and so on.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach a position, then press {{ key("MENU") }}. The blocks open as
   a list.
4. Press {{ key("↑") }} or {{ key("↓") }} to choose the block for that position, then press {{ key("MENU") }}.
   The other positions shift to match.

Each change is kept at once, and the generator screen is redrawn in the new order. Press {{ key("F4") }} to
leave the panel.

**What can go wrong.** A wrong order is easy to undo: choose the blocks again.
