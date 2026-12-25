{#! sources: wiki:Signal-Generator; wiki:Controls; docs/AWG.md; src:include/openosc/generator/waveform.hpp (referenceSettings); src:src/ui/application_view.cpp; src:include/openosc/generator/module_output.hpp; src:src/ui/screens/generator_screen.cpp; locales/en.json; release:v0.23.12; screenshot generator-on-scope !#}
The generator does not stop when you leave its screen. Its output keeps running while you use the oscilloscope or
the multimeter, so a signal can be going out while you look at something else. This section explains how to tell
whether it is running, and what the instrument does when it starts.

**What it is for.** Keeping a test signal going while you measure with the other screens, and knowing when it is on.

**When would I use it?** You are testing a circuit with the generator and you switch to the oscilloscope to watch
the result. Or you have finished and want to connect something else: unclip the generator's signal lead first.
Switching the output off is not enough: the 1 kHz reference can still be on the terminal, as explained below. Before
you clip the generator to a circuit that is not one of ours, put all the clips on one identified common point, and stop
if you do not know which point that is, or that the circuit is separated from mains. See
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}.

{{ shot("generator-on-scope", "The oscilloscope screen with a small orange sine symbol in the top bar, just left of the memory label. It shows the generator output is on.") }}

### Tell whether the output is on

The output has three signs:

- On the generator screen, the word at the top left reads {{ says("Off") }} or {{ says("On") }}. The word follows the
  display language you chose in {{ menu("Settings", "Language") }}. The Output card under the F4 key does too, and both
  change at once if you change the language while the output is on.
- On the oscilloscope screen, a small orange sine symbol appears in the top bar while the generator output is on. It
  sits just left of the memory label. When the output is off, the symbol is not there. The symbol shows only your
  output. It does not show the 1 kHz reference, which can be on the terminal while the output is off.
- On the grid of the oscilloscope, at the top right, a line such as **GEN Square 10kHz** gives the shape and the frequency
  while the output is on. To keep that part of the grid free, set {{ menu("Analyze", "Display", "Generator details") }} to
  {{ says("Off") }}. The symbol in the top bar stays.

To turn the output on or off, open the generator screen, then press {{ key("F4") }}. {{ key("HOLD") }} does the same.

1. Hold {{ key("MODE") }} to open the generator screen.
2. Press {{ key("F4") }}. The word at the top left changes between {{ says("Off") }} and {{ says("On") }}.
3. Tap {{ key("MODE") }} to go back to the oscilloscope. The sine symbol is there while the output is on.

### What happens when you switch the instrument on

The output is off after you switch the instrument on, unless you change
{{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }}. Its default is
{{ default("settings/device/power/generator/generator-at-startup") }}.

- **{{ says("Off") }}** leaves the output off after power-on.
- **{{ says("Restore last") }}** turns the output on again if you last switched it on before you turned the
  instrument off. An Arbitrary waveform loaded from a file comes back only when the file passes its check: see
  {{ ref("generator/awg", "Your own waveforms") }}. A wave cloned from the oscilloscope comes back only if you saved it as
  a file straight after sending it, or loaded that file later: see {{ ref("scope-measure/waveform-clone", "Waveform clone") }}.

### The probe reference square wave

While the oscilloscope is in use and the generator output is off, the instrument puts a 1 kHz square on the generator's
signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is
there so that you can check a probe, and it is not the wave you set. The two models do this in the way described in
{{ ref("scope-first/first-signal", "Put a signal on the screen") }}.
If you see a square wave on the output when you did not turn the output on, this is the reference, not a fault. No
square at all with the output off is normal when the reference setting is off, the oscilloscope is not in use, a zero
calibration runs, or the multimeter's serial output is on.
{% if board.id == "zt703s" %}
On the ZT-703S the square wave is made by the timer as PWM, at 1 kHz and 50 % duty, and it comes out of the signal generator
output port.
{% endif %}
{% if board.id == "zt706s" %}
{% if board.generator_terminals is defined %}
On the ZT-706S this is the firmware's reference square wave, sent out of the signal terminal under the GEN cover, {{ board.generator_terminals.signal }}, as described in the first-signal section. The OpenOSC maintainer tested this on a ZT-703S. We have seen it on a ZT-706S: about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off.
{% else %}
On the ZT-706S this is the firmware's reference square wave, sent out of the signal generator output port (marked **{{ board.markings.generator }}**), as described in the first-signal section. The OpenOSC maintainer tested this on a ZT-703S. We have seen it on a ZT-706S: about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off.
{% endif %}
{% endif %}

{% if board.id == "zt703s" %}
### The sample rate with the DAC

While the generator streams from its DAC, the highest sample rate of the oscilloscope is halved. The oscilloscope
shows the note {{ says("GEN on DAC: Scope max sample rate /2 while it runs") }} while this is so.
{% endif %}

### When it goes wrong

- **A square wave is still on the output after you switched the output off.** With the output off and the oscilloscope
  on screen, the instrument puts its 1 kHz reference square wave on the terminal, unless the reference is switched off.
  It is not your signal. Unclip the generator's signal lead before you change the circuit. The sine symbol in the top
  bar being gone shows only that your signal is off. If there is no square at all with the output off, that is normal
  when the reference setting is off, the oscilloscope is not in use, a zero calibration runs, or the multimeter's serial
  output is on.
- **The output is on after you switched the instrument on.** Check {{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }}.
  It may be set to {{ says("Restore last") }}.

::: {.callout .try}
Turn the output on, tap {{ key("MODE") }} to see the oscilloscope, and find the sine symbol in the top bar. Then hold
{{ key("MODE") }} to go back to the generator, press {{ key("F4") }} to turn the output off, and tap
{{ key("MODE") }} again. The symbol should be gone.
:::
