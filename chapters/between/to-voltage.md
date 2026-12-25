{#! sources: course/examples.yml (module-sine: the ZT-706S module's frame for a sine at 1 kHz, the count and divisor its own search picks, a step's length, its share of the peak-to-peak, the time per division that holds one period in ten divisions, and the nominal rate; dac-200, dac-280 and dac-360: the ZT-703S converter's count of points a period holds at 10 kHz in the 200, 280 and 360 MHz run modes, its divider, its step, its share, its pixel and its update ceiling, worked as dacPoints and DacCapabilities::minimumDivider pick them); course/firmware.yml (scope_plot_width and scope_columns: the plot's width and its divisions, for one pixel; gen_module_clock, gen_module_points_least, gen_module_points_most, gen_module_byte_top: include/openosc/generator/module_wave.hpp and waveform.hpp, the module's clock, nominal, and its points and byte top; gen_dac_rate_top, gen_dac_ticks_least, gen_dac_ticks_slow, gen_dac_points_least, gen_dac_points_most, gen_dac_code_top: waveform.hpp; run_mode_0 and run_mode_1: include/openosc/settings/run_mode.hpp); src/generator/module_wave.cpp (ModuleWave::timing, the count and divisor of a sine, and ModuleWave::samples, its codes); src/generator/waveform.cpp (dacPoints, the count the converter plays); this manual: generator/what-for (feeding the signal into the oscilloscope), generator/level-module (the module), between/to-number (the converter the other way round, and its stepped scale) !#}
{% set s = ex("module-sine") %}
{% set d = ex("dac-200") %}
{% set e = ex("dac-280") %}
{% set g = ex("dac-360") %}
{% set f = ex("firmware") %}
### A wave is a table sent round and round

A generator makes a voltage from numbers. Each number goes to a converter, which makes one voltage for it, and a wave is a table of such numbers sent again and again. The table's length is the number of steps in one period, and the rate at which the table is sent sets the frequency. This is what {{ ref("between/to-number", "A voltage becomes a number") }} reads the other way round: a voltage in, a number out.

{% if board.id == "zt706s" %}

{{ figure("between-to-voltage-steps", "Twelve of the module's 200 points of a sine, six either side of the middle of its range, where the steps are steepest: each point held as a stair, with the smooth sine behind them. Worked from the module's count, not read off a screen.") }}

{% endif +%}
The steps are the table's points. A converter does not draw a curve: it holds each number for one step. Whether a step shows on the screen depends on what follows the converter, and the output stage of either board is not established on hardware.

### Measure it

You need the kit's generator output on CH1, wired as {{ ref("generator/what-for", "Feed the signal into the oscilloscope") }} says. Set the shape to a sine at {% if board.id == "zt706s" %}{{ s.hz }}{% else %}{{ d.hz }}{% endif +%}, and the amplitude to the largest the generator gives. Centre the wave so that the middle of its swing, halfway between its top and its bottom, is at the middle of the screen: the wave is steepest there, and each step is {% if board.id == "zt706s" %}{{ s.share }}{% else %}{{ d.share }}{% endif +%} of the peak-to-peak. Set the volts per division small enough for a step's height to show on the live trace, as {{ ref("between/to-number", "A voltage becomes a number") }} steps the scale down. If you stop the picture to read it, press {{ key("HOLD") }} to run again before you change the time per division: a stopped record is not captured again at a new setting.

1. Set the time per division to {% if board.id == "zt706s" %}{{ s.fit }}{% else %}{{ d.fit }} on the 200 MHz run mode (the default), or {{ e.fit }} on 280 MHz or 360 MHz{% endif +%}, the smallest setting that holds one step in a division. Put one cursor on the edge where a step starts and the other on the edge where the next starts, and read the step's width. For a closer reading, put the cursors on the edges of ten steps and divide that width by ten.
2. Set the time per division to {% if board.id == "zt706s" %}{{ s.period_fit }}{% else %}{{ d.period_fit }}{% endif +%}, the smallest setting that holds one period in ten divisions. Put the cursors on two rising edges one period apart, and read the period: {% if board.id == "zt706s" %}{{ s.period }}{% else %}{{ d.period }}{% endif +%}.
3. Divide the period by the step's width.

**Check.** {% if board.id == "zt706s" %}The answer must be {{ s.points }}, the points the module plays, to within one pixel of the step: {{ s.pixel }} of a step's {{ s.fit }} division, a few per cent.{% else %}The answer must be {{ d.steps }} on the 200 MHz run mode (the default), or {{ e.steps }} on 280 MHz or {{ g.steps }} on 360 MHz: the counts the firmware picks at {{ d.hz }}. The pixel is {{ d.pixel }} of {{ d.fit }}, a few per cent of the step.{% endif %} A quotient of half the expected value means the cursors were half a period apart. If the edges are rounded so that you cannot tell where a step starts, the stage after the converter is smoothing the steps: that is the result, and you stop there.

### In the instrument

{% if board.inside is defined %}The generator on the ZT-706S is a module outside the processor. It plays one-byte samples, each from 0 to {{ f.gen_module_byte_top }}, from its own clock, which the factory takes as {{ f.gen_module_clock }}. The clock is nominal: the file says the real clock is not established. A table has from {{ f.gen_module_points_least }} to {{ f.gen_module_points_most }} points ({{ ref("generator/level-module", "The module") }}).{% else %}The ZT-703S has no module. Its generator is the processor's own converter, with codes from 0 to {{ f.gen_dac_code_top }}, sent one code a step by a timer. The stream runs at up to {{ d.ceiling }} at 200 MHz, {{ e.ceiling }} at 280 MHz and {{ g.ceiling }} at 360 MHz. For each frequency the firmware picks one count of points a period: at {{ d.hz }} it is {{ d.steps }} points with a divider of {{ d.divider }} ticks on the 200 MHz run mode, {{ e.steps }} points with {{ e.divider }} ticks on 280 MHz, and {{ g.steps }} points with {{ g.divider }} ticks on 360 MHz. We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
