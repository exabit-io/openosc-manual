{#! fingerprint: 30ed69a50766c723 !#}
{#! sources: src:include/openosc/settings/menu_contrast.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Menu contrast chooses how the menus and their lists are drawn. Theme keeps the colours of the current theme.
High contrast draws the menus black, with white text, so the rows are easier to read.

Only the menus, panels and lists are affected. The instrument screens and the colour samples keep their
colours.

**When to change it.** Choose High contrast when the menu text is hard to read in your light, or when the
theme colours make the selected row hard to see.

The choices are {{ says("Theme") }} (the default) and {{ says("High contrast") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Menu contrast") }}, on the {{ row_page("settings/display/menu-contrast") }} page of the Display list ({{ key("↓") }}), and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it. It takes effect at once: the menu is drawn again in the new style.

To go back, choose Theme.
