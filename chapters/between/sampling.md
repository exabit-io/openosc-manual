{#! sources: physics: a converter takes the voltage at set moments, a set number each second, and keeps each taking as one number, a sample; the picture joins the samples, and the time between two is one over the rate; firmware, the release checkout 545d809, through the constants reader (course/firmware.yml, ex("firmware") and tools/course.py sample_plan): src:include/openosc/settings/run_mode.hpp (each run mode's processor clock and the divider that gives the converters' clock, with the converters' rating), src:include/openosc/acquisition/sample_plan.hpp (the rate at a time per division: the record's points, less one, over ten divisions, at most the run mode's rate), src:include/openosc/acquisition/record_depths.hpp (the record memory, its least step the default), src:include/openosc/acquisition/timebases.hpp (the times per division), src:include/openosc/ui/scope/plot_frame.hpp (the ten columns), src:src/ui/editors/acquisition_editor.cpp (the Acquisition rows Time per division, Captured and Sample rate, and the ~ before a rate whose timing is unverified); board:inside through tools/blocks.py (the ADC block: two converters named MXT2088 in the source, each clocked by a timer of the processor, their output read straight into its memory; the part is not seen on the board); this manual: scope-controls/horizontal, scope-controls/performance, scope-first/first-signal, scope-first/auto-setup, generator/waveforms, generator/background, inside/blocks, between/to-number, between/limits !#}
{% set s = ex("sample-plan") %}
A converter does not follow a voltage. It takes the voltage at set moments, a fixed number of times each second, and keeps each taking as one number: a **sample**. The oscilloscope's record is a row of samples, and the picture is that row with lines drawn from each to the next. The number of samples each second is the **sample rate**, and the time between two of them is one over it.

{{ figure("sampling-dots", "A wave with the moments at which it is taken marked, and the picture that joins the marks with straight lines. Drawn, not measured.") }}

### What the instrument chooses

You choose the time per division. The instrument chooses the sample rate. It spreads the points of the record across the screen's {{ s.columns }} divisions, so the rate is the record's points, less one, over {{ s.columns }} times the time per division, until that would be faster than the converters can go. Then their top rate rules. The record holds {{ s.points }} points in all at the least record memory, the setting the instrument starts with ({{ ref("scope-controls/horizontal", "How much the instrument keeps") }}); with both channels on, each gets half of them.

The top rate follows the run mode, which sets the processor's clock and the divider between it and each converter ({{ ref("scope-controls/performance", "Performance profiles") }}). The first run mode, the default, has {{ s.clock_0 }} over {{ s.divider_0 }}, which is {{ s.rate_0 }}. The second has {{ s.clock_1 }} over {{ s.divider_1 }}, {{ s.rate_1 }}, and the third {{ s.clock_2 }} over {{ s.divider_2 }}, {{ s.rate_2 }}. What follows is worked for the default.

| Time per division | Sample rate | Between two samples | What sets it |
| --- | --- | --- | --- |
| {{ s.fast }} | {{ s.rate_fast }} | {{ s.gap_fast }} | the converters' top rate |
| {{ s.slow }} | {{ s.rate_slow }} | {{ s.gap_slow }} | the record: {{ s.per_div }} points to every division |

The two meet at about {{ s.crossover }} per division. Faster than that the top rate rules; slower, the record does, and the rate falls in step with the time per division.

### Measure it

You need the generator's signal terminal and ground terminal, and the oscilloscope's probe.

1. Set the generator to a sine of {{ s.signal }}, as in {{ ref("generator/waveforms", "Waveform and frequency") }}, and switch its output on, as in {{ ref("generator/background", "Keeping the output on") }}.
2. Put the probe on channel 1 and its tip on the signal terminal, as {{ ref("scope-first/first-signal", "Put a signal on the screen") }} does for the instrument's own square wave, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
3. Set the time per division to {{ s.fast }}, as in {{ ref("scope-controls/horizontal", "Change the time per division") }}. Press {{ key("F4") }} for the ANALYZE panel, choose {{ says("Acquisition") }} and press {{ key("MENU") }}. Write down {{ says("Captured") }} and {{ says("Sample rate") }}.
4. Press {{ key("F4") }} until you are back on the picture, set the time per division to {{ s.slow }}, open the panel again and write down both rows again.

**Check.** At {{ s.fast }} the rate reads the top rate of your run mode: {{ s.cap }} in the default one. On the ZT-703S, while its generator runs, the highest sample rate is halved ({{ ref("generator/background", "Keeping the output on") }}). At {{ s.slow }} it reads about {{ s.rate_slow }}: the points that {{ says("Captured") }} gives, less one, over {{ s.columns }} divisions of {{ s.slow }}, to the digits the row shows. With both channels on, {{ says("Captured") }} gives half the points for each, and the rate at {{ s.slow }} falls to half. A ~ before the rate means the instrument has not verified its timing, so read the figure as approximate.

### In the instrument

{% if board.inside is defined %}The converters are the block our drawing of the ZT-706S calls **ADC (MXT2088)** ({{ ref("inside/blocks", "How the parts work together") }}). The firmware's source names the part, and we have not seen it on the board. There is one converter for each channel, each clocked by a timer of the processor, whose clock is the processor's clock over the divider of the run mode: that is where {{ s.rate_0 }}, {{ s.rate_1 }} and {{ s.rate_2 }} come from. The processor reads their output lines straight into its memory.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
