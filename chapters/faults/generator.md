{#! sources: src:src/ui/screens/generator_screen.cpp:41-48 (the status word: SENDING while a message is on the wire or waits for its acknowledgement; NO ACK when none came; OUTPUT ERROR when the instrument's own transmitter did not finish); src:src/generator/module_link.cpp:34-42 (the attempts, and the stuck transmitter); src:locales/en.json (generator_sending, generator_no_ack, generator_output_error); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: 50 % duty, 3.0 V at the module's factory setting); board:observed.generator_sine (one ZT-706S); board:observed.probe_reference (one ZT-706S); board:generator_terminals (signal and ground); board:markings.generator; the manufacturer's manual, PDF page 25 !#}
The generator makes signals at its terminals. The sine wave does not come from the processor. It comes from a generator module, which the firmware calls an external module and reaches over a serial link of its own. The processor sends the module each new setting as a message over a serial link, a pair of wires that carry a message one bit at a time. The module answers with an acknowledgement, a short reply that says the message arrived. When the processor gets no acknowledgement, it tries again, and then it reports the fault on the screen.

The terminals are on the side of the case, under the rubber cover marked {{ board.markings.generator }}, which also covers the USB socket. The signal terminal is {{ board.generator_terminals.signal }}. The ground terminal is {{ board.generator_terminals.ground }}. The rows below use the good instrument's oscilloscope to read the signal at those terminals. Do not connect any voltage from outside to these terminals. They are the instrument's own output, and the manufacturer's manual warns against it (PDF page 25 of the ZT-706S manual).

### No square wave on the terminal, with the reference on and the output off

1. On the unit, put its oscilloscope on screen with {{ key("MODE") }}, switch on its 1 kHz reference, as in {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, and make sure its generator output is off. The reference is made only then. On the meter screen, or while a zero calibration runs, there is none, so no square wave there is no finding.
2. On the good oscilloscope, set the probe's switch and the channel's probe setting to match, X10 and 10:1 for instance. Connect the probe tip to the signal terminal, and the ground clip to the ground terminal.
3. Read the picture. It should be a square wave at 1 kHz, with half of each cycle high, at about 3.0 V, the firmware's nominal level.

The known-good value is the firmware's reference: 1 kHz and a nominal 3.0 V, the module's default. On one ZT-706S that we read, the screen showed {{ board.observed.probe_reference.screen_read }} with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }}, a tenth of the signal, so {{ board.observed.probe_reference.peak_to_peak }} peak to peak, at {{ board.observed.probe_reference.frequency }}. How that reading was taken, and why a peak-to-peak readout shows a little more, is in {{ ref("faults/scope", "The oscilloscope") }}. If there is no square wave at all, the generator module, its link or the processor is the suspect. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}.

### No sine wave with the output on

1. Set the generator to a sine wave of 1 kHz at {{ board.observed.generator_sine.setting }}, and switch its output on, as in {{ ref("generator/what-for", "What a signal generator is for") }}.
2. Read the status word on the generator screen.
   - {{ says("SENDING") }} means a setting is on its way to the module, or is waiting for the module's reply. It is normal for a moment after a change.
   - {{ says("NO ACK") }} means no acknowledgement came after the instrument tried again. The module, or the wire to it, is not answering.
   - {{ says("OUTPUT ERROR") }} means the instrument's own transmitter did not finish sending. The fault is then on the processor's side of the link, not in the module.
3. Read the sine on the good oscilloscope at the signal terminal, as in the row above. Its size should be near the setting you chose. If it is far off, read the status word again before you blame the module.

On one ZT-706S that we read, a setting of {{ board.observed.generator_sine.setting }} gave a sine that stood on {{ board.observed.generator_sine.lowest }}, measured {{ board.observed.generator_sine.peak_to_peak }} peak to peak, and had a frequency of {{ board.observed.generator_sine.frequency }}. That is the known-good reading for one unit. Another unit may read a little differently, and we have not measured how far two good units differ.

If the status word says {{ says("NO ACK") }} or {{ says("OUTPUT ERROR") }}, the module and its link are inside the case. Checking them needs the back off, as in {{ ref("faults/board", "On the open board") }}.

### The frequency or the amplitude is wrong

1. Choose three settings of your own, each a frequency and an amplitude that the generator accepts.
2. For each setting, read the frequency and the peak-to-peak voltage on the good oscilloscope at the signal terminal.
3. Set the same three settings on the good instrument, if it is also a ZT-706S, and read the same things on its own generator.

The known-good value is the good instrument's reading at the same setting. Where the two readings agree, the generator is right at that setting. Where they differ, read each one again before you decide. A reading that changes each time you read it needs a second look before you call it a fault. We have not measured how far two good instruments differ at each setting, so the amount of disagreement that is too much is not yet known.
