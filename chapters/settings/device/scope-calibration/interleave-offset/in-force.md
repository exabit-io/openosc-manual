{#! fingerprint: a834164e9311701d !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/application/zero_calibration.cpp; wiki:Calibration !#}
In force is a read-only row. It shows the interleave offset that new channel 1 captures use now. It can
differ from the saved value, because a preview you have not saved is in force until you save it, cancel it,
or restart the instrument.

The value is in ADC codes, for example `-0.3 codes`. See {{ menu("Device", "Scope calibration", "Interleave offset", "Offset") }}
for what an offset is.

**What to do.** Nothing. Compare this row with {{ menu("Device", "Scope calibration", "Interleave offset", "Saved") }}.
If they differ, you have a preview. Choose Save to keep it, or Cancel to go back to the saved value.
