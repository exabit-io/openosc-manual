{#! fingerprint: 9978cf8c2f0e9eb1 !#}
{#! sources: src:include/openosc/settings/tooltips.hpp; src:src/ui/settings/properties.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Critical alerts are the notices that must always show. The row says {{ says("Always on") }}, and it cannot
be changed.

These are the notices that matter most: a hardware or measurement result that was not confirmed, factory
calibration that is missing or was replaced by defaults, a low battery and the power-off that follows it, a
failure that loses data or changes the signal output, and a failure while starting, with the settings file, or with
the storage.

**What to do.** Nothing. Choosing the row does nothing. If a critical alert shows, read it before you go on.
