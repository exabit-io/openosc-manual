{#! fingerprint: cc3841c87deefa65 !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu !#}
Keep zoom decides whether the horizontal zoom survives a successful Auto Setup and a change of time per division
while HOLD is on.

**The choices.** {{ says("Off") }} (the default) and {{ says("On") }}.

- Off (the default): the zoom goes back to 1x.
- On: the horizontal zoom is kept. Auto Setup still moves the view back to the trigger.

**When to change it.** Turn it on when you have zoomed in on a part of a signal and want to change the time per division
without losing your place.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "Keep zoom") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The row flips to the
   other choice at once.

To go back, press {{ key("MENU") }} on the row again.
