{#! fingerprint: c825237b94859407 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu; wiki:Controls !#}
AUTO key sets what the AUTO key does on the oscilloscope's waveform screen. There are two ways it can work,
Quick and Classic. Quick starts Auto Setup with a short press. Classic starts it with a two-second hold.

**The choices.**

- {{ says("Quick: tap setup") }} (the default): a short press starts Auto Setup, or cancels it if it is
  running. Holding for two seconds opens Zoom & Pan.
- {{ says("Classic: hold setup") }}: a short press resets the pan, or cancels Auto Setup if it is running.
  Holding for two seconds starts Auto Setup.

**When to change it.** Choose Classic if you are used to the AUTO key resetting the pan with a tap, and
starting Auto Setup with a hold. Keep Quick, the default, to start Auto Setup with a tap.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "AUTO key") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open
   as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose Quick: tap setup.
