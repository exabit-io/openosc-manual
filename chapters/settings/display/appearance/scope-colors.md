{#! fingerprint: 8af59a6c34b1882a !#}
{#! sources: src:src/application/instruments/analyze_keys.cpp; src:include/openosc/settings/scope_appearance.hpp; src:include/openosc/settings/instrument_preferences.hpp; src:src/application/instruments/theme_keys.cpp; src:locales/en.json; wiki:Settings-Menu; screenshot scope-colors-2 !#}
Scope colors sets the colours of the oscilloscope screen: the background, the panels, the text, the grid, each channel,
the maths trace, the reference, the cursors, the trigger marker and the readouts. It opens the {{ says("COLORS") }} panel.

**The choices.** {{ says("Scheme") }} sets a starting set of colours: {{ says("Current") }} (the default, the colours of the
{{ ref("settings/display/appearance/theme", "theme") }} in use), {{ says("High contrast") }}, {{ says("Daylight") }} and {{ says("Amber") }}. {{ says("Element") }} chooses one
part of the screen. {{ says("Color") }} then sets that part's colour: {{ says("Default") }} keeps the scheme's colour, and the
other choices are the sixteen colours from White to Paper. The rows {{ says("Red") }}, {{ says("Green") }} and {{ says("Blue") }} then set
how much red, green and blue the colour you chose is mixed from.

**What can go wrong.** A colour that is hard to see can be put back. {{ says("Reset element") }} takes back your change
to the chosen element, and {{ says("Reset all") }} takes back every colour you
changed. The scheme stays as you set it.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Scope colors") }} (Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}. The {{ says("COLORS") }} panel opens.
3. Choose {{ says("Element") }}, press {{ key("MENU") }}, and pick the part of the screen.
4. Choose {{ says("Color") }}, press {{ key("MENU") }}, and pick the colour. The screen changes at once.

To keep what you see as a theme, go down to {{ says("Save colors as new theme") }}, below {{ says("Reset all") }} on the
second page of the panel, and press {{ key("MENU") }}.
{{ ref("settings/display/appearance/theme", "Save the Scope's colours as a theme") }} says what it makes.

{{ shot("scope-colors-2", "The second page of the COLORS panel, with the one row Save colors as new theme.") }}

Press {{ key("F4") }} to leave the panel.
