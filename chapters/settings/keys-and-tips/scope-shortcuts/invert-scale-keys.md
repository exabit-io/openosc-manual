{#! fingerprint: 5159d4e465d3cf33 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Invert scale keys swaps the direction of the arrow keys on the Scale card of the oscilloscope. With it On, Up and
Right choose a smaller V/div and time per division, so the trace gets bigger. Down and Left choose larger ones.

**The choices.** {{ says("Off") }} (the default) and {{ says("On") }}.

**When to change it.** Turn it on when Up has always meant "smaller" to you on other instruments.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "Invert scale keys") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The row flips
   to the other choice at once.

With Off, the default, Up and Right choose a larger V/div and time per division. To go back, press
{{ key("MENU") }} on the row again.
