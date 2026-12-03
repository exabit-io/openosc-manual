{#! fingerprint: 6aea243dc22579cc !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Saved is a read-only row. It shows the interleave offset stored in the calibration file. When the file has
no offset of its own, the row shows {{ says("Factory") }}, and the instrument uses the built-in value.

**What to do.** Nothing. The value here is the one the instrument uses after a restart, or after you
choose Cancel. To store the value in force, choose {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }}.
To remove your own offset, choose {{ menu("Device", "Scope calibration", "Interleave offset", "Reset to factory") }}.
