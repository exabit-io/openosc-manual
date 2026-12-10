{#! sources: board:observed (generator_sine, probe_reference); board:inside.cell; board:generator_terminals; src:include/openosc/power/battery.hpp; src:include/openosc/generator/waveform.hpp; src:include/openosc/usb/clock_policy.hpp; src:src/recovery/controller.cpp !#}
Finding a fault is easier when you can compare. This chapter is for the day an instrument stops working properly and you have a second one that works. The second is the good instrument; the first, with the fault, is the unit. The good instrument does two jobs: it is a meter and an oscilloscope that you trust more than the unit, and it is a source of signals whose size you know. Check the good instrument before you trust it, as {{ ref("opening/live-check", "Check that a reading is right") }} says. A known-good value in this chapter is one the firmware states, one the board file records, or one the good instrument gives when set up the same way.

**Where a known value comes from.** A check is worth making only when you know what the right result looks like. In this chapter a right result comes from one of three places, and the text says which: the firmware's source states it; we read it ourselves, once, on one instrument, and the text says so; or the good instrument gives it, because the same source goes into both instruments and the two readings are compared. Where none of the three applies we print no check, and we say that we have not measured the value.

### What the good instrument gives

| Source | How to switch it on | What it should read |
| --- | --- | --- |
| Its cell | Take it out of the good instrument ({{ ref("opening/cell", "Replace the cell") }}). The good instrument cannot read its own cell while the cell is out: fit the cell in the unit as {{ ref("faults/power", "Power, start and charging") }} says, or read it with a third meter, as {{ ref("opening/cell-choice", "Measure what your charger does") }} says | The firmware calls a cell low below {{ constant("battery.low_mv") / 1000 }} V. What a charged cell reads depends on the charger that charged it ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}). We read {{ board.inside.cell.rest_v_seen }} across one cell, out of an instrument, seen once |
| The 1 kHz reference | {{ menu("Settings", "Device", "Power", "1 kHz reference") }} on, the oscilloscope on screen, the generator output off ({{ ref("settings/device/power/generator-reference", "1 kHz reference") }}) | A square wave at 1 kHz and 3.0 V, the firmware's nominal figures. One pair of instruments read {{ board.observed.probe_reference.frequency }}, and {{ board.observed.probe_reference.screen_read }} with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }}, a tenth of the signal: {{ board.observed.probe_reference.peak_to_peak }} peak to peak, seen once |
| Its generator sine | The generator screen, Sine, 1 kHz, {{ board.observed.generator_sine.setting }}, output on | A sine that stands on {{ board.observed.generator_sine.lowest }}. One pair read {{ board.observed.generator_sine.peak_to_peak }} peak to peak at {{ board.observed.generator_sine.frequency }}, seen once |
| Its resistance range | Test leads in the jacks, ohms | Leads touching: next to nothing. Leads apart: open |

A square wave is a signal that is high for half of each cycle and low for the other half; peak to peak is the distance from its lowest point to its highest. The reference and the sine come out at the generator's two terminals, on the side of the case under the rubber cover marked {{ board.markings.generator }}: the signal terminal is {{ board.generator_terminals.signal }}, and the ground terminal is {{ board.generator_terminals.ground }}.

![The signal generator's two terminals on the {{ board.label }}, with the cover open.](assets/generator-terminals-zt706s.svg){alt="A long opening in the side of the case with three things in a row. A round terminal with a hole, named Ground. A flat terminal with an opening, named Signal. The USB socket."}

### The order of work

1. **Outside first.** Do as much as you can with the case closed. The screen, the keys, the sounds, the USB cable, the jacks and the terminals tell you much, and the case is closed, so no tip can reach the board. Open the instrument only when a step below sends you in.
2. **Power.** Without a supply nothing else says anything. {{ ref("faults/power", "Power, start and charging") }}.
3. **Is the processor running?** A processor that does not run explains every other symptom. {{ ref("faults/alive", "Is the processor running?") }} uses Recovery, a separate small program in the instrument whose USB drive does not depend on the performance profile. A computer that does not see the instrument proves nothing here: the firmware's USB data link runs only in the 200 MHz profile.
4. **One function at a time.** The meter, the oscilloscope and the generator are separate parts, so a fault in one leaves the others working, and the good instrument gives each a known source. {{ ref("faults/meter", "The multimeter") }}, {{ ref("faults/scope", "The oscilloscope") }}, {{ ref("faults/generator", "The generator") }}.
5. **Only then the board.** Everything on the open board is slower and riskier, and a fault you have narrowed to one function tells you where to look. {{ ref("faults/board", "On the open board") }} gives the readings with the cell out, and {{ ref("opening/live", "Measure on the open board while it runs") }} is the one method for readings while it runs.

### Two habits

**Write down what you expect before you read.** If you have only read the number you will accept it; if you have written down a figure and a range, a reading outside it is a finding.

**Change one thing at a time, and swap.** Move a part from the good instrument to the unit, or the other way, and see whether the fault moves with it. A fault that follows the part is in the part. A fault that stays is in the instrument. A cell, a probe, a test lead and a fuse can be swapped; the sections that follow use it where it applies.

### What this chapter cannot yet tell you

We have not reached the display side of the board with a probe. So the processor's serial links to the meter chip and to the generator, the 25 MHz crystal, the backlight drive and the converter's clocks have no known-good reading from us, and the chapter does not print a check for them. We also have not measured the voltages of the supply rails on the board, or how far two good instruments differ from each other; where a row needs one of those it says that we have not measured it.
