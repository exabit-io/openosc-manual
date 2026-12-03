{#! fingerprint: 2515eefedf9e3833 !#}
{#! sources: src:src/ui/settings/calibration_rows.cpp; src:src/instrument/zero_calibration.cpp; wiki:Calibration !#}
Gain in force is a read-only row. It shows the gain correction now active for the channel and range you
chose. It is written as a factor, such as `x1.0021`. A value of `x1.0000` means no correction.

**What it means.** A factor above 1 makes the readings bigger; below 1 makes them smaller. A factor of
1.0021 is a correction of about 0.2 %. The factor is the ratio between the voltage you entered and the
voltage the instrument measured with its built-in scale.

**What to do.** Nothing. The row changes by itself after a gain measurement is saved. To remove the
correction, choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}.

A new gain applies to new captures. A capture you are holding keeps the scale it was taken with.
