{#! sources: physics: a converter sees only what it takes: nothing between two samples and no change between two codes; a wave faster than half the sample rate is read as a slower one, its frequency less the nearest whole multiple of the rate; firmware, the release checkout 545d809, through the constants reader (course/firmware.yml, ex("firmware") and tools/course.py alias, sample_plan): src:include/openosc/acquisition/analysis.hpp (ToneEstimate: the frequency readout takes its edges' frequency at eight points to a cycle or more, otherwise a tone it finds in the record between two shares of the sample rate, and nothing above the upper one; the file's comment that an input above half the rate reads as its alias), src:include/openosc/acquisition/sample_plan.hpp and src:include/openosc/acquisition/timebases.hpp (the rate at a time per division); board:inside through tools/blocks.py (the ADC block and the processor); this manual: scope-measure/readouts, scope-measure/math-fft, scope-controls/horizontal, time/counting, between/sampling, between/to-number, inside/blocks !#}
{#! open: What the frequency readout shows for the section's sine at its slow time per division is read from the firmware (include/openosc/acquisition/analysis.hpp): its tone search lies between two shares of the sample rate and the alias falls inside them. It has not been seen on an instrument of ours, so the section says "about" and, if the readout shows nothing, sends the reader to the spectrum. !#}
{% set a = ex("alias-plan") %}
A converter sees only what it takes. Between two samples it sees nothing, and between two codes it sees no change. Two limits follow, and the instrument's readouts stop where they do.

### Between two samples

A wave that goes through more than half a cycle between two samples is read as a slower one. If the wave has frequency f and the sample rate is r, the samples also fit a wave of f less the nearest whole multiple of r, and that slower wave is the one the picture draws. It is the wave's **alias**.

{{ figure("alias-wave", "A fast sine, the moments at which it is taken marked, and the slower wave that passes through every mark. Drawn, not measured.") }}

Take the sine of {{ a.signal }} that the measurement below uses. At {{ a.time }} per division the rate is {{ a.rate }}, and half of that is {{ a.half }}, so the sine is above it. The nearest multiple of the rate is {% if a.multiple | string == "1" %}the rate itself{% else %}{{ a.multiple }} times it{% endif %}, and the alias is {{ a.signal }} less {% if a.multiple | string != "1" %}{{ a.multiple }} times {% endif %}{{ a.rate }}: {{ a.alias }}. The samples fall {{ a.per_cycle }} to each cycle of that slower wave.

The firmware says where the frequency readout stops. It works the frequency from the record, not from the counter ({{ ref("time/counting", "Counting and dividing") }}). With {{ a.edge_points }} points to a cycle or more it takes the frequency of the edges, which at this rate is up to {{ a.edges_below }}. Between that and {{ a.shows_up_to }} it looks for a tone in the record. Above {{ a.shows_up_to }} it states nothing: an input above half the rate cannot be told from its alias, as on any sampling instrument.

### Between two codes

A change smaller than one code is not seen. A voltage that creeps by less than a step keeps the same code, and when it crosses to the next one the picture jumps by a whole step ({{ ref("between/to-number", "A voltage becomes a number") }}).

### Measure it

You need the generator's signal and ground terminals and the probe, set up as in {{ ref("between/sampling", "Taking a voltage at moments") }}.

1. Set the generator to a sine of {{ a.signal }} and switch its output on. Put the probe on channel 1 and its tip on the signal terminal. Choose the frequency readout, as in {{ ref("scope-measure/readouts", "Automatic measurements") }}.
2. Set the time per division to {{ a.fast }}. Write down the frequency the readout shows.
3. Set the time per division to {{ a.time }}. Press {{ key("F4") }}, choose {{ says("Acquisition") }}, press {{ key("MENU") }}, and write down {{ says("Sample rate") }}. Press {{ key("F4") }} until you are back on the picture, and write down the frequency the readout shows now.
4. Show the spectrum of channel 1, as in {{ ref("scope-measure/math-fft", "MATH and FFT") }}, and put a cursor on its strongest line. Write down the line's frequency.

**Check.** At {{ a.fast }} the rate is {{ a.rate_fast }}, many times the sine's, and the readout shows the sine's own {{ a.signal }}. At {{ a.time }} the rate you wrote down is {{ a.rate }}, so the sine less {% if a.multiple | string != "1" %}{{ a.multiple }} times {% endif %}the rate is {{ a.alias }}. The readout and the spectrum's strongest line show about that, and not {{ a.signal }}. If the readout shows no frequency, it has stopped where it is unsure, and the spectrum's line still gives the alias. Change the sine to a frequency below {{ a.half }}, and both return to it. The generator is the same; only the moments of taking changed.

### In the instrument

{% if board.inside is defined %}Two blocks of our drawing of the ZT-706S stand behind this ({{ ref("inside/blocks", "How the parts work together") }}). The **ADC (MXT2088)** takes the samples at the rate set in {{ ref("between/sampling", "Taking a voltage at moments") }}, and the **processor** works the readout from the record they make: it finds the edges and, where it must, the tone. Neither can see between two samples, so the readout can only report what the record holds.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
