{#! sources: wiki:Home; wiki:Supported-Devices !#}
The {{ board.label }} is three instruments in one case: a multimeter, an oscilloscope and a signal
generator. With OpenOSC, the open-source firmware this manual describes, it is also an instrument you
can learn on, because nothing about it is hidden.

This manual assumes you have never used any of the three. It starts with the first key press and
works up to the things people usually learn by trial and error: why a waveform will not stand still,
what a probe's X10 switch is for, how to read a serial bus. Every chapter says what a feature is for
and when you would reach for it before it says which keys to press.

It assumes nothing because we cannot know who will read it, what that reader already knows, or what other help
they will have. The one thing it takes for granted is that you read English. It is written for a student, for a
self-taught reader and for an engineer at the same time: a term is explained where it first appears or in the
{{ ref("reference/glossary", "Glossary") }}, and nothing is left out because it is hard.{% if board.inside is defined %} The parts about the
inside of the instrument, {{ ref("opening", "Opening the case") }}, {{ ref("inside", "What is inside") }} and
{{ ref("mods", "Modifying the hardware") }}, go as deep as we can take them. They are for the reader who repairs or modifies an instrument, and for the reader who
wants to contribute to OpenOSC: knowing the hardware that it runs on is the first step.{% else %} {{ ref("mods", "Modifying the hardware") }} gives what the project says of four changes to the hardware; we have not opened a {{ board.label }}, so it gives no step inside its case.{% endif +%}

You do not need to read it in order. If you only want to check a battery, go to
{{ ref("dmm-first/battery", "Measure a battery") }}. If you want the square wave the instrument puts out to check a probe, go to
{{ ref("generator/background", "Keeping the output on") }}, and {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} to switch it off.
To feed the signal generator into the oscilloscope, go to {{ ref("generator/what-for", "What a signal generator is for") }}. If you have just unpacked the instrument, read
{{ ref("safety", "Stay safe") }} first. It is short.
