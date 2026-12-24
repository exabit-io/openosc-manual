{#! fingerprint: 8af59a6c34b1882a !#}
{#! sources: src:src/application/instruments/analyze_keys.cpp; src:include/openosc/settings/scope_appearance.hpp; src:include/openosc/settings/instrument_preferences.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Scope colors sets the colours of the oscilloscope screen: the background, the panels, the text, the grid, each channel,
the maths trace, the reference, the cursors, the trigger marker and the readouts. It opens the {{ says("COLORS") }} panel.

**The choices.** {{ says("Scheme") }} sets a starting set of colours: {{ says("Current") }} (the default, the colours the
screen has now), {{ says("High contrast") }}, {{ says("Daylight") }} and {{ says("Amber") }}. {{ says("Element") }} chooses one
part of the screen. {{ says("Color") }} then sets that part's colour: {{ says("Default") }} keeps the scheme's colour, and the
other choices are the sixteen colours from White to Paper. The rows {{ says("Red") }}, {{ says("Green") }} and {{ says("Blue") }} then set
how much red, green and blue the colour you chose is mixed from.

**What can go wrong.** A colour that is hard to see can be put back. {{ says("Reset element") }} takes back your change
to the chosen element, and {{ says("Reset all") }} takes back every change.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Scope colors") }} (Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}. The {{ says("COLORS") }} panel opens.
3. Choose {{ says("Element") }}, press {{ key("MENU") }}, and pick the part of the screen.
4. Choose {{ says("Color") }}, press {{ key("MENU") }}, and pick the colour. The screen changes at once.

Press {{ key("F4") }} to leave the panel.
