{#! fingerprint: 2016fcedc2c8deda !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/application/zero_calibration.cpp; src:locales/en.json; wiki:Calibration; wiki:Performance-Profiles !#}
Interleave offset measures the small difference between the two converters when channel 1 runs
interleaved. The difference is measured in ADC codes (see {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}), and it is stored for each run mode separately. The
instrument then corrects that difference in new channel 1 captures. Without a measured value, the two
converters can leave a fine comb on the trace.

**What it changes.** It measures the offset and stores it in the calibration file `scope_interleave.json`,
for the run mode that is running. Only the difference in the DC level is corrected. Gain and timing
differences are not; those are under {{ menu("Device", "Scope calibration", "Interleave gain & timing") }}.

The row shows the value of the run mode in force. It reads `Not measured` until a value is stored for that run
mode, `Measuring...` while the measurement runs, and then the value, for example `+9.8 codes`.

**Before you start.** Set up the instrument, because the measurement refuses to run otherwise.

1. Hold {{ key("MENU") }} to open Settings, then choose
   {{ menu("Device", "Performance", "Interleave CH1") }} and set it to {{ says("On: CH1 alone") }}, or to
   Auto.
2. Set the oscilloscope to channel 1 alone, the time per division to 10 or 25 ns/div, and the trigger to Auto.
3. Connect channel 1 to ground.

**The measurement.**

1. Hold {{ key("MENU") }} to open Settings, and choose
   {{ menu("Device", "Scope calibration", "Interleave offset") }}.
2. Press {{ key("MENU") }} on the row. The screen asks {{ says("GROUND CH1?") }}, with
   {{ says("Measure interleave offset") }} and {{ says("Steady input; this clock only") }}. The first
   choice is {{ says("Cancel") }}. Press {{ key("↓") }} to select the measurement, then press
   {{ key("MENU") }}.
3. Keep channel 1 grounded. The row shows `Measuring...` while the instrument takes its captures.
4. Read the message when it ends. For example, it reads `Interleave offset +9.8 saved (200 MHz)`: the value,
   and the run mode it was measured for.

To stop a measurement early, press {{ key("MENU") }} on the row. The previous value stays in force.

**What can go wrong.**

- {{ says("Turn Interleave CH1 on first (Performance)") }}: interleave is off. Turn it on, as above.
- {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }}: the setup is wrong. Check channel 2 is off, the
  time per division is 10 or 25 ns/div, and Roll and the generator are not in use.
- {{ says("Calibrate Interleave offset first") }} or {{ says("Use CH1 Interleave, Auto and 10/25 ns") }}:
  the instrument is not ready for the next step. Follow the message.
- *Input not quiet (N codes): ground CH1*: the input moved too much. Keep channel 1 at ground and measure again.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: the input is clipped. Ground channel 1 and
  measure again.

A value that is out of range, or a run that is stopped or interrupted, is not saved. The value that was
stored before stays in force. This model has no reset row for this value. To change it, measure again.
