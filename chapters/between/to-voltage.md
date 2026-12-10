{#! sources: course/examples.yml (module-sine: the ZT-706S module's frame for a sine at 1 kHz, the count and divisor its own search picks, a step's length and the nominal rate; dac-200 and dac-280: the ZT-703S converter's rate ceiling in the 200 and 280 MHz run modes, the shortest step, and the steps a period of 10 kHz may hold); course/firmware.yml (gen_module_clock, gen_module_points_least, gen_module_points_most, gen_module_byte_top: include/openosc/generator/module_wave.hpp and waveform.hpp, the module's clock, nominal, and its points and byte top; gen_dac_rate_top, gen_dac_ticks_least, gen_dac_ticks_slow, gen_dac_points_least, gen_dac_points_most, gen_dac_code_top: waveform.hpp; run_mode_0 and run_mode_1: include/openosc/settings/run_mode.hpp); src/generator/module_wave.cpp (ModuleWave::timing, the count and divisor of a sine, and ModuleWave::samples, its codes); this manual: generator/waveforms (the shapes), generator/level-module (the module), between/to-number (the converter the other way round) !#}
{% set s = ex("module-sine") %}
{% set d = ex("dac-200") %}
{% set e = ex("dac-280") %}
{% set f = ex("firmware") %}
### A wave is a table sent round and round

A generator makes a voltage from numbers. Each number goes to a converter, which makes one voltage for it, and a wave is a table of such numbers sent again and again. The table's length is the number of steps in one period, and the rate at which the table is sent sets the frequency. This is what {{ ref("between/to-number", "A voltage becomes a number") }} reads the other way round: a voltage in, a number out.

{% if board.inside is defined %}

{{ figure("between-to-voltage-steps", "One period of the ZT-706S module's sine as its points: each held for its share of the period, the staircase over the smooth sine it approximates. Worked from the module's count, not read off a screen.") }}

{% endif +%}
The steps are the table's points. A converter does not draw a curve: it holds each number for one step. What follows the converter decides how much of each step shows, and the module's output is not established on hardware.

### Measure it

You need the kit's generator on CH1, wired as {{ ref("generator/waveforms", "The shapes") }} says. Set the generator to a sine at {% if board.inside is defined %}{{ s.actual }}{% else %}10 kHz{% endif +%}.

1. Set the time per division to {% if board.inside is defined %}{{ s.fit }}{% else %}{{ d.fit }}{% endif +%}, the smallest setting that holds one step in a division. Put one cursor on the edge where a step starts and the other on the edge where the next starts, and read the step's width.
2. Put the cursors on two rising edges one period apart, and read the period: {% if board.inside is defined %}{{ s.period }}{% else %}{{ d.period }}{% endif +%}.
3. Divide the period by the step's width.

**Check.** On the ZT-706S the answer must be {{ s.points }}, the points the module plays. On the ZT-703S it must lie between {{ d.steps_low }} and the most the run mode allows: {{ d.steps_high }} at 200 MHz and {{ e.steps_high }} at 280 MHz. A quotient of half the expected value means the cursors were half a period apart.

### In the instrument

{% if board.inside is defined %}The generator on the ZT-706S is a module outside the processor. It plays one-byte samples, each from 0 to {{ f.gen_module_byte_top }}, from its own clock, which the factory takes as {{ f.gen_module_clock }}. The clock is nominal: the file says the real clock is not established. A table has from {{ f.gen_module_points_least }} to {{ f.gen_module_points_most }} points ({{ ref("generator/level-module", "The module") }}).{% else %}The ZT-703S has no module. Its generator is the processor's own converter, with codes from 0 to {{ f.gen_dac_code_top }}, sent one code a step by a timer. The stream runs at up to {{ d.ceiling }} at 200 MHz and {{ e.ceiling }} at 280 MHz, and the firmware sets the rate for each frequency between {{ f.gen_dac_points_least }} and {{ f.gen_dac_points_most }} points a period. We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
