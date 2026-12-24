{#! fingerprint: 43706cc02818c989 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:src/application/instruments/auto_setup.cpp; src:src/acquisition/auto_setup.cpp; src:src/acquisition/auto_setup_vertical.cpp; src:src/i18n/catalog.cpp; docs/SCPI_DESKTOP.md; release:v0.23.6; locales/en.json !#}
AUTO vertical offset decides what Auto Setup does with each channel's 0 V line. How Auto Setup works is in
{{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.

**The choices.** {{ choices("settings/keys-and-tips/scope-shortcuts/auto-offset") }}. The default is {{ default("settings/keys-and-tips/scope-shortcuts/auto-offset") }}.

- {{ says("Auto") }}: Auto Setup moves a channel's 0 V line when that lets the waveform be drawn bigger.
- {{ says("Keep 0 V") }}: each channel keeps its 0 V line where you placed it. Auto Setup changes only the volts per
  division around that line. If 0 V is at or beyond an edge of the grid, part of a waveform may stay outside it.

**When to change it.** Choose {{ says("Keep 0 V") }} when you have placed a channel's 0 V line on purpose and do not
want Auto Setup to move it.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "AUTO vertical offset") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices
   open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose {{ says("Auto") }}.
