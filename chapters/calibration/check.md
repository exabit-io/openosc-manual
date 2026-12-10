{#! sources: board:observed (probe_reference); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: 50 % duty; a TIM13 PWM on the ZT-703S; the module's frame at its default 3.0 V on the ZT-706S); wiki:Calibration !#}
{#! open: A picture of the oscilloscope showing the 1 kHz reference at 500 µs per division with the two time cursors one repeat apart and dT near 1 ms: an emulator shot (shots.yml), for the project lead to decide. !#}
An instrument is trusted when it has agreed with something you already know. This section gives five short checks. Each measures a source whose value you know, or measures one thing a second way, and says what agreement looks like. Make them when the instrument is new to you, after a fall or a repair, and before you calibrate.

**When would I use it.** The first time you use it; after a repair; whenever a reading looks strange; and before a calibration ({{ ref("calibration/when", "When to calibrate") }}), because a calibration treats its source as the truth.

**You need:** the {{ board.label }}, two probes, the test leads, a fresh AA or AAA battery, and a 1 kΩ and a 10 kΩ resistor from {{ ref("practice/parts", "What to buy") }}.

::: {.callout .jargon}
**Tolerance** is how far a part may be from the value printed on it. A 1 % resistor marked 1 kΩ is anything from 990 Ω to 1010 Ω, and a reading agrees with it when it falls in that band.
:::

### 1. The meter on a fresh battery

1. Read the battery as {{ ref("dmm-first/battery", "Measure a battery") }} says.
2. It should read a little over 1.5 V, and that is as exact as we can say. A reading far from that is a setup fault. Check the function and the jack before the leads touch, as {{ ref("dmm-first/battery", "Measure a battery") }} says: a red lead in a current jack across a battery is a short through the fuse.

{% if board.observed is defined %}We have not read a fresh battery with the instrument's own meter.{% else %}We have read none on a {{ board.label }}.{% endif +%}

### 2. The meter on a resistor

1. Measure the 1 kΩ and the 10 kΩ resistor as {{ ref("dmm-first/resistor", "Measure a resistor") }} says. Lay each resistor on the bench, so that no hand holds it, and touch the probes to its two metal ends, one after the other: fingers on the ends add a path of their own and pull a large value down.
2. A reading within a hundredth of the marked value is normal for these resistors. A reading far outside it is a setup fault again, or a poor contact.

{% if board.observed is defined %}We have not measured a resistor with the instrument's own meter.{% else %}We have read none on a {{ board.label }}.{% endif +%}

### 3. The time per division, the cursors and the counter, on the 1 kHz reference

1. Switch the reference on ({{ ref("settings/device/power/generator-reference", "1 kHz reference") }}), keep the generator output off and the oscilloscope on screen. Put the probe on it as {{ ref("scope-first/first-signal", "Put a signal on the screen") }} and {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }} say, with the switch and the channel's ratio matched.
2. Press {{ key("AUTO") }}, then set the time per division to 500 µs ({{ ref("scope-controls/horizontal", "Time per division") }}). One repeat of 1 kHz lasts 1 ms, which is two divisions at 500 µs. Count the divisions from one rising edge to the next: about two.
3. Put the two time cursors on two rising edges one repeat apart ({{ ref("scope-measure/cursors", "Cursors") }}). {{ says("dT") }} reads about 1 ms and {{ says("1/dT") }} about 1 kHz.
4. Switch the hardware counter on for this channel ({{ ref("scope-measure/counter", "The frequency counter") }}). It reads about 1 kHz.

The three should agree with each other and with 1 kHz.
{% if board.observed is defined and board.observed.probe_reference is defined %}
On one pair of ZT-706S, one instrument's oscilloscope read the other's reference at {{ board.observed.probe_reference.frequency }}, and at {{ board.observed.probe_reference.readout_frequency }} on a second look. We cannot say which of the two is the fraction of a per cent away, so use this check to find large faults, not small ones.
{% else %}
We have read none on a {{ board.label }}.
{% endif +%}

{% if board.id == "zt703s" %}
This check has a blind spot. The reference is a timer of the processor itself, planned from the timer clock that runs, so it shares the processor's clock with the time per division: a clock that is off moves both, and the check does not see it.
{% else %}
The reference of the {{ board.label }} is played by the generator module, and the source does not say what clock the module keeps time by, so we cannot say how independent of the oscilloscope's clock this check is.
{% endif %}

The height of the reference is not a check: {% if board.id == "zt703s" %}the firmware gives no figure for it on this model{% else %}the firmware's figure is a nominal 3.0 V, not a standard{% endif %}. {% if board.observed is defined and board.observed.probe_reference is defined %}On one ZT-706S the screen read {{ board.observed.probe_reference.screen_read }} with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }}, a tenth of the signal, so {{ board.observed.probe_reference.peak_to_peak }} peak to peak. With the two matched, the readout was {{ board.observed.probe_reference.readout_peak_to_peak }} with the spikes on the edges counted in.{% else %}We have read none on a {{ board.label }}.{% endif +%}

### 4. One channel against the other on one point

Put the probe of channel 1 and the probe of channel 2 on the same point, the reference or a battery, with both ground clips on the same ground. Set both channels to the same volts per division, the same ratio and DC coupling. The two traces should lie on one line, with the same height and the same shape. If one is higher, the channels' gains differ, and {{ ref("calibration/how", "Running the calibrations") }} has the match of the two channels. We have not measured how close two good channels lie, and we have not compared our own two on one point.

### 5. The meter against the oscilloscope on one battery

Read the battery with the meter, as in check 1. Lift the meter leads and press {{ key("MODE") }} to go back to the oscilloscope. Put the probe's ground clip on the battery's minus end and its tip on the plus end, switch at X1 and the channel at 1:1, DC coupling, and read the level with the voltage cursors. Both readings are of one voltage. They agree closely, but not to the last digit: a cursor can be placed to a small part of a division, and the meter has more digits. We have not measured how closely. If they differ by ten, the probe's ratio is wrong. We have not tried this check.

### When a check fails

Look at the leads, the jacks, the function, the range and the ratio, and repeat the check. If it fails again, {{ ref("calibration/when", "When to calibrate") }} says what a calibration can correct.{% if board.inside is defined %} For a fault inside the instrument, {{ ref("faults/order", "Two instruments, and the order of work") }} is the next step, and {{ ref("opening/live-check", "Check that a reading is right") }} has the checks for readings taken on the open board.{% endif +%}
