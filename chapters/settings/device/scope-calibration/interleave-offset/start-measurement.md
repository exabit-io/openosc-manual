{#! fingerprint: 08dbc7fae87a1e2b !#}
{#! open: ZT-706S, Interleave offset > Start measurement: not run on a ZT-706S (release:v0.23.12 names a ZT-703S only), and no picture. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/acquisition/interleave.hpp; src:include/openosc/calibration/interleave_measurement.hpp; src:src/calibration/interleave_measurement.cpp; locales/en.json; docs/SCPI_DESKTOP.md; release:v0.23.12 !#}
Start measurement finds the offset between the two converters for you, from a grounded channel 1, and saves it.
You do not need to set the value by hand first.

The project's release notes report testing this on a ZT-703S, not on a ZT-706S.

**Before you start.** The measurement runs only when the setup is right.

1. Disconnect channel 1 from any circuit, and clip the probe tip to its own ground clip.
2. Hold {{ key("MENU") }} to open Settings. Set {{ menu("Device", "Performance", "Run mode") }} to **280/140**.
   This model measures the offset only there. See {{ ref("settings/device/performance/run-mode", "Run mode") }}.
3. Check that {{ menu("Device", "Performance", "Interleave CH1") }} is not {{ says("Off") }}. The default is
   {{ says("Auto: factory rules") }}.
4. On the oscilloscope, switch channel 2 off, set the trigger to Auto and Roll off, and leave the oscilloscope
   running, not in HOLD.
5. With {{ says("Auto: factory rules") }}, set the time per division to 10 or 25 ns/div.

**The measurement.**

1. Hold {{ key("MENU") }} to open Settings, and choose
   {{ menu("Device", "Scope calibration", "Interleave offset", "Start measurement") }}.
2. Press {{ key("MENU") }}. The screen asks {{ says("GROUND CH1?") }}. The first choice is
   {{ says("Cancel") }}. Press {{ key("↓") }} to select {{ says("Measure interleave offset") }}, then press
   {{ key("MENU") }}.
3. Keep channel 1 grounded. The row shows {{ says("Measuring...") }} while the instrument takes four captures.
4. At the end, the screen says {{ says("Interleave offset saved") }}. The new value is in force, and the
   {{ ref("settings/device/scope-calibration/interleave-offset/in-force", "In force") }} and
   {{ ref("settings/device/scope-calibration/interleave-offset/saved", "Saved") }} rows show it. You do not need
   to press Save.

To stop a measurement early, press {{ key("MENU") }} on the row again. The screen says
{{ says("Interleave offset cancelled") }}, and the previous value stays in force.

Afterwards, set the run mode back to 200/100 if you use the instrument with a computer: USB data does not work
at 280/140.

**What can go wrong.** In each case the value from before stays in force.

- {{ says("Turn Interleave CH1 on first (Performance)") }}: Interleave CH1 is Off.
- A message that ends in `280 MHz`: another run mode is running. Choose 280/140.
- {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }}: channel 2 is on. With Auto, it can also mean that the
  time per division is not 10 or 25 ns/div, or that Roll is on.
- {{ says("Needs Interleave active and trigger Auto") }}: the trigger is not Auto, or Roll is on.
- {{ says("Finish HOLD, calibration or recording first") }}: HOLD is on, or another operation is running.
- {{ says("Factory calibration required") }}: the instrument has no usable factory calibration record.
- *Input not quiet (N codes): ground CH1*: the input is not steady. Ground channel 1 and measure again.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: the input is clipped. Ground channel 1 and measure
  again.
- {{ says("Interleave offset out of range: not saved") }}: the offset is beyond ±16 codes.
- {{ says("No records: interleave offset not saved") }}: no usable capture arrived within five seconds.
- {{ says("Interleave offset interrupted: not saved") }}: a setting changed during the run, or HOLD was pressed.
- {{ says("Cannot save interleave offset") }}: the calibration file could not be written.
