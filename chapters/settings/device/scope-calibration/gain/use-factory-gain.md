{#! fingerprint: 24fe6010b9e3465c !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/zero_calibration.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Use factory gain switches off the gain corrections that you saved. The gain goes back to the factory
values for new captures. Use it to undo a gain measurement or a match that made things worse.

**What it changes.** It switches the gain corrections off. The measured values stay saved in
`scope_gain.json`, so nothing is lost. Saving a new gain measurement switches on every saved gain value
again, not only the one you measured. It does not touch the zero corrections; those are under
{{ menu("Device", "Scope calibration", "Use factory zero") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}, on the {{ row_page("settings/device/scope-calibration/gain/use-factory-gain") }} page of its list, and press {{ key("MENU") }}.
3. The screen asks {{ says("USE FACTORY GAIN?") }} and shows {{ says("Disable user gain") }} and
   {{ says("Saved gain values are kept") }}. The first choice is {{ says("Cancel") }}. Press {{ key("↓") }}
   to select the action, then press {{ key("MENU") }}.
4. Read the message. It says {{ says("Factory gain applies to new captures") }} when it worked.

**What can go wrong.** If the gain file cannot be read or saved, the screen says
{{ says("Gain JSON unread or not saved; unchanged") }}, and nothing changes. While factory gain is
selected, a gain match is refused rather than bringing the saved values back. The screen says
{{ says("Factory gain selected: saved cells would return") }}.
