{#! fingerprint: 6a01f7da870ede0b !#}
{#! sources: src:src/application/instruments/layout_keys.cpp; src:src/application/settings/actions.cpp; src:include/openosc/storage/layout.hpp; wiki:Settings-Menu !#}
Use built-in theme switches the screens back to the look that comes with the firmware. It is an action: one
press does it.

**What it changes.** The colours and the layout of the screens. Your theme file, /openosc/UI/theme.json, is not
deleted. The top line of the Appearance page then reads {{ says("Theme: Built-in") }}. To use your theme again,
choose {{ menu("Display", "Appearance", "Theme", "Reload theme JSON") }}, which reads {{ says("Theme: Custom JSON") }}.

**When to use it.** When the screen is hard to read because of your theme, or after a theme file that does not
load the way you want.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Theme", "Use built-in theme") }} (Theme is a page of Appearance, and Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}.
3. The screens redraw in the built-in look at once.

If the built-in theme is already in use, the action does nothing.
