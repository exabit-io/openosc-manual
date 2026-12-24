{#! sources: src:src/measurement/dmm/ranges.cpp; src:include/openosc/acquisition/record_depths.hpp; zoyi:specifications (ZT-703S manual, PDF p35-39; ZT-706S manual, PDF p35-39), overview and run modes (both manuals, PDF p5, p23), signal generator output (ZT-703S manual, PDF p25); wiki:Supported-Devices; wiki:Oscilloscope; wiki:Performance-Profiles; wiki:Signal-Generator; wiki:Multimeter; wiki:FAQ; src:include/openosc/generator/capabilities.hpp; src:src/measurement/dmm/ranges.cpp; src:src/measurement/dmm/record_codec.cpp; README.md (Recovery); src:include/openosc/storage/block_journal.hpp !#}
{#! open: the figures of an instrument whose processor was replaced by a GD32H737: only the record length is given here, from the firmware's source; we have not checked one. !#}
Look here when you want to know what the instrument can do, or whether a difference between two
readings is bigger than the instrument's own uncertainty.

**Test status of the {{ board.label }}.** {{ board.status }}

Figures marked *manufacturer* are the manufacturer's, given for the instrument as sold, with the
factory firmware. OpenOSC is a different program, so not everything listed there may exist, and the
figures under *with OpenOSC* are the ones it states.

::: {.callout .safety}
The ranges below say what the meter can **display**. They are not what an input may take. Those
limits are in {{ ref("safety/limits", "What the inputs can take") }}.
:::

### Reading an accuracy figure

::: {.callout .jargon}
**Accuracy** written ±(0.5%+3) means: the true value is within 0.5 % of the number you see, plus 3
steps of its last digit.
:::

For example, on DC voltage the figure is ±(0.05%+3). On the {% if board.id == "zt706s" %}66.000{% else %}25.000{% endif %} V range, a reading of 12.000 V can
be off by 0.05 % of 12 V, which is 0.006 V, plus 3 steps of 0.001 V: ±0.009 V in all. On resistance the figure is ±(0.2%+3) on the
{% if board.id == "zt706s" %}6.6000{% else %}2.5000{% endif %} kΩ range: a reading of 1.0000 kΩ can be off by 0.2 % of 1 kΩ, which is 0.0020 kΩ, plus 3 steps of
0.0001 kΩ: ±0.0023 kΩ in all. Added to the ±1 % of a 1 kΩ part, a reading can lie anywhere from about 988 Ω to 1012 Ω. When you compare two
readings, allow for the error of each of them.

### Multimeter (manufacturer)

{{ board.dmm.counts_text }} counts, automatic or manual range, true RMS, about 3 readings per second.
{% if board.id == "zt706s" %}
The DC voltage figures are for measurements at 25 °C. The high resistance ranges are measured with
interference from the surroundings excluded.

From the manufacturer's manual, page 31; the two measuring conditions, pages 32 and 33.
{% else %}

From the manufacturer's manual, page 31.
{% endif %}

{% if board.id == "zt706s" %}
| Function | Range | Step | Accuracy |
|:--|--:|--:|:--|
| DC voltage | 6.6000 V | 0.0001 V | ±(0.05%+3) |
| | 66.000 V | 0.001 V | ±(0.05%+3) |
| | 660.00 V | 0.01 V | ±(0.05%+3) |
| | 1000.0 V | 0.1 V | ±(0.05%+3) |
| DC millivolts | 66.000 mV | 0.001 mV | ±(0.5%+3) |
| | 660.00 mV | 0.01 mV | ±(0.5%+3) |
| AC voltage | 6.6000 V | 0.0001 V | ±(0.5%+3) |
| | 66.000 V | 0.001 V | ±(0.5%+3) |
| | 660.00 V | 0.01 V | ±(0.5%+3) |
| | 750.0 V | 0.1 V | ±(0.5%+3) |
| AC millivolts | 66.000 mV | 0.001 mV | ±(0.8%+3) |
| | 660.00 mV | 0.01 mV | ±(0.8%+3) |
| DC amps | 6.6000 A | 0.0001 A | ±(0.5%+3) |
| | 10.000 A | 0.001 A | ±(0.5%+3) |
| DC milliamps | 66.000 mA | 0.001 mA | ±(0.5%+3) |
| | 660.00 mA | 0.01 mA | ±(0.5%+3) |
| AC amps | 6.6000 A | 0.0001 A | ±(0.8%+3) |
| | 10.000 A | 0.001 A | ±(0.8%+3) |
| AC milliamps | 66.000 mA | 0.001 mA | ±(0.8%+3) |
| | 660.00 mA | 0.01 mA | ±(0.8%+3) |

AC voltage and AC current are specified from 40 Hz to 1 kHz.

The 4-20 mA loop reading is taken on the milliamps ranges above. We have not found a separate accuracy figure for the loop.

From the manufacturer's manual, page 32 (voltage) and page 33 (current).

| Function | Range | Step | Accuracy |
|:--|--:|--:|:--|
| Resistance | 660.00 Ω | 0.01 Ω | ±(0.5%+3) |
| | 6.6000 kΩ | 0.0001 kΩ | ±(0.2%+3) |
| | 66.000 kΩ | 0.001 kΩ | ±(0.2%+3) |
| | 660.00 kΩ | 0.01 kΩ | ±(0.2%+3) |
| | 6.6000 MΩ | 0.0001 MΩ | ±(2%+3) |
| | 66.000 MΩ | 0.001 MΩ | ±(2%+3) |
| Capacitance | 9.999 nF | 0.001 nF | ±(5.0%+20) |
| | 99.99 nF | 0.01 nF | ±(2.0%+5) |
| | 999.9 nF | 0.1 nF | ±(2.0%+5) |
| | 9.999 µF | 0.001 µF | ±(2.0%+5) |
| | 99.99 µF | 0.01 µF | ±(2.0%+5) |
| | 999.9 µF | 0.1 µF | ±(2.0%+5) |
| | 9.999 mF | 0.001 mF | ±(5.0%+5) |
| | 99.99 mF | 0.01 mF | ±(5.0%+5) |

From the manufacturer's manual, page 33 (resistance) and page 34 (capacitance).
{% else %}
| Function | Range | Step | Accuracy |
|:--|--:|--:|:--|
| DC voltage | 2.5000 V | 0.0001 V | ±(0.05%+3) |
| | 25.000 V | 0.001 V | ±(0.05%+3) |
| | 250.00 V | 0.01 V | ±(0.05%+3) |
| | 1000.0 V | 0.1 V | ±(0.05%+3) |
| DC millivolts | 25.000 mV | 0.001 mV | ±(0.05%+3) |
| | 250.00 mV | 0.01 mV | ±(0.05%+3) |
| AC voltage | 2.5000 V | 0.0001 V | ±(0.5%+3) |
| | 25.000 V | 0.001 V | ±(0.5%+3) |
| | 250.00 V | 0.01 V | ±(0.5%+3) |
| | 750.0 V | 0.1 V | ±(0.5%+3) |
| AC millivolts | 25.000 mV | 0.001 mV | ±(0.5%+3) |
| | 250.00 mV | 0.01 mV | ±(0.5%+3) |
| DC amps | 2.5000 A | 0.0001 A | ±(0.5%+3) |
| | 10.000 A | 0.001 A | ±(0.5%+3) |
| DC milliamps | 25.000 mA | 0.001 mA | ±(0.5%+3) |
| | 250.00 mA | 0.01 mA | ±(0.5%+3) |
| AC amps | 2.5000 A | 0.0001 A | ±(0.8%+3) |
| | 10.000 A | 0.001 A | ±(0.8%+3) |
| AC milliamps | 25.000 mA | 0.001 mA | ±(0.8%+3) |
| | 250.00 mA | 0.01 mA | ±(0.8%+3) |

AC voltage and AC current are specified from 40 Hz to 1 kHz.

The 4-20 mA loop reading is taken on the milliamps ranges above. We have not found a separate accuracy figure for the loop.

From the manufacturer's manual, page 32 (voltage) and page 33 (current).

| Function | Range | Step | Accuracy |
|:--|--:|--:|:--|
| Resistance | 250.00 Ω | 0.01 Ω | ±(0.5%+3) |
| | 2.5000 kΩ | 0.0001 kΩ | ±(0.2%+3) |
| | 25.000 kΩ | 0.001 kΩ | ±(0.2%+3) |
| | 250.00 kΩ | 0.01 kΩ | ±(0.2%+3) |
| | 2.5000 MΩ | 0.0001 MΩ | ±(1%+3) |
| | 25.00 MΩ | 0.01 MΩ | ±(1%+3) |
| | 250.0 MΩ | 0.1 MΩ | ±(5.0%+5) |
| Capacitance | 9.999 nF | 0.001 nF | ±(5.0%+20) |
| | 99.99 nF | 0.01 nF | ±(2.0%+5) |
| | 999.9 nF | 0.1 nF | ±(2.0%+5) |
| | 9.999 µF | 0.001 µF | ±(2.0%+5) |
| | 99.99 µF | 0.01 µF | ±(2.0%+5) |
| | 999.9 µF | 0.1 µF | ±(2.0%+5) |
| | 9.999 mF | 0.001 mF | ±(5.0%+5) |
| | 99.99 mF | 0.01 mF | ±(5.0%+5) |

From the manufacturer's manual, page 33 (resistance) and page 34 (capacitance).

OpenOSC's table of ranges is the same, except that it lists the 25 MΩ range with three decimals, as
25.000 MΩ.
{% endif %}

Continuity and diode test are also listed. The manufacturer also lists a frequency function (9.999 Hz
to 99.99 kHz, ±(2.0%+2) on the lowest range and ±(0.1%+2) above it). OpenOSC has no frequency function
of its own: it shows a frequency beside a true RMS AC reading. It adds thermocouple temperature, for
which no accuracy is stated.

The list of continuity, diode test and frequency is from the manufacturer's manual, page 34.

### Oscilloscope (manufacturer)

| | |
|:--|:--|
| Channels | 2 |
| Bandwidth | 50 MHz (30 MHz in the factory firmware's normal mode) |
| Sampling | Real time, 200 or 280 MSa/s; rate range 1.5 Sa/s to 280 MSa/s |
| Input | DC or AC coupling; 1 MΩ with 16 pF; probe X1 or X10 |
| Vertical | 20 mV/div to 10 V/div; offset ±4 divisions; DC gain accuracy ±3 % |
| Horizontal | 10 ns/div to 20 s/div; time per division accurate to 20 ppm; (sin x)/x interpolation |
| Rise time | Less than 10 ns |
| Low frequency | More than 10 Hz |
| Record length | Up to 128 Kbyte |
| Trigger | Auto, normal, single; rising or falling edge |

From the manufacturer's manual, page 35; the 30 MHz figure of the normal mode, page 19. The manual does not say
what "Low frequency" means here or for which coupling: with DC coupling the oscilloscope also shows steady levels.
The record length is in bytes; OpenOSC counts its record in points, below.

The largest voltage the inputs may take is in
{{ ref("safety/limits", "What the inputs can take") }}.

### Oscilloscope with OpenOSC

| | |
|:--|:--|
| Channels | 2 |
| Vertical | 20 mV/div to 10 V/div |
| Time per division | 10 ns/div to 20 s/div |
| Sample rate, per channel | 100 MS/s (200/100 profile), 140 MS/s (280/140), 90 MS/s (360/90) |
| CH1 interleave, CH1 alone | {{ board.scope.interleave }}; up to 200, 280 or 180 MS/s |
| Record | Up to 512K points, shared by the channels that are on |

As OpenOSC sets it. An instrument whose processor has been replaced by a GD32H737 ({{ ref("mods/gd32", "Another processor: the GD32H737") }}) holds up to 128K points, says the firmware's source.

The profiles are explained in {{ ref("scope-controls/performance", "Performance profiles") }}. The
360/90 profile runs the processor beyond its rated clock: use it at your own risk.

### Signal generator

{% if board.id == "zt703s" %}
The manufacturer's manual names the waveforms of its own firmware, sine, square, sawtooth, half wave
and full wave (page 35; page 21 also names a triangle), but gives no frequency or voltage figures for
the output. OpenOSC's limits are:

{% endif %}
| Waveform | Highest frequency |
|:--|--:|
{% if board.id == "zt706s" %}
| Sine | 10 MHz |
| Square | 2 MHz |
| Triangle | 2 MHz |
| Half sine | 2 MHz |
| Positive sine | 2 MHz |
| Sawtooth | 200 kHz |

An external generator module makes the signal. The amplitude is set in volts in steps of 0.1 V, and
the duty cycle of the square wave from 1 % to 100 %. The amplitude is nominal, not calibrated. The highest frequency of
each shape is in {{ ref("generator/waveforms#highest", "How high the frequency can go") }}, and the sine's highest frequency
falls as the amplitude rises, as {{ ref("generator/level-module", "Output level") }} explains.

As OpenOSC sets it.
{% else %}
| Sine | 344 kHz |
| Square (PWM) | 1 MHz |
| Triangle | 100 kHz |
| Half sine | 129 kHz |
| Positive sine | 294 kHz |
| Sawtooth | 100 kHz |

The built-in DAC makes the signal. In the 200/100 profile the sine and positive sine stop at 223.2 kHz.
The level is set as DAC codes and is not calibrated in volts. While the generator streams from the DAC,
the oscilloscope's largest sample rate is halved.

As OpenOSC sets it.
{% endif %}

### Storage and case

The storage is a 16 MiB chip inside the instrument. A format by OpenOSC Recovery makes a 14 MiB drive on it. The space
outside the drive holds a journal, which protects the drive if the power fails during a write.

| | |
|:--|:--|
| Screen | 3.5 inch IPS colour |
| Size | 177 × 89 × 40 mm |
| Weight | 390 g (340 g without the battery) |
| Battery | One 18650 lithium battery |
| Case material | ABS and TPE |
| Use between | 0 °C and 40 °C, humidity below 75 % |
| Store between | -20 °C and 60 °C, humidity below 80 % |
| Warranty (manufacturer) | 1 year |

From the manufacturer's manual, page 31; the screen, page 1.
