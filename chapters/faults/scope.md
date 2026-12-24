{#! sources: src:include/openosc/generator/waveform.hpp (the 1 kHz reference: a square wave at 50 % duty, at the module's default 3.0 V); src:src/acquisition/frontend.cpp (the range is set through the control word, and the relays change over with it); src:locales/en.json (msg_needs_ch1_alone_at_10_25_ns, and the Hardware zero and interleave texts); board:generator_terminals (the signal and ground terminals, as printed); board:observed.probe_reference (read once on one ZT-706S); board:observed.interleave_offset_measured (one measurement on one unit) !#}
The oscilloscope draws the voltage of a signal against time. This section checks it with the reference: a 1 kHz square wave that a second instrument makes at its signal terminal. A square wave is a signal that is high for half of each cycle and low for the other half. The second instrument is the good instrument, one that you know works, and you use it as the source. The instrument you test is the unit. The order of work is in {{ ref("faults/order", "Two instruments, and the order of work") }}.

Each row names the place, the good instrument's result, and what the result means.

### A channel shows a flat line, or the wrong size

The two channels are the round sockets labelled CH1 and CH2 at the top end of the case. Each takes a probe, a lead with a tip and a ground clip. The probe has a switch with two positions, X1 and X10. The switch and the channel setting must match. The probe page explains them: {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

1. On the good instrument, put its oscilloscope on screen, switch on its 1 kHz reference, as in {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, and keep its generator output off. The reference is made only then. First look at the square wave on the good instrument's own channel: only then is a flat line on the unit a finding.
2. Hook the unit's CH1 probe on the good instrument's signal terminal, {{ board.generator_terminals.signal }}, and clip the probe's ground clip to the good instrument's ground terminal, {{ board.generator_terminals.ground }}, so that both connections hold without a hand.
3. On the unit, set the probe switch to match the setting the screen shows for CH1. Read the picture: it should be a square wave at 1 kHz. A probe switch that does not match the channel setting shows a size wrong by a factor of ten, so check it before you blame the channel.
4. Move the same connections to the unit's CH2 probe: its hook on the signal terminal and its ground clip on the ground terminal, so that they hold without a hand. Read again. The second picture should match the first. If one channel shows a flat line or the wrong size, that channel is the suspect.
5. Change the unit's mode, for instance from the meter to the scope, and listen to its relays. Do the same on the good instrument, and compare the two by ear. On our instrument the relays were heard to click on a change of mode, and at power on and off.

The known-good values are these. The firmware makes the reference at 1 kHz, with half of each cycle high, at a nominal 3.0 V, the module's default level. Read once on the oscilloscope of one of our ZT-706S, the reference was {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}. With the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }} the screen showed {{ board.observed.probe_reference.screen_read }}, a tenth of the signal: that is the factor of ten a mismatched switch gives, and the check above. A second look, with the channel set to match the switch, gave a peak-to-peak readout of {{ board.observed.probe_reference.readout_peak_to_peak }}. That readout counts the short spikes on the square wave's edges, so it reads higher than the level of the wave itself. We have not read the same signal at X1.

If the channel still shows a flat line with the reference connected, the channel's input or its converter is the suspect. A converter is the chip that turns the voltage into numbers. Checking it needs the back off, as in {{ ref("faults/board", "On the open board") }}.

### Both channels show nothing, or only noise

Before you suspect the hardware, check the setup: both channels switched on, and a time per division at which a 1 kHz wave shows several cycles across the screen. The message {{ says("Needs CH1 alone at 10/25 ns, no Roll/GEN") }} belongs to {{ ref("settings/device/scope-calibration/interleave-offset/start-measurement", "Start measurement") }} on the Interleave offset page of the scope calibration settings. It refuses that calibration measurement, and it says nothing about a channel. Roll is the mode for slow signals, explained in {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.

If both channels still show nothing, connect the reference to both channels in turn, as in the row above. If neither channel shows the square wave, the converter, or its clock, is the suspect. The clock is the regular pulse that sets the speed at which the converter counts. Each step the converter counts is a code. Checking the converter needs the back off, as in {{ ref("faults/board", "On the open board") }}.

On one ZT-706S we measured the offset of the converters once. Before the measurement the offset read {{ board.observed.interleave_offset_measured.before }}, and after it {{ board.observed.interleave_offset_measured.offset }}. That is one measurement on one unit, not a limit for another unit.

### Two oscilloscopes read one signal at different frequencies

Use the good instrument's reference as the source for both scopes.

1. Put the unit's CH1 probe on the good instrument, as in the first row: its hook on the good instrument's signal terminal and its ground clip on the good instrument's ground terminal, so that the connections hold without a hand.
2. Put the good instrument's own CH1 probe on the same signal: its hook on the signal terminal and its ground clip on the same ground, so that both scopes see one signal and it holds without a hand.
3. Read the frequency on each scope. Both should read the same figure, close to 1 kHz.
4. Compare the two figures. If they differ, the two time bases differ. This check does not say which is right: the reference is 1 kHz only nominally, and one pair of ours read the figure below.

The firmware's reference is nominally 1 kHz. On one ZT-706S the frequency readout showed {{ board.observed.probe_reference.readout_frequency }} for it. We have not measured how far two good instruments differ from each other, so state the spread as you measure it on your own pair.
