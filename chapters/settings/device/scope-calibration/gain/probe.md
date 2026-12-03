{#! fingerprint: 21ab687a73cc61eb !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/settings_actions.cpp; src:locales/en.json; wiki:Calibration !#}
Probe is a read-only row. It shows the probe ratio of the channel chosen in Channel, for example
`1:1 (input CH1)`. A ratio of 10:1 means a 10× probe.

**What it is for.** The probe ratio tells the instrument how the voltage at the probe tip is reduced
before it reaches the input. The ratio comes from the channel's own settings on the oscilloscope. It is not
changed here.

**What to do.** Set the probe ratio on the oscilloscope's channel panel, before you start a gain
measurement. The Gain page then shows the new ratio.

The measurement uses the ratio once, so you can calibrate with a 10× probe. Check the row before you start:
a wrong ratio gives a wrong gain.
