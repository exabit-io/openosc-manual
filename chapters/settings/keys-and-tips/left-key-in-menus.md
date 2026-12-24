{#! fingerprint: 75b8aaf9207b2174 !#}
{#! sources: src:src/ui/editors/property_navigator.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Controls; wiki:Settings-Menu !#}
Left key in menus decides what the left arrow does inside menus and lists. By default it goes back, like
{{ key("F4") }}. With Step, it moves to the previous choice instead, and it can switch a setting off.

**When to change it.** Choose Step if you want the left arrow to step through choices rather than leave the
menu. Keep Back, the default, if the left arrow should leave a menu.

The choices are {{ says("Back") }} (the default) and {{ says("Step") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Left key in menus") }} and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach {{ says("Step") }} or {{ says("Back") }}.
4. Press {{ key("MENU") }} to choose it.

**With Step.** {{ key("←") }} moves to the previous choice in an open list, and it does not wrap round to the
end. On a switch, {{ key("←") }} turns it off. {{ key("F4") }} still goes back one level, or cancels an open
list.

To go back, choose Back.
