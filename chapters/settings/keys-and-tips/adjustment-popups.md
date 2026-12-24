{#! fingerprint: f7779053ed8c9230 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:src/settings/preferences_json.cpp; src:src/application/instruments/scope_adjustments.cpp; src:src/application/instruments/scope_keys.cpp; src:src/application/instruments/editor_keys.cpp; src:src/application/instruments/scope_editor_keys.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/application_view.cpp; release:v0.23.11; release:v0.23.16; locales/en.json !#}
Adjustment pop-ups shows a short message over the picture when a key changes a setting, so that you can read the new
value without going to the cards.

**The choices.** {{ choices("settings/keys-and-tips/adjustment-popups") }}. The default is {{ default("settings/keys-and-tips/adjustment-popups") }}.

- {{ says("Off") }}: no pop-ups. A change of coupling still shows a short notice, such as CH1 AC, and the
  {{ says("Completions") }} row turns that notice off.
- {{ says("DMM") }}: on the multimeter, the pop-up shows the function after the meter confirms it.
- {{ says("Scope") }}: on the oscilloscope, the pop-up shows the new value after a change of volts per division, time per
  division, position, pan, trigger level, trigger mode, slope or coupling, a cursor, the pretrigger or a math scale.
- {{ says("Both") }}: the choices of {{ says("DMM") }} and {{ says("Scope") }} together.

A setting saved as On by an earlier release is read as {{ says("Both") }}.

**When to change it.** Choose a pop-up while you learn the keys, so that the new value is shown over the picture.
Choose {{ says("Off") }} to keep the picture clear.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Adjustment pop-ups") }} and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

A pop-up stays for about a second. A change of screen removes it at once. To go back, choose {{ says("Off") }}.
