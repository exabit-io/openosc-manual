{#! sources: physics: a controller that copies items from a place to a place, each time a signal says next, and raises an interrupt when a block of them is full, so that the processor does other work between; firmware, the release checkout 545d809, through the constants reader (course/firmware.yml, ex("firmware") and tools/course.py dma_plan): src:src/acquisition/capture.cpp (CaptureDma::start: four streams, each reading the converters' port at its own moment of one timer's cycle, one sample in four; the end-of-block interrupt; the finite, triggered and Roll records), src:src/acquisition/capture_lanes.hpp (the four lanes and their stream order), src:include/openosc/acquisition/arena.hpp (a lane's block, at most MaximumSegment transfers; Roll's ring), src:src/acquisition/rolling_capture.cpp and src:include/openosc/acquisition/rolling_progress.hpp and src:src/instrument/rolling.cpp (Roll asks each stream how many items it has written, takes them, and publishes at most every 16 ms), src:src/ui/screens/scope_status.cpp (the top line reads ROLL / GAP when Roll lost points), src:src/measurement/dmm/uart_dma.cpp (the meter link: a receive stream into a ring of 64 bytes, the idle-line interrupt, the half and full interrupts), src:include/openosc/settings/run_mode.hpp (the clock and the converter divider), src:include/openosc/acquisition/request.hpp (Roll starts at 200 ms per division), src:include/openosc/generator/capabilities.hpp (the least frequency of the ZT-706S generator); board:inside through tools/blocks.py (the ADC and the meter chip blocks); this manual: between/sampling, scope-controls/roll, scope-first/run-stop, scope-measure/cursors, faults/scope, inside/blocks, numbers/buses !#}
{#! open: What "Measure it" shows (the rolling picture's edges keep one spacing across key presses, and the top line keeps reading ROLL) is what the firmware leads us to expect: nothing was run on an instrument. The key presses are the ANALYZE panel's, and whether the picture keeps rolling under the panel is read from the firmware (src/instrument/rolling.cpp serviceRolling does not look at the panel), not seen. !#}
{% set d = ex("dma-plan") %}
Copying one item from one place to another takes the processor a few steps. A **DMA** controller (direct memory access) does the same copying alone. It is told where to read, where to write, how many items to move and what says "next", and then it copies each time that signal comes. When a block of items is full it tells the processor. Until then the processor is free.

### Why the capture needs it

The converters' lines come to one port of the processor ({{ ref("between/sampling", "Taking a voltage at moments") }}). At the top rate of the default run mode the processor's clock is {{ d.clock }} and the converters take {{ d.rate }}: {{ d.ticks }} ticks of the clock to each sample. A program that read the port, stored the sample and counted it would not fit in them, and nothing would be left for the screen or the keys. The instrument leaves the copying to DMA.

{{ figure("moving-lanes", "Twelve samples in time order, each coloured by the stream that copies it, and below them the four streams' own rows of memory: stream 0 gets samples 0, 4 and 8, stream 1 gets 1, 5 and 9, and so on. Drawn from the capture's lanes, twelve samples being a drawing's choice.") }}

The {{ d.lanes }} streams take turns. Each reads the port once in {{ d.lanes }} samples, so a stream is asked only every {{ d.lane_gap }}, {{ d.lane_rate }} at the top rate, and writes into a row of memory of its own. A timer gives each stream its own moment of every {{ d.lanes }} samples.

### A block, and what tells the processor

A stream counts the items it still has to move, and a count is 16 bits wide, which limits the length of a block. The firmware keeps a block to at most {{ d.segment }} items. {{ d.lanes }} streams with blocks of that length hold {{ d.block_points }} samples, which come in {{ d.block_time }} at the top rate, and each stream tells the processor once, when its block is full. The processor spends nothing on the items between.

Roll uses the streams without waiting for a block. They go round a ring of {{ d.roll_points }} points, {{ d.roll_lane }} for each stream. The instrument asks each stream how many items it has written, takes the new ones, and brings the picture up to date at most every {{ d.publish }}: {{ d.publish_count }} times a second at the most.

The meter chip's link works the same way on a smaller scale. Its serial port takes a byte every {{ d.byte }} ({{ d.baud }} bits a second, ten bits to a byte), and a stream copies each into a ring of {{ d.meter_bytes }} bytes, {{ d.meter_time }} of the line. The processor looks when the line goes quiet after a frame, and when the ring is half full and full.

### Measure it

You need the generator's signal and ground terminals and the probe, set up as in {{ ref("between/sampling", "Taking a voltage at moments") }}. We have not tried this on an instrument: it is what the firmware leads us to expect.

1. Set the generator to a square wave at {{ d.least_hz }}, the least frequency of the ZT-706S, and switch its output on. Put the probe on channel 1 with DC coupling, and set the volts per division so that the whole swing fits the screen.
2. Set the time per division to {{ d.roll_time }}, and switch Roll on as {{ ref("scope-controls/roll", "Slow signals and Roll mode") }} says: Roll starts at {{ d.roll_from }} per division. The top left reads {{ says("ROLL") }}. A period of {{ d.period }} is one division, so {{ d.periods }} periods stand on the screen, and new edges come in at the right.
3. While the picture rolls, press {{ key("F4") }}, choose {{ says("Acquisition") }} and press {{ key("MENU") }}, as in {{ ref("between/sampling", "Taking a voltage at moments") }}, and write down {{ says("Sample rate") }}. Press {{ key("F4") }} until you are back on the picture. Do it twice, and watch the top line.
4. Press {{ key("HOLD") }} within ten seconds of the last key. Put the time cursors on two neighbouring rising edges and read the period, as in {{ ref("scope-measure/cursors", "Cursors") }}. Read several pairs across the screen, one of them across the moment you pressed the keys.

**Check.** Every period reads {{ d.period }}, to within one pixel, {{ d.pixel }}, and the top line read {{ says("ROLL") }} throughout. The keys took the processor's time, and no edge came early or late. If the copying had stopped for a while, the picture would have a gap: the edges would crowd after it, or the line would run flat. The instrument flags lost points itself, with {{ says("ROLL / GAP") }} on the top line. With only these key presses it should not appear. If it does, press {{ key("HOLD") }}, write down the settings, and see {{ ref("faults/scope", "The oscilloscope") }}.

### In the instrument

{% if board.inside is defined %}The block our drawing of the ZT-706S calls **ADC (MXT2088)** puts the lines of each channel on one port of the **processor**, and DMA reads that port ({{ ref("inside/blocks", "How the parts work together") }}). The **meter chip** is the second place the instrument moves data this way: its link has a stream of its own.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
