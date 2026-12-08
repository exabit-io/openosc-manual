{#! fingerprint: 2016fcedc2c8deda !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:src/application/interleave_calibration.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/calibration/interleave_measurement.hpp; src:src/calibration/interleave_measurement.cpp; src:locales/en.json; wiki:Calibration; wiki:Performance-Profiles !#}
Interleave offset measures the small difference between the two converters when channel 1 runs interleaved. The
converters read a few ADC codes apart, and that shows as a fine comb on the trace. The measurement finds the
difference for the run mode that is running and stores it. The instrument then corrects it in new channel 1
captures. Only the difference in the DC level is measured and corrected. Gain and timing differences are not;
those are under {{ menu("Device", "Scope calibration", "Interleave gain & timing") }}.

ADC codes are explained under {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}.

**The row.** The row shows the value of the run mode in force. It reads {{ says("Not measured") }} until a value is stored
for that run mode, {{ says("Measuring...") }} while the measurement runs, and then the value, for example `+9.8 codes`.

**Before you start.** The measurement runs only when the setup is right.

1. Hold {{ key("MENU") }} to open Settings, then choose
   {{ menu("Device", "Performance", "Interleave CH1") }} and set it to {{ says("On: CH1 alone") }} or to
   {{ says("Auto: CH1, 10/25 ns") }}. Auto works only in the 200/100 and 280/140 run modes.
2. Set the oscilloscope to channel 1 alone, the trigger to Auto, Roll off, and RUN on. Set the time per division to
   10 or 25 ns/div too: that is recommended, and Auto interleave needs it.
3. Take the channel 1 probe off any circuit, and connect its tip to its own ground clip.

**The measurement.**

1. Hold {{ key("MENU") }} to open Settings, and choose
   {{ menu("Device", "Scope calibration", "Interleave offset") }}.
2. Press {{ key("MENU") }} on the row. The screen asks {{ says("GROUND CH1?") }}, with
   {{ says("Measure interleave offset") }} and {{ says("Steady input; this clock only") }}. The first
   choice is {{ says("Cancel") }}. Press {{ key("↓") }} to select the measurement, then press
   {{ key("MENU") }}.
3. Keep channel 1 grounded. The row shows {{ says("Measuring...") }} while the instrument takes four captures.
4. Read the message when it ends. For example, it reads `Interleave offset +9.8 saved (200 MHz)`: the value, and
   the run mode it was measured for.

To stop a measurement early, press {{ key("MENU") }} on the row. The screen says
{{ says("Interleave offset cancelled") }}, and the previous value stays in force.

**What can go wrong.**

- {{ says("Turn Interleave CH1 on first (Performance)") }}: interleave is off. Turn it on, as above.
- {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }}: channel 2 is on. With Auto interleave, it can also mean the
  time per division is not 10 or 25 ns/div, Roll is on, the run mode is 360/90, or the generator output is on with
  a wave made by its converter (every output but a square made with PWM: see
  {{ ref("generator/level-dac", "Output level") }}). The Interleave CH1 row names what it waits for first. Change
  the setup, as above.
- {{ says("Factory calibration required") }}: the instrument has no usable factory calibration record, so the
  offset cannot be saved.
- {{ says("Needs Interleave active and trigger Auto") }}: the trigger is not Auto, or interleave is not active. Roll
  being on also causes it: choose a time per division faster than {{ constant("roll.from_ms_per_div") }} ms, where
  there is no Roll.
- {{ says("Finish HOLD, calibration or recording first") }}: another operation is running, or HOLD is on.
- *Input not quiet (N codes): ground CH1*: the input is not steady. Its spread is more than 10 codes. Keep channel 1
  at ground and measure again.
- {{ says("Input at the ADC limit: ground CH1, not saved") }}: the input is clipped. Ground channel 1 and measure
  again.
- {{ says("Interleave offset out of range: not saved") }}: the measured offset is beyond ±16 codes.
- {{ says("No records: interleave offset not saved") }}: no usable capture arrived within five seconds.
- {{ says("Interleave offset interrupted: not saved") }}: a capture setting was changed, the run mode was changed,
  HOLD was turned on, the trigger was set away from Auto, or interleave was switched off during the run.
- {{ says("Cannot save interleave offset") }}: the calibration file could not be written.

In each case the value that was stored before stays in force. Use factory zero does not change this value. This
model has no reset row for it, so to change it, measure again.
