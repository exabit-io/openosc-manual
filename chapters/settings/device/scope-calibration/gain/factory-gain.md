{#! fingerprint: b8b5afc142bc60fc !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/settings_actions.cpp; src:locales/en.json; wiki:Calibration !#}
Factory gain is a read-only row. It shows the gain the factory set for each channel, from the built-in
calibration record. The two values are shown with a slash between them, for example
`x1.23 / x1.20`: the first is CH1 and the second is CH2. Where the record has no gain word for a channel, the row
shows the default, `x1.20`. It shows `none` only where the value cannot be used.

**What it is for.** It shows the factory's own gain for each channel. Choosing Use factory gain makes the
instrument use these factory values again.

**What to do.** Nothing; the row only shows the values. To go back to the factory values for both
channels, choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}.
