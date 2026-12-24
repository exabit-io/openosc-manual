{#! fingerprint: 54efac193b34817a !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Controls; wiki:Settings-Menu !#}
Top bar counter chooses what the small figure in the top bar of the screen shows: the screen's frame rate,
the sample rate, or nothing.

::: {.callout .jargon}
**FPS.** Frames per second: how many times the screen is redrawn each second. A higher number means the
picture is being updated more often.
:::

**When to change it.** Choose Sample rate on the oscilloscope when you want to see how fast it samples.
Choose Off to remove the figure from the top bar.

The choices are {{ says("Off") }}, {{ says("FPS") }} (the default) and {{ says("Sample rate") }}. The sample rate is
shown only on the oscilloscope; on the other screens the figure is blank.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Status bar", "Top bar counter") }} and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it. The top bar changes at once.

To go back, choose FPS.
