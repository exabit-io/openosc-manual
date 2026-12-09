{#! fingerprint: 1401af1b0a10558f !#}
{#! open: ZT-706S, Interleave CH1 row: 'Auto, active' was seen once (board observed.interleave_auto, 2026-12-09). That this model never reads 'active uncal.' is from the source; 'On, active' and the 'waits:' words other than '10/25 ns' have not been seen on an instrument. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/acquisition/interleave.hpp; src:src/instrument/scope_capture.cpp; wiki:Performance-Profiles; board:observed.interleave_auto, observed.on_firmware !#}
Interleave CH1 makes channel 1 sample twice as fast. The oscilloscope has two converters (ADCs) that
turn the signal into numbers. With interleave on, both take turns on channel 1.

::: {.callout .jargon}
**ADC.** Analog-to-digital converter: the part of the instrument that turns the voltage into a
number. Each converter takes its own samples, and interleave merges them.
:::

Interleave runs only while channel 2 is off. If channel 2 is on, the row waits and says so.

**When to change it.** Turn it on when channel 1 alone must show a fast signal in more detail. Leave it
off for the usual work with both channels on.

The choices are {{ says("Off") }}, {{ says("On: CH1 alone") }} and {% if board.id == "zt706s" %}{{ says("Auto: factory rules") }}{% else %}{{ says("Auto: CH1, 10/25 ns") }}{% endif %}.
The default is {% if board.id == "zt706s" %}Auto{% else %}Off{% endif %}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Performance", "Interleave CH1") }} and press {{ key("MENU") }}.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

**The choices in detail.**

- **Off.** Channel 1 uses its one converter, as usual.
- **On: CH1 alone.** Interleave runs whenever channel 1 is the only channel on. It works in every
  run mode and on every time per division, Roll included.
- **Auto.** The instrument decides. {% if board.id == "zt706s" %}It interleaves channel 1 alone at
  10 or 25 ns/div in the 280/140 run mode (the Run mode row reads `280 MHz`). Auto waits during Roll and during
  internal captures. The generator never makes it wait on this model.
{% else %}It
  interleaves channel 1 alone at 10 or 25 ns/div in the 200/100 and 280/140 run modes. Auto waits during Roll,
  during internal captures and while the generator output is on with a wave made by its converter, not by PWM.
{% endif +%}

The fastest rates are 200 MS/s in 200/100, 280 MS/s in 280/140 and 180 MS/s in 360/90. At slower times
per division the rates are slower, as usual.

The row shows what is in force, and it starts with the mode: `On` or `Auto`. It reads `On, active` when
{% if board.id == "zt706s" %}
interleave runs. When a condition is missing, it reads `On, waits:` and names it, for
example `On, waits: CH2 on`. In Auto the row reads `Auto, active` or `Auto, waits:` in the same way.
{% if board.observed is defined and board.observed.interleave_auto is defined %}

On one ZT-706S running OpenOSC {{ board.observed.on_firmware }}, with the Run mode row on
{{ says(board.observed.interleave_auto.run_mode) }} and channel 1 alone at 10 ns per division, the row read
{{ says(board.observed.interleave_auto.row) }}.
{% endif %}

{{ photo("instrument-performance-auto-active", "The Performance page, page 1 of 2, as one ZT-706S running OpenOSC " ~ board.observed.on_firmware ~ " showed it: a screenshot the instrument saved itself. Interleave CH1 reads " ~ board.observed.interleave_auto.row ~ ", with Run mode " ~ board.observed.interleave_auto.run_mode ~ ".") }}
{% else %}
interleave runs with a measured offset for the running profile. It reads `On, active uncal.` when interleave runs
and that offset has not been measured yet. When a condition is missing, it reads `On, waits:` and names it, for
example `On, waits: CH2 on`. In Auto the row reads `Auto, active` or `Auto, waits:` in the same way.
{% endif %}

{% if board.id == "zt703s" %}On this model interleave is an addition by OpenOSC. The factory firmware
does not use it, so treat it as experimental. Without a measured offset, the two converters can leave a
fine comb on the trace. Measure the offset under {{ menu("Device", "Scope calibration", "Interleave offset") }}.
{% else %}On this model the offset between the two converters can be measured, or set by hand, under
{{ menu("Device", "Scope calibration", "Interleave offset") }}.
{% endif +%}

**What can go wrong.**

- If the row reads `On, waits: CH2 on`, turn channel 2 off on the oscilloscope.
- If the row reads `waits:`, the words after it name the first thing that is missing, so look again after you
  have put it right.
- In Auto, the instrument waits during Roll. If you need interleave in Roll, choose On instead.
