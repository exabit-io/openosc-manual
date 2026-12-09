{#! fingerprint: 80022b7ea33d335e !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Reset to factory puts back the interleave offset that this unit's built-in record holds, and saves it. Use it
to undo an offset of your own, typed in or measured, when it made the trace worse. Your value is not kept:
to have it again, you measure or type it again.

**What it changes.** The value in force and the saved value both go back to the built-in value. The file
`scope_interleave.json` is written with no offset of its own, so the Saved row then reads
{{ says("Factory") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Interleave offset", "Reset to factory") }}, on the {{ row_page("settings/device/scope-calibration/interleave-offset/reset-to-factory") }} page of its list, and press
   {{ key("MENU") }}.
3. Read the message. It says {{ says("Factory interleave offset saved") }} when it worked.

**What can go wrong.** If the file cannot be written, the screen says
{{ says("Interleave JSON not saved; unchanged") }}. Then the offset in force does not change.
