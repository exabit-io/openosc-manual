{#! sources: wiki:Calibration; zoyi:Safety Instructions (PDF p. 6); locales/en.json; src:src/application/zero_calibration.cpp; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:src/application/interleave_calibration.cpp; src:src/application/gain_match.cpp; src:include/openosc/calibration/gain_calibration.hpp; src:src/calibration/gain_calibration.cpp; screenshot troubleshooting-notice; release:v0.23.12; release:v0.23.15 !#}
Each procedure starts from a row in {{ ref("settings/device/scope-calibration", "Scope calibration") }}
({{ menu("Settings", "Device", "Scope calibration") }}). Each row's own page explains its controls. A Settings list
shows four rows at a time: where a row is further down, press {{ key("↓") }} until it shows. Scope calibration itself is
on the {{ row_page("settings/device/scope-calibration") }} page of Device.

### Before you start

- Switch the instrument on and let it warm up for a few minutes. Be on the oscilloscope: from the multimeter,
  these rows answer {{ says("Select Scope first") }}.
- Every procedure asks you to confirm first. The question opens with {{ says("Cancel") }} selected. Press
  {{ key("↓") }} to select the action, then press {{ key("MENU") }}.
- While a procedure runs, the status bar shows {{ says("CALIBRATING") }}.
- In a zero run, {{ key("F4") }}, {{ key("MENU") }} or {{ key("MODE") }} cancels at any time. In a gain or match
  run, {{ key("MENU") }} takes the highlighted row, and {{ key("F4") }} or {{ key("MODE") }} cancels. A result is
  saved only when the whole procedure succeeds.
- A zero or gain run switches the generator off. Afterwards the output stays off, but with the oscilloscope in use the 1 kHz
  reference can come back on the generator output, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.

::: {.callout .jargon}
A **code** is one step of the number the instrument's converter makes from a voltage.
:::

### Hardware zero (PWM)

{{ place("hardware-zero") }}Hardware zero moves the analog offset of both channels, with a signal called PWM, until a grounded input reads
exactly zero. Use it in most cases.

1. Take both probes off any circuit. Ground both inputs: join each probe tip to its ground clip with a short wire or a clip lead, so that the inputs stay grounded without a hand on them.
2. Open {{ ref("settings/device/scope-calibration/hardware-zero-pwm", "Hardware zero (PWM)") }} and press
   {{ key("MENU") }}.
3. The screen asks {{ says("GROUND BOTH SCOPE INPUTS?") }}. Press {{ key("↓") }}, then {{ key("MENU") }}.
4. Leave both inputs grounded, through the wires of step 1, until the progress screen finishes.

If an input is not really grounded, the run fails or stores a wrong zero, so run it again with both inputs
grounded. Corrections do not add up.

### Software zero

Software zero corrects the zero in the measured data, not the analog offset. Use it for a small drift.

1. Disconnect both inputs.
2. Open {{ ref("settings/device/scope-calibration/software-zero", "Software zero") }} and press {{ key("MENU") }}.
3. The screen asks {{ says("DISCONNECT SCOPE INPUTS?") }}. Press {{ key("↓") }}, then {{ key("MENU") }}.

Use one zero at a time. While Hardware zero is in force, Software zero is refused:
{{ says("Hardware zero in force: use factory zero first") }}.

### Gain

{{ place("gain") }}Gain corrects the scale of one range of one channel. You need a steady DC voltage that you know, such as a
regulated 3.3 V or 5 V supply, and a multimeter to measure it.

**The source.** Use one whose **return** you can identify, the side its voltage is counted from, and that you
know is separated from mains. A label or battery operation does not show that. If you do not know both, do not
connect it: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. The voltage must also be
within the limits in {{ ref("safety/limits", "What the inputs can take") }}. Take the most it can give from the source's
label or documents, not from a meter reading. If you cannot establish it, do not connect it.

**Measure it first.** With this instrument's own meter: if the oscilloscope is showing, press {{ key("MODE") }} for
the multimeter. With both leads lifted, select DC volts and check the three things in
{{ ref("dmm-first/battery#check", "Measure a battery") }}. With another meter, set it to DC volts before its leads touch
anything. Put the black lead on the return, then the red lead on the output. Write down the reading with its sign, and
lift both leads. Then press {{ key("MODE") }} to go back to the oscilloscope.

**A worked example: a positive voltage.**

1. Set the probe ratio on the channel first ({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).
2. Open the {{ ref("settings/device/scope-calibration/gain", "Gain") }} page.
3. Set {{ ref("settings/device/scope-calibration/gain/channel", "Channel") }} to the channel you are correcting. The
   {{ ref("settings/device/scope-calibration/gain/probe", "Probe") }} row is read-only: check that it shows yours.
4. Set {{ ref("settings/device/scope-calibration/gain/vdiv", "V/div") }} to the range to correct. This is the
   input range, before the probe ratio: with a 10:1 probe the screen shows ten times this value.
5. Enter the voltage you measured, a positive figure, in
   {{ ref("settings/device/scope-calibration/gain/reference-at-tip", "Reference at tip") }}.
6. Check {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}. It must be from 40 to
   110 codes, counted without the sign. Otherwise {{ says("Expected span must be 40..110 codes") }} and the
   measurement cannot start. Choose another V/div, or apply a different voltage, measure it again and enter what
   you measured. Never change only the number: the gain is computed from it.
7. Take the probe off any circuit. Clip its ground clip to the source's return, and leave it there.
8. Select {{ ref("settings/device/scope-calibration/gain/start-measurement#steps", "Start measurement") }}, on the
   {{ row_page("settings/device/scope-calibration/gain/start-measurement") }} page of the Gain list, and press {{ key("MENU") }}. The screen asks, for the channel you chose, {{ says("CONNECT CH1 TIP TO GND") }}. Press {{ key("↓") }}, then
   {{ key("MENU") }}, to confirm. Hold the tip on the ground clip while the zero is measured.
9. The screen asks you to apply the reference. Move only the tip, to the output you measured, then choose
   {{ says("Reference applied") }} and press {{ key("MENU") }}.
10. The review shows the measured span, the correction and the gain in force. Choose {{ says("Save") }} to keep
   the result, or {{ says("Cancel") }} to discard it. The Gain page then shows again. A correction must be between 0.8 and 1.25.

A new gain applies to new captures. A held capture keeps the scale it was taken with. Before you rely on it, check
it: measure a second voltage that you know on the same V/div, on a new capture.

**A negative voltage.** A gain can also be measured with a voltage below zero, if your source has an output
that is negative against the same return, as one side of a split supply is.

1. Measure that output as before, with the black lead on the return. The meter shows a minus sign.
2. Enter the figure **with its minus sign** in Reference at tip. Expected span is then negative too, and the same
   40 to 110 applies to it without the sign.
3. Follow the steps above. The ground clip stays on the return, and in step 9 the tip goes to the negative output.

Do not make a negative voltage by exchanging the clip and the tip. The clip is joined to the instrument's ground:
it belongs on the return. If the screen answers *failed: reference of the wrong sign*, the sign you entered and
the voltage on the tip do not agree.

### Match the two channels

{{ place("match") }}Match to other channel corrects the gain of one channel so that it reads the same as the other one. It does not check either channel against a known voltage; for that, use {{ ref("calibration/how#gain", "Gain") }}.

1. Use one steady square wave. {% if board.id == "zt703s" %}The oscilloscope's probe
   calibration output is one.{% else %}The probe calibration square wave has been seen at the GEN port of a
   ZT-706S, but its use for this match has not been tested.{% endif %} Join both probe ground clips to the source's
   ground, one and the same point, and then fix both probe tips to its signal with clip leads, so that no hand is needed on them while the keys are pressed. With a source of your own, you must know which point that is and that the source
   is separated from mains, or leave it unconnected: see
   {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
2. Turn both channels on, set DC coupling and RUN, and set the same probe ratio on both channels.
3. Set the same V/div on both channels, so the square wave is large but stays on the screen. The match page says
   {{ says("Under 60 codes: lower V/div") }} or {{ says("Input at the ADC limit: raise V/div") }} if it is not.
4. Open the Gain page, and set Channel to the channel to correct.
5. Select {{ ref("settings/device/scope-calibration/gain/match-to-other-channel", "Match to other channel") }}, on the
   {{ row_page("settings/device/scope-calibration/gain/match-to-other-channel") }} page of the Gain list, and press {{ key("MENU") }}. Then choose {{ says("Measure") }}. The refusals to check are {{ says("Select Scope first") }},
   {{ says("Enable RUN and finish other operations") }} and {{ says("Both channels on, same V/div, DC") }}.
6. The review shows the correction, the resolution and {{ says("Edge delta CH1/CH2") }}, a hint about the probe
   compensation. A correction outside 0.8 to 1.25 is refused: {{ says("Correction outside 0.8..1.25: check probes") }}.
7. With equal probe ratios, choose {{ says("Swap probes") }} to exchange the probes between the channels and
   measure again. The two results together remove the difference between the probes.
8. Choose {{ says("Save") }}. The correction applies to the current range. Repeat it for each range you use.

{% if board.id == "zt703s" %}
### Interleave offset and gain and timing (ZT-703S)

Interleave CH1 is experimental on this model. Its offset is measured on its own.

1. Turn on {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} for the run mode you use.
   Run the oscilloscope with CH1 on, CH2 off, the trigger on Auto.
2. Take the CH1 probe off any circuit, and connect its tip to its own ground clip.
3. Open {{ ref("settings/device/scope-calibration/interleave-offset", "Interleave offset") }} and press
   {{ key("MENU") }}. Confirm {{ says("GROUND CH1?") }}. The row shows {{ says("Measuring...") }}, then the value.
4. Repeat for each run mode you use. Until a run mode has a value, its row shows {{ says("Not measured") }}.

Gain and timing is a separate, experimental measurement,
{{ ref("settings/device/scope-calibration/interleave-gain-and-timing", "Interleave gain & timing") }}, which needs
clean sine waves of 2, 12 and 24 MHz from an external signal generator: the instrument's own sine stops far lower
(see {{ ref("reference/specifications", "Specifications") }}). Connect only a generator whose output ground you know
and that you know is separated from mains. Its saved profile is read only at start, so restart the instrument to use it.
{% endif %}

{% if board.id == "zt706s" %}
### Interleave offset (ZT-706S)

The offset of the interleaved CH1 can be measured or set by hand. The project reports neither as tested on a
ZT-706S; we saw one measurement save a value on one instrument, as
{{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }} says.

**Measure it.**

1. Ground channel 1: connect its probe tip to its ground clip.
2. Choose run mode 280/140 (`CPU 280 MHz  ADC 140` in the list), switch channel 2 off, set the trigger to Auto,
   and keep the oscilloscope running. With Interleave CH1 on Auto, set 10 or 25 ns/div. Before you go on, the
   {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }} row must read {{ says("Auto, active") }} (or
   {{ says("On, active") }}).
3. Open {{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }},
   press {{ key("MENU") }} and confirm {{ says("GROUND CH1?") }}. The value is measured and saved. That page lists
   the messages if it refuses.

**Or set it by hand.**

1. Open {{ ref("settings/device/scope-calibration/interleave-offset", "Interleave offset") }}.
2. Select {{ ref("settings/device/scope-calibration/interleave-offset/offset", "Offset") }} and set it with the arrows.
   Press {{ key("MENU") }} to finish the edit. It applies to new captures at once, as a preview.
3. Choose {{ ref("settings/device/scope-calibration/interleave-offset/save", "Save") }} to keep the value.
   {{ ref("settings/device/scope-calibration/interleave-offset/cancel", "Cancel") }} goes back to the saved value,
   and {{ ref("settings/device/scope-calibration/interleave-offset/reset-to-factory", "Reset to factory") }} to the built-in one.
   These three rows are on the {{ row_page("settings/device/scope-calibration/interleave-offset/save") }} page of the list.
{% endif %}

### When a result takes effect

{{ place("effect") }}Each kind is saved and undone in its own way:

| Procedure | Saved and in use | To switch it off |
| --- | --- | --- |
| Hardware zero, Software zero | as soon as the run succeeds | Use factory zero (both) |
| Gain, Match to other channel | when you choose Save | Use factory gain (both channels, every range) |
| Interleave offset, measured | as soon as the run succeeds | {% if board.id == "zt706s" %}Reset to factory{% else %}no row: measure again{% endif %} |
{% if board.id == "zt706s" %}
| Interleave offset, typed | in use at once, saved by Save | Cancel (before Save), Reset to factory |
{% else %}
| Interleave gain & timing | saved by Save profile, used after a restart | no row: see that page |
{% endif %}

A new result replaces the old one. Switching a correction off does not bring back an older value.

### Reloading and switching corrections off

- After you edit a calibration file on a computer, choose
  {{ ref("settings/device/scope-calibration/reload-calibration-json", "Reload calibration JSON") }}. It asks
  {{ says("RELOAD CALIBRATION JSON?") }} first, with Cancel selected: choose {{ says("Reload") }}, and it reads the
  zero, PWM, gain and interleave-offset files again. It does not reread the ZT-703S gain-and-timing profile.
- {{ ref("settings/device/scope-calibration/use-factory-zero", "Use factory zero") }} switches off both zero
  corrections. {{ ref("settings/device/scope-calibration/gain/use-factory-gain", "Use factory gain") }} switches
  off the gain correction, and the measured values stay in the files. Saving a new gain with Start measurement
  switches all the saved gain values back on, including those you turned off with it. Match to other channel
  behaves differently: with Use factory gain in effect, it refuses to save
  ({{ says("Factory gain selected: saved cells would return") }}).
