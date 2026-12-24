{#! fingerprint: 5e4b13112b6b206f !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:src/application/instruments/scope_keys.cpp; wiki:Settings-Menu; wiki:Controls !#}
V/div steps decides which volts-per-division values the up and down keys step through on the oscilloscope.

**The choices.** {{ says("1-2-5") }} (the default) steps through the 1-2-5 series, so each step is about twice or
two and a half times the one before. {{ says("All") }} steps through the same values and also stops at 40 mV and 2.5 V,
the two values that the series skips.

**When to change it.** Choose {{ says("All") }} when you need one of the two values in between. Keep {{ says("1-2-5") }} for
the same steps on every range.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "V/div steps") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose {{ says("1-2-5") }}.
