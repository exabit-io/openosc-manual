{#! fingerprint: a27c03a669ed4f62 !#}
{#! sources: src:include/openosc/ui/components/profile_glyph.hpp; src:src/ui/application_view.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; wiki:Settings-Menu; wiki:Performance-Profiles !#}
Clock indicator adds a letter to the top bar of the oscilloscope. The letter names the run mode that is
running: L for 200/100, M for 280/140 and H for 360/90. See
{{ menu("Device", "Performance", "Run mode") }} for what each run mode is.

**When to change it.** Turn it on when you switch run modes often and want to see which one is running
without opening the menu.

The choices are {{ says("Off") }} (the default) and {{ says("On") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Status bar", "Clock indicator") }} and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach {{ says("On") }} or {{ says("Off") }}.
4. Press {{ key("MENU") }} to choose it.

To go back, choose Off.
