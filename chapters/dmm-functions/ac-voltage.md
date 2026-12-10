{#! sources: board:observed.ac_volts_leads_open; board:manual.caution_ac; wiki:Multimeter; src:src/measurement/dmm/ranges.cpp; src:src/measurement/dmm/function.cpp; src:include/openosc/measurement/dmm/function.hpp; src:src/ui/components/meter_summary.cpp; release:v0.23.11; src:src/ui/screens/meter_screen.cpp; src:src/measurement/dmm/decoder.cpp; zoyi:specifications (ZT-706S manual, PDF pp35-36; ZT-703S manual, PDF pp35-36); zoyi:voltage; zoyi:measurement; screenshots dmm-ac-volts !#}
**AC voltage** measures a voltage that keeps changing direction, many times every second. The mains supply in a
house is AC, and so is the output of many transformers and adapters. "AC" is short for alternating current. The
reading is still in volts.

**You need:** the {{ board.label }}, the red and the black test lead, and a low-voltage AC source whose voltage is
written on its label. Do not start with the mains.

::: {.callout .safety}
Do not measure mains, or anything connected to mains. This manual teaches you on low-voltage sources only. Read
{{ ref("safety/mains", "Mains electricity") }} and {{ ref("safety/limits", "What the inputs can take") }} before you
connect the leads to anything. Keep your fingers behind the protective collar of the test probe.
:::

### When you would use it

Use AC voltage to check a low-voltage AC source that you know is isolated from mains, such as the output of a transformer
whose isolation is known. For a source you do not know, see the caution in the box below.

::: {.callout .safety}
Use only an AC source that you know is isolated from mains, with an undamaged case and cable. Its label says what the output
is meant to give; it does not show that the output is separated from mains. An isolated AC output has no negative terminal, so
the two leads go on its two terminals, either way round. If you do not know that the source is isolated, or you have none,
skip the exercise at the end of this section.
:::

### RMS: the number you read

An AC voltage keeps going up and down, so it has no single steady value. The number the meter shows is the
**RMS** value: a steady DC voltage that would heat a resistor by the same amount. Mains voltages are quoted this
way too. It is the number that matters for most jobs.

The meter shows the word {{ says("RMS") }} in the line of small text when it reports a true RMS reading. True RMS means the meter works out the heating value from the wave itself, so it can measure a wave that is not a smooth
curve. The manufacturer's manual lists True RMS among the multimeter's features (page 31), and gives the AC voltage
frequency response as 40 Hz to 1 kHz (page 32). The RMS value is a size, so it is never negative. The heating comparison is
for the same resistor in both cases, and the manufacturer gives its frequency figures only for the band above.

A wave with high peaks compared with its RMS value (a high crest factor), or with harmonics above the band, can read less
accurately than a plain sine wave. Neither the manual nor the firmware gives a figure for these, so this manual prints none.
Whether the AC reading includes a steady DC part is not established yet.


::: {.callout .jargon}
**RMS** stands for root mean square. For a steady DC voltage it is the size of the voltage, without its sign. For a wave it is the steady voltage that heats the same resistor just as much; a wave with a steady part has a value that includes that part.
:::

### How to measure

1. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once to get the
   multimeter.
2. Plug the black lead into the jack marked **COM**, and the red lead into the **V** jack. The screen shows
   {{ says("COM+V") }} at the top.
3. Press {{ key("F1") }} until the top left of the screen shows {{ says("AC") }}, the unit beside the number is V, and the hint at the
   top reads {{ says("COM+V") }}. AC alone is not enough: the current functions show it too. Each press moves to the next voltage
   function, so keep pressing if the screen shows DC or a different function.
4. Connect the black probe to one point of the source first, then touch the red probe to the other. An AC source has no
   polarity, so either way round gives the same size of reading.
5. Read the large number. Its unit is at the top right. Then lift both probes off the source.

{{ shot("dmm-ac-volts", "AC volts: the top left reads AC, and the reading is about 20 V on this picture, with its level in dBm under the digits. Your reading is what your source gives.") }}

{% if board.id == "zt706s" %}
{{ photo("instrument-ac-volts-leads-open", "AC volts on one ZT-706S running OpenOSC " ~ board.observed.on_firmware ~ ", a screenshot the instrument saved itself, with both leads in their jacks and their tips touching nothing: " ~ board.observed.ac_volts_leads_open.reading ~ ", " ~ board.observed.ac_volts_leads_open.frequency_line ~ " and " ~ board.observed.ac_volts_leads_open.dbm_line ~ ". The picture above was made on a computer and shows a reading of about 20 V.") }}
{% endif +%}

Below the reading, the lowest, highest and average values appear, as for DC. The picture above shows them for
this AC reading.

### The frequency of the signal

When the meter reports a true RMS reading, it also reports the frequency of the AC signal, and shows it as a small
line of its own. In the digital view the line sits under the digits. In the analog view the frequency sits under the
jacks at the top right, with the RMS word before them. The frequency is in hertz (Hz), and a kilohertz value is shown in kHz.

{% if board.observed is defined and board.observed.ac_volts_leads_open is defined %}On one {{ board.label }} running OpenOSC {{ board.observed.on_firmware }}, with both leads in their jacks and their tips touching nothing, the meter showed {{ says(board.observed.ac_volts_leads_open.word_after_ac) }} after AC, {{ says(board.observed.ac_volts_leads_open.frequency_line) }} under the digits, {{ says(board.observed.ac_volts_leads_open.dbm_line) }} at the right, and {{ board.observed.ac_volts_leads_open.reading }} on the {{ says(board.observed.ac_volts_leads_open.range) }} range. That was seen once, and it is not a limit. It does not show whether an AC reading includes a DC part: that is not established yet.{% endif +%}

### The level in dBm

{{ place("dbm") }}For an AC voltage the meter can also show the level in dBm, for a 50 Ω reference. It appears on the line beside the
frequency, when the meter can work it out. It is not shown for DC readings, or while the meter's REL holds a reference.
dBm is the power that the measured RMS voltage would give across 50 Ω, compared with one milliwatt: 0 dBm is one milliwatt, and
every 10 dB is ten times the power. It is equivalent to the voltage: the meter does not measure a power. See
{{ ref("reference/glossary", "Glossary") }} for the word.

### The measuring range

The meter chooses a range for you, and the label at the top right shows its largest value. On the
{{ board.label }} the AC voltage ranges are:

{% if board.id == "zt706s" %}
6.6000 V, 66.000 V, 660.00 V and 750.0 V (manufacturer's manual, page 32).
{% else %}
2.5000 V, 25.000 V, 250.00 V and 750.0 V (manufacturer's manual, page 32).
{% endif %}

{{ ref("dmm-tools/ranges", "Auto and manual range") }} explains how the meter picks a range, and when to choose one
yourself.

{% if board.id == "zt706s" %}
### AC anti-interference (ZT-706S only)

The ZT-706S has a third position on {{ key("F1") }}, reached by pressing it once more after AC voltage. The
manufacturer's manual calls it the VFC measurement, and describes it as a way to measure AC anti-interference
voltage: place the probes on the circuit and read the voltage. The meter marks the reading with VFC. It is still
an AC voltage reading, so every warning in this section applies. The manufacturer's manual says no more about it
than that.
{% else %}
On the ZT-703S there is no anti-interference position on {{ key("F1") }}: the manufacturer's manual describes F1 as DC
and AC only (page 23).
{% endif %}

### What can go wrong {.checks}

- **The reading is much lower than the label says.** Check the source's label, then check the probes are on the
  two points you meant.
- **The number jumps about.** The source is noisy. Read the average and the minimum and maximum below it.
- **{{ says("OL") }} on the screen.** The voltage is more than the range you are on can show. On a range you chose by hand, the
  meter may measure it on a higher range: lift the probes off the circuit, and see
  {{ ref("dmm-tools/ranges", "When the range is overloaded") }} before you change range. Check the limits in
  {{ ref("safety/limits", "What the inputs can take") }} before you measure again.

::: {.callout .try}
Read the caution above before you start. Unplug the instrument's USB cable first. If the oscilloscope is showing, press
{{ key("MODE") }} for the multimeter. Select AC volts, as in {{ ref("dmm-functions/ac-voltage", "How to measure") }}, and
check the three things in it. With a known isolated source whose output is below {{ board.manual.caution_ac }}, the caution level in
{{ ref("safety/mains", "Mains electricity") }}, and whose frequency is inside the band given in the RMS section above, connect the black lead to one
terminal first, then the red lead to the other, either way round, and read the voltage. Then lift both leads. Compare the reading with the label, and write the two numbers
down next to each other. Never use the mains side. If you have no such source, skip this exercise.
:::

For DC voltage, see {{ ref("dmm-functions/dc-voltage", "DC voltage") }}. For small voltages, below the top of the millivolt range, see
{{ ref("dmm-functions/millivolts", "Millivolts") }}.
