{#! sources: wiki:Calibration; zoyi:Baseline Calibration (ZT-703S manual, PDF p. 23; ZT-706S manual, PDF p. 23); src:include/openosc/calibration/scope_calibration.hpp; src:src/application/data_display.cpp; src:src/calibration/record.cpp; src:src/update/internal_flash.cpp; src:include/openosc/storage/layout.hpp; locales/en.json; screenshot troubleshooting-notice; src:include/openosc/calibration/zero_sampler.hpp; release:v0.23.15 !#}
The oscilloscope's readings can drift a little from the true value. A grounded input may not sit exactly on
the zero line, the scale of a range may be slightly off, and the two channels may not agree on one signal.
The factory has corrected all of these. Calibration lets you make your own corrections on top of the factory
ones, for the readings you need to be right.

Calibration is for the oscilloscope. The multimeter is not affected by any of the rows in
{{ ref("settings/device/scope-calibration", "Scope calibration") }}.

### What calibration fixes

- **The zero.** With both inputs grounded, the trace should sit on the zero line. Hardware zero and Software
  zero move it there.
- **The scale.** The volts per division of one range should match a DC voltage you know. Gain corrects one
  range of one channel.
- **The match between channels.** Two channels that show one signal should agree. Match to other channel
  corrects the gain of one channel to the other.
- **Interleave.** Interleave CH1 samples CH1 with two converters in turn. Its offset is corrected separately.
  The ZT-703S also has a gain and timing correction for it.

Each correction is stored as a file in `/openosc/CALIBRATION` on the drive. Not all are saved at the same
moment, and not all are undone the same way:
{{ ref("settings/device/scope-calibration/use-factory-zero", "Use factory zero") }} and
{{ ref("settings/device/scope-calibration/gain/use-factory-gain", "Use factory gain") }} switch the zero and
gain corrections off and leave the measured values in the files.
{% if board.id == "zt706s" %}For the interleave offset,
{{ ref("settings/device/scope-calibration/interleave-offset/reset-to-factory", "Reset to factory") }} replaces
your saved value with the built-in one.{% else %}The two interleave corrections have no row that switches them
off.{% endif %} The table in {{ ref("calibration/how#effect", "When a result takes effect") }} has them all.

### What calibration cannot fix

- **It does not repair the instrument.** A damaged input, a broken probe, or a fault inside the instrument is
  not a calibration matter.
- **A bad reference gives a bad correction.** If an input is not really grounded, or the DC voltage you use is
  not the value you enter, the correction is wrong. Calibration cannot tell.
- **A correction that is too large is refused.** The instrument then keeps the correction it had before. A zero run that
  fails ends with the message "failed: input not stable / offset too large".
- **It needs the factory calibration.** The factory calibration is a record built into the instrument. If the
  record is missing or damaged, the instrument shows {{ says("Factory calibration unavailable") }} and the
  Scope runs on built-in defaults. The readings are then approximate, and no calibration can be run until the
  record is back.

{{ shot("troubleshooting-notice", "The notice that the factory calibration is unavailable, as the firmware's screen test draws it, here over a screen with no data.") }}

In this picture, a second message, about the settings file, shares the same box. It has its own cause.
See {{ ref("settings/files-and-usb/reload-settings-json", "Reload settings JSON") }}.

### The factory calibration is never changed

Calibration never changes the factory calibration. The firmware reads the factory record from the
instrument's flash memory. Its flash writer refuses any write below the start of the application code, and the
record lies below it. Calibration writes only the
files in `/openosc/CALIBRATION` on the drive. Those are the corrections described above.

### When to calibrate

- Before you rely on a precise voltage from the oscilloscope, and you have a DC reference you trust.
- When a grounded input does not sit on the zero line.
- When two channels show different readings of one signal.
- When your zero or gain was measured with an OpenOSC earlier than v0.23.15. Since that release, Hardware zero,
  Software zero and the zero step of Gain sample faster than the converter's lowest specified rate in every run
  mode. Run those again to update what an earlier version saved.

Switch the instrument on and let it warm up for a few minutes first. The manufacturer's manual says the
instrument is factory-calibrated, and that a baseline offset can come from large changes in temperature or from
long periods without use. The factory firmware's baseline calibration is a different procedure from the rows here.
Check the probe settings before you calibrate: a wrong probe ratio looks like a calibration problem, and it is
not one.
{{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }} explains the ratio.
