{#! fingerprint: 0f843de3f7fbd074 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Cancel drops a preview of the interleave offset. The value in force goes back to the saved value. Nothing
is written to the file.

**When to use it.** After you have changed the Offset row and decided not to keep the change.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Interleave offset", "Cancel") }}, on the {{ row_page("settings/device/scope-calibration/interleave-offset/cancel") }} page of its list, and press {{ key("MENU") }}.
3. Read the message. It says {{ says("Saved interleave offset in force") }}.
