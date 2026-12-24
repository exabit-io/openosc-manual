{#! fingerprint: 6c76b297abf098c6 !#}
{#! sources: src:src/ui/components/battery_indicator.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/settings_actions.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Battery color sets the colour of the battery reading in the top bar. It changes only the number, which shows as
{{ says("Volts") }} or {{ says("Percent") }} in {{ menu("Display", "Status bar", "Battery") }}. With {{ says("Icon") }} there is no
number, so the row changes nothing on the screen.

**What it does not change.** The icon, the plus sign that shows while the instrument charges, and the low-battery
warning keep their own look. The low-battery warning always takes priority over this row.

**The choices.** {{ says("Default") }} (the default) keeps the colour the screen uses for its text. The other sixteen
choices are colours, from White to Paper: White, Silver, Gray, Graphite, Black, Navy, Amber, Orange, Yellow, Red,
Green, Cyan, Sky, Blue, Violet and Paper.

**When to change it.** Choose a colour that is easy to read against your screen. Choose {{ says("Default") }} to
follow the screen's own text colour.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Status bar", "Battery color") }} (Status bar is on the {{ row_page("settings/display/status-bar") }} page of the Display list) and press {{ key("MENU") }}. The colours open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the colour you want.
4. Press {{ key("MENU") }} to choose it. The number changes at once.

To go back, choose {{ says("Default") }}.
