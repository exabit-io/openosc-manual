{#! fingerprint: e141a0bccf861223 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/settings/instrument_preferences.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Reading digits size chooses how the multimeter shows its unit, such as V or mV, next to the digits of the
reading.

**The choices.**

- {{ says("Normal") }}: the unit sits on the same line as the digits.
- {{ says("Large") }} (the default): the digits use the full width of the screen, and the unit sits above
  them.

**When to change it.** Choose Normal to keep the unit on the same line as the digits. Keep Large, the default,
for the biggest readout.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Reading digits size") }}, on the {{ row_page("settings/display/reading-digits-size") }} page of the Display list ({{ key("↓") }}), and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

This changes only the digital reading. The analog dial shows its number and unit centred either way. To go back,
choose Large.
