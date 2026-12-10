{#! sources: physics: a converter gives each sample a whole number, a code, from a fixed set, so a change smaller than one code is not seen; the number of bits is the base-two logarithm of the number of codes; firmware, the release checkout 545d809, through the constants reader (course/firmware.yml, ex("firmware") and tools/course.py converter_codes): src:include/openosc/acquisition/measurements.hpp (the codes' two ends), src:include/openosc/acquisition/record_depths.hpp (the comment that the record is a budget of 8-bit samples), src:include/openosc/acquisition/ranges.hpp (the volts per division), src:src/application/instruments/scope_keys.cpp (a stopped, calibrated record is redrawn at the volts per division then set), src:src/data/csv.cpp (the header lines of a saved record: for each channel mV_div, probe and volts_code), src:include/openosc/generator/capabilities.hpp (the ZT-706S module's amplitude step, nominal); volts per code are each unit's stored calibration and the firmware gives no figure for them, so none is worked here; board:inside through tools/blocks.py (the front end and ADC blocks); this manual: scope-controls/vertical, scope-measure/cursors, scope-first/run-stop, files/captures, generator/waveforms, generator/level-module, generator/level-dac, inside/blocks, between/sampling, between/limits !#}
{#! open: The staircase measurement rests on a stopped record being redrawn at a new volts per division. That is read from the firmware (src/application/instruments/scope_keys.cpp), for a calibrated record only, and has not been seen on an instrument of ours. The section says to see that the picture was stopped first and that the channel is calibrated, and nothing more. !#}
{% set c = ex("converter-codes") %}
{{ ref("between/sampling", "Taking a voltage at moments") }} said when the oscilloscope takes the voltage. This section is about what it keeps. It does not keep the voltage. It keeps a whole number, a **code**, chosen from a fixed list, and a voltage between two neighbouring codes is kept as one of them.

The oscilloscope's codes run from {{ c.low }} to {{ c.high }}. That is {{ c.codes }} codes. A **bit** is one digit of a number written in base two, and each extra bit doubles the number of codes, so {{ c.codes }} codes are {{ c.bits }} bits. The firmware also calls its samples {{ c.bits }}-bit, and the count of codes agrees.

{{ figure("codes-staircase", "A rising ramp, and the staircase of codes that the converter keeps of it: every step the same height and width. Drawn, not measured.") }}

### How big is one code

One code is a voltage, and the voltage is each unit's own. It depends on the range, and the firmware keeps the value for each range in the unit's stored calibration. It gives no figure for it, so we give none: the measurement below reads yours.

A code is a small part of a division, so the steps do not show on a live trace. They show when a small signal is drawn much larger than it was taken. A picture that has been stopped is redrawn at whatever volts per division you then choose, if the unit is calibrated. A signal taken at {{ c.capture }} per division and drawn at {{ c.view }} per division is drawn {{ c.zoom }} times larger, and so is each of its steps.

### Measure it

You need the generator's signal and ground terminals and the probe, set up as in {{ ref("between/sampling", "Taking a voltage at moments") }}, with the probe's switch at X1 and the channel's probe row at 1:1.

1. Set the generator to a triangle at the lowest frequency it offers, and switch its output on. {% if board.id == "zt706s" %}On the ZT-706S set its amplitude to {{ c.amplitude }}, the smallest step, which is nominal ({{ ref("generator/level-module", "Output level") }}).{% else %}On the ZT-703S choose the level that swings least on your screen ({{ ref("generator/level-dac", "Output level") }}).{% endif +%}
2. Put the probe on channel 1, DC coupling, tip on the signal terminal. Set the time per division so that one slope crosses the screen.
3. Set channel 1 to {{ c.capture }} per division on the ZT-706S, where the triangle is a fraction of a division tall. On the ZT-703S, choose the volts per division at which it is a division tall or less.
4. Press {{ key("HOLD") }} to stop the picture ({{ ref("scope-first/run-stop", "Freeze and look") }}).
5. Press {{ key("F1") }} to select the scale, and step the volts per division down with {{ key("↑") }} or {{ key("↓") }} until the slope is drawn as a staircase. On the ZT-706S that is {{ c.view }}.
6. Put two voltage cursors on the two levels of one stair, as in {{ ref("scope-measure/cursors", "Cursors") }}, and write down the difference. Do the same for two more stairs, and count the stairs on one slope.
7. Save the stopped record as a CSV file, as in {{ ref("files/captures", "Saving a waveform") }}, and copy it to a computer ({{ ref("files/captures", "Copying a saved waveform to a computer") }}). Unpack it and open it as plain text. Near the top, the line that starts `# ch1:` holds `mV_div`, the volts per division the record was taken at, and `volts_code`, the volts that one code is worth at that range. Write both down.

**Check.** The three differences are the same, as far as the cursors can tell them apart, and each is the `volts_code` of your own record, to the digits the cursors show. The volts per division, over `volts_code`, is how many codes your unit puts in a division at that range. The stairs you counted on one slope are the triangle's height, from the cursors, over one step. If they differ, see that the picture was stopped before the scale was changed and that the channel is calibrated: an uncalibrated record is not redrawn.

### In the instrument

{% if board.inside is defined %}Two blocks of our drawing of the ZT-706S stand behind this ({{ ref("inside/blocks", "How the parts work together") }}). The **front end** holds the relays and the offsets, set for each range, and the firmware keeps what one code is worth for each range. The **ADC (MXT2088)** is the converter that makes the codes: the firmware reads a group of lines for each channel, and those lines carry a code.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
