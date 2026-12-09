{#! sources: wiki:Home; wiki:Supported-Devices !#}
The {{ board.label }} is three instruments in one case: a multimeter, an oscilloscope and a signal
generator. With OpenOSC, the open-source firmware this manual describes, it is also an instrument you
can learn on, because nothing about it is hidden.

This manual assumes you have never used any of the three. It starts with the first key press and
works up to the things people usually learn by trial and error: why a waveform will not stand still,
what a probe's X10 switch is for, how to read a serial bus. Every chapter says what a feature is for
and when you would reach for it before it says which keys to press.

It assumes nothing because we cannot know who will read it, or what other help that reader will have. It is not
a manual for beginners only, and it does not stop where the first steps end.{% if board.inside %} The parts about the
inside of the instrument, {{ ref("opening", "Opening the case") }} and {{ ref("inside", "What is inside") }}, go as
deep as we can take them. They are for the reader who repairs or modifies an instrument, and for the reader who
wants to contribute to OpenOSC: knowing the hardware that it runs on is the first step.{% endif %}

You do not need to read it in order. If you only want to check a battery, go to
{{ ref("dmm-first/battery", "Measure a battery") }}. If you want the square wave the instrument puts out to check a probe, go to
{{ ref("generator/background", "Keeping the output on") }}, and {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} to switch it off.
To feed the signal generator into the oscilloscope, go to {{ ref("generator/what-for", "What a signal generator is for") }}. If you have just unpacked the instrument, read
{{ ref("safety", "Stay safe") }} first. It is short.
