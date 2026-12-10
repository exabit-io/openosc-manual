{#! sources: physics: a counter counts edges, the sudden changes of a signal from low to high, and a divider is a counter that gives one output edge for every N input edges; src:src/acquisition/analysis.cpp (EdgeScanner: the crossings, the periods and the candidate, about lines 95 to 185; finish(): the readout, with its agreement test); src:include/openosc/acquisition/analysis.hpp (ConsensusPrefix, PeriodLog); src:src/acquisition/counter_window.cpp (gate windows and the ladder of windows of one cycle: decide(), where a clean reading is the first and the last window added as one); src:include/openosc/acquisition/counter_window.hpp (the window limits, the target count, the filter levels); src:src/acquisition/pulse_counters.cpp (the hardware counter: the gate on CH1 and CH2, the timer capture on CH1, and the microsecond reference); src:src/acquisition/reciprocal_counter.cpp and src:include/openosc/acquisition/reciprocal_counter.hpp (the timed policy: when it enters, its window, when it leaves); src:include/openosc/settings/run_mode.hpp (the timer clock in each run mode); src:include/openosc/settings/instrument_preferences.hpp (run mode 0 is the default); src:src/platform/interrupts.cpp (TimerClock::apb1: the timer clock is the processor's clock in this run mode); the firmware checkout is release, commit 545d809, OpenOSC 0.23.20 pre-release; this manual: scope-measure/counter, practice/timer-astable, dmm-functions/ac-voltage, settings/device/performance/run-mode, time/rc-clock, time/oscillator, time/timer !#}
{% set f = ex("firmware") %}
{% set g = ex("gate-count") %}
{% set rec = ex("reciprocal") %}
{% set astable = circuits["timer-astable"].facts %}
A counter counts events. Pointed at a repeating signal, it counts the edges, and the frequency is the number of edges
in each second. So there are two ways to find it: count the edges in a set time, or time a set number of edges. Your
oscilloscope's counter uses both, one in each mode. A divider is a counter that gives one output edge for every N input
edges, so a counter can take a fast clock down to a slow one.

**What it teaches.** That a frequency counter counts edges in a set gate, that reciprocal counting times whole periods
against a clock instead, and what this firmware does with each.

### Counting edges in a gate

A gate is a fixed time, and the count is the edges inside it. The frequency is the count divided by the gate's time, so
one edge changes the reading by one edge divided by the gate's time. {{ figure("gate-count", "The edges of a signal inside a gate, counted between the gate's start and its end.") }}

The hardware counter times its gates against a microsecond reference. A window lasts at least {{ g.minimum }}, and it
ends at about {{ g.maximum }} at the most, or sooner once both channels have {{ g.target }} edges. A clean reading is
made of {{ g.windows }} windows of a cycle, the first and the last, both unfiltered, added as one. At {{ g.frequency }},
that is {{ g.edges }} edges in {{ g.gate }}, so one edge changes the reading by {{ g.step }}, which is {{ g.relative }}
of the signal.

### Timing whole periods

Reciprocal counting turns the idea round. It times the span of a number of whole periods against a fast clock, and
divides the number of periods by the span in ticks. The frequency is the periods times the clock, divided by the span.
The result is only as exact as one tick at each end of the span, so a longer span gives a finer result, and the limit
moves to the clock itself.

The timer clock is the processor's clock, and the run mode sets it. The default run mode gives {{ rec.clock }} (run mode
0). The other two run modes give {{ f.run_mode_1 }} and {{ f.run_mode_2 }}, as
{{ ref("settings/device/performance/run-mode", "Run mode") }} says, and the example below is worked for the default. A
timed window ends once two edges are at least {{ rec.window }} apart. A {{ rec.signal }} signal gives about
{{ rec.periods }} periods over about {{ rec.ticks }} ticks, and one tick is {{ rec.tick }}, so one tick at an end is
{{ rec.tick_share }} of the span.

That is the method's resolution. Its accuracy is the clock's, and the processor's clock is covered by
{{ ref("time/oscillator", "A clock from a crystal") }}. The clock correction setting, up to {{ f.ppm_range }}, lets you
match an outside reference.

### What this firmware does

The **hardware counter** has a setting for CH1, as {{ ref("scope-measure/counter", "Settings in the same place") }} says:
**Gate**, which is the starting setting, or **Timed edges**. In Gate, both channels are counted in gate windows, as
above. With Timed edges chosen, a timer captures each rising edge of CH1 against its own clock, through a filter of
{{ f.capture_samples }} samples, and a reading is the number of periods over a span of at least {{ f.window }}.

With Timed edges chosen, the counter starts timing below {{ f.enter_hz }} on a clean count, and below {{ f.slow_hz }}
on a count that is changing or uncertain. Above {{ f.return_hz }} it hands back to Gate, and it also returns on chatter
(a shortest gap under {{ f.chatter }} of the longest), when an edge does not come, and on a storm of edges. Between
{{ f.enter_hz }} and {{ f.return_hz }} it keeps timing if it is already timing.

The **oscilloscope's readout** works from the picture, not from the counter. It finds each rising crossing of the middle
level, armed only after the signal has fallen below {{ f.arm_low }} of its range, and each falling crossing, armed after
{{ f.arm_high }}. The time between successive rising crossings is a period, measured between interpolated sample
positions. The first {{ f.consensus }} periods give a candidate, their median, and a period counts when it lies within
{{ f.agree_band }} of the candidate. The readout is taken only when at least {{ f.agree_share }} of all the periods
agree; with fewer, it gives none. If every period agrees, the frequency is the periods times the sample rate, divided
by the span from the first crossing to the last. If only some do, it is the agreeing periods times the sample rate,
divided by the sum of the agreeing periods.

The readout's resolution is not one edge in a gate, nor one tick. It is set by the span of the captured record and the
sample rate, and the crossings are interpolated between samples. We give it no number here.

### Measure it: the 555

Build the 555 of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}. From its parts it should run at
{{ astable.frequency }}. Read it in four ways, in this order: the readout {{ says("f") }} on the scope; the hardware
counter with CH1 in {{ says("Gate") }}; the hardware counter with CH1 in {{ says("Timed edges") }}, as
{{ ref("scope-measure/counter", "Show the counter on the waveform") }} shows; and the meter's frequency reading, in AC
volts, as {{ ref("dmm-functions/ac-voltage", "The frequency of the signal") }} describes.

**Check.** The counter gives the same frequency in Gate and in Timed edges, within its resolutions: one edge in the
gate's {{ g.step }} for Gate, and one tick at an end of the span, {{ rec.tick_share }}, for Timed edges. The readout
should agree with the counter to the digits both show. The meter's frequency line is read the same way, but we have no
figure for its accuracy, so a difference in its last digit is not by itself a fault. The 555's formula gives a band from
its parts' tolerances alone, and a reading outside it is not by itself a fault: {{ ref("time/timer", "The 555 timer") }}
says why a good chip can lie outside it. What the meter chip does inside stays unsaid: we say what its reading is, and
nothing about how it is made.

**Read more.** {{ book() }}.
