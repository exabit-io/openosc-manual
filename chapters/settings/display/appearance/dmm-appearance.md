{#! fingerprint: 4bdc6525349c9175 !#}
{#! sources: src:src/application/instruments/meter_keys.cpp; src:include/openosc/settings/instrument_preferences.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
DMM appearance sets how the multimeter screen looks. It opens the Appearance page of the meter's own menu, the same
page you reach by pressing {{ key("MENU") }} on the meter.

**The rows.**

- {{ says("Base colors") }}: Dark (the default), Amber or Paper.
- {{ says("Base digits") }}: the shape of the digits, {{ choices("panel/meter/measurement/meter-base-digits") }}. IBM is the
  default. Panaplex and Nixie are shown in {{ ref("dmm-tools/analog", "Analog dial") }}.
- {{ says("Customize") }}: a page of its own. It holds the preset (Custom, the default, or Hybrid), each element of the
  screen with its colour, its font and its style, and the resets.
- {{ says("Reading digits size") }}: Normal or Large (the default). Large uses the full width of the screen, with the unit
  above the digits. Normal keeps the unit on the same line as the digits. This changes only the digital reading; the
  analog dial shows its number and unit centred either way.
- {{ says("Layout") }}: a page of its own. It sets the order of the blocks on the multimeter screen: the dial, the
  measurements, the reading and the buttons on the analog face, and the reading, the measurements and the buttons on the
  digital faces.
- {{ says("Bar graph") }} and {{ says("Bar scale unit") }}: each is a switch. Bar scale unit is On by default, and it shows the
  unit after the last number of the bar scale.

**When to change it.** Choose Base colors or Base digits when the reading is hard to see in the room you work in.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "DMM appearance") }} (Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}. The list of the rows above opens.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the row, then press {{ key("MENU") }}.

To go back, press {{ key("F4") }}.
