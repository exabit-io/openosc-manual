{#! sources: physics: thermal noise, the random motion of electrons in a resistor that rises with its temperature; mains hum, the mains frequency coupled into a long wire by its electric and magnetic fields; this manual: scope-controls/vertical (volts per division), scope-controls/horizontal (time per division), scope-first/probe, scope-measure/math-fft ("FFT averages"), scope-measure/readouts; safety/usb-not-isolated; R12 (nothing connected to anything else in the hand exercise); screen scope-noise (the firmware's screen test, pictured on a computer) !#}
**Noise** is the part of a signal that nobody put there. It is the small, random wobble that every measurement carries with it, and it has more than one source.

### Where noise comes from

Noise comes from three places. The first is the circuit's own parts: the electrons in every resistor move at random, and the movement grows with temperature. The second is the mains. A long wire picks up the mains frequency from the wiring and the equipment around it, so the trace shows a regular hum at that frequency. The third is switching nearby: a relay, a motor or a switch makes a sharp pulse each time it changes, and the pulses reach a probe that is not shielded from them.

{{ shot("scope-noise", "A trace with noise on it, made on a computer by the firmware's screen test, not taken from an instrument. The wobble is the noise; the regular ripple is the hum.") }}

On the screen, noise shows as a trace that jitters from one picture to the next. Hum shows as a regular ripple that stays in the same place on the screen. A slower time per division puts more of the pattern into one picture, so the ripple becomes clearer, and a faster one shows less of it ({{ ref("scope-controls/horizontal", "Time per division") }}). Volts per division sets how big the noise looks: a smaller division makes the same noise look larger ({{ ref("scope-controls/vertical", "Change the volts per division") }}).

The FFT can average a number of pictures of a spectrum, which reduces the noise in the spectrum: {{ ref("scope-measure/math-fft", "MATH and FFT") }} gives the choices.

### Measure it

You need the oscilloscope and its probe, and the USB cable out. Nothing else is connected to anything else in this exercise, and no mains lead comes into it.

1. Take the USB cable out of the instrument ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). Turn channel 1 on, and set the volts per division to the smallest value the instrument offers, as {{ ref("scope-controls/vertical", "Change the volts per division") }} shows. Press {{ key("MODE") }} for the oscilloscope if the meter is showing.
2. Join the probe's tip to its own ground clip. The input now sees no signal. Write down what the trace does. We have not measured the instrument's own noise floor, so we give no figure for it.
3. Lift the tip from the clip, and hold it in your bare hand with the ground clip on nothing. This is the one exception to the rule in {{ ref("safety/limits#before-every-measurement", "Before every measurement") }}, "Keep your fingers behind the protective collar of the probe". It holds only with the instrument on {% if board.inside is defined %}its cell{% else %}its own power{% endif %}, the USB cable out, nothing else connected, and no mains lead anywhere in the exercise, so that the only source in the path is the instrument's own input. Write down what the trace does.

The check: the tip joined to its own ground clip gives the smallest trace. The tip in the hand gives a larger one, with a regular ripple, because your body usually picks up the mains. The result depends on the room. If the hand trace is no larger than the other, check that channel 1 is on and that the probe is set as {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }} says, and try again.

**Read more.** {{ book() }}.
