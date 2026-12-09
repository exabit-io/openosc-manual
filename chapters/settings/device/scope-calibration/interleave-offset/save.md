{#! fingerprint: 698e875fc67e56a9 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Save writes the interleave offset in force to the calibration file. After that, the saved value and the
value in force are the same, and the value stays after a restart.

**What it changes.** The file `scope_interleave.json`. Nothing else changes.

**When to use it.** After you have set an offset with {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }}
and checked the trace.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Interleave offset", "Save") }}, on the {{ row_page("settings/device/scope-calibration/interleave-offset/save") }} page of its list, and press {{ key("MENU") }}.
3. Read the message. It says {{ says("Interleave offset saved") }} when the file has been written.

**What can go wrong.** If the file cannot be written, the screen says
{{ says("Interleave JSON not saved; unchanged") }}, and the saved value stays as it was.
