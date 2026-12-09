{#! fingerprint: 08dbc7fae87a1e2b !#}
{#! open: ZT-706S, Interleave offset > Start measurement: neither 'Measuring...' nor 'Interleave offset saved' was seen in the one run (from the source), and the firmware version of that run was not recorded. The row 'Auto, active' was seen on its own later (board observed.interleave_auto, 2026-12-09, 0.23.19). No picture. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/acquisition/interleave.hpp; src:include/openosc/calibration/interleave_measurement.hpp; src:src/calibration/interleave_measurement.cpp; src:src/instrument/data_access.cpp; locales/en.json; docs/SCPI_DESKTOP.md; release:v0.23.12; board:observed.performance_page, observed.interleave_offset_page, observed.interleave_offset_measured (the owner's photographs of one ZT-706S, 2026-12-08) !#}
Start measurement finds the offset between the two converters for you, from a grounded channel 1, and saves it.
You do not need to set the value by hand first.

The project's release notes report testing this on a ZT-703S. We saw it run once, on one ZT-706S at 10 ns/div with
channel 1 on a 10:1 probe: after the confirmation, Offset, In force and Saved all read
{{ board.observed.interleave_offset_measured.saved }}, where before Offset and In force had read
{{ board.observed.interleave_offset_measured.before }} and Saved {{ says("Factory") }}. Your value will be
your own instrument's.

**Before you start.** The measurement runs only when the setup is right, and the
{{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} row must read {{ says("Auto, active") }} (or
{{ says("On, active") }}, if you chose On).

1. Disconnect channel 1 from any circuit, and clip the probe tip to its own ground clip.
2. Hold {{ key("MENU") }} to open Settings. Set {{ menu("Device", "Performance", "Run mode") }} to **280/140**:
   in the list choose `CPU 280 MHz  ADC 140`, and the row then reads `280 MHz`. This model measures the offset only
   there. See {{ ref("settings/device/performance/run-mode", "Run mode") }}.
3. Check that {{ menu("Device", "Performance", "Interleave CH1") }} is not {{ says("Off") }}. The default is
   {{ says("Auto: factory rules") }}.
4. On the oscilloscope, switch channel 2 off, set the trigger to Auto and Roll off, and leave the oscilloscope
   running, not in HOLD.
5. With {{ says("Auto: factory rules") }}, set the time per division to 10 or 25 ns/div.
6. Hold {{ key("MENU") }} to open Settings again, and look at {{ menu("Device", "Performance", "Interleave CH1") }}. If it reads `waits:`,
   the words after it name the first thing that is missing. Put that right and look again.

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
  time per division is not 10 or 25 ns/div, or that Roll is on. The Interleave CH1 row says which. The notice also
  names GEN: that part is for the ZT-703S. On the ZT-706S no generator setting causes it, because its generator is a
  separate module that leaves the capture alone. On one ZT-706S, at a slower time per division, the row read
  `{{ board.observed.performance_page.interleave_ch1 }}` and Start measurement answered with this notice.
- {{ says("Needs Interleave active and trigger Auto") }}: the trigger is not Auto, or Roll is on. There is no Roll at a
  time per division faster than {{ constant("roll.from_ms_per_div") }} ms.
- {{ says("Finish HOLD, calibration or recording first") }}: HOLD is on, or another operation is running.
- {{ says("Factory calibration required") }}: the instrument has no usable factory calibration record.
- *Input not quiet (N codes): ground CH1*: the input is not steady. Ground channel 1 and measure again.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: the input is clipped. Ground channel 1 and measure
  again.
- {{ says("Interleave offset out of range: not saved") }}: the offset is beyond ±16 codes.
- {{ says("No records: interleave offset not saved") }}: no usable capture arrived within five seconds.
- {{ says("Interleave offset interrupted: not saved") }}: a setting changed during the run, or HOLD was pressed.
- {{ says("Cannot save interleave offset") }}: the calibration file could not be written.
