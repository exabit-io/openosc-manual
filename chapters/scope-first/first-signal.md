{#! sources: wiki:Oscilloscope; wiki:Signal-Generator; wiki:Controls; zoyi:generator (ZT-706S manual, PDF p25); zoyi:generator (ZT-703S manual, PDF p7, PDF p24); zoyi:serial-output (ZT-703S manual, PDF p32); src:include/openosc/generator/module_output.hpp; release:v0.23.12; screenshot scope-first-look; board:markings !#}
The first thing to see on the screen should be a signal you already know. A square wave is the easiest
shape to recognise: it jumps between two levels and stays on each level for a while. If the screen shows
one, the probe, the channel and the screen are all working.

**What it is for.** Checking that the whole chain works, from the probe tip to the picture, before you
measure anything you care about.

**When would I use it.** Right after you unpack the instrument, and again whenever a picture looks wrong
and you want to know whether the instrument or your circuit is at fault.

{{ shot("scope-first-look", "The oscilloscope with a sine wave on channel 1 (yellow) and a square wave on channel 2 (blue). A square wave on your screen looks like the blue trace.") }}

Where the square wave comes from depends on the model. Read the part for your {{ board.label }}.

{% if board.id == "zt703s" %}
### The ZT-703S test signal

While the generator output is {{ says("Off") }}, the oscilloscope screen drives the signal generator output port with a 1 kHz square wave at 50 % duty, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is the signal used to adjust the X10 probes. The port is on the right-hand side of the instrument, below the USB interface (manufacturer's manual, page 3). After you switch the instrument on, the generator
output is off by default. It comes on again only if **Generator at startup** is set to {{ says("Restore last") }}
and the output was on when you last switched the instrument off.

1. Switch the instrument on. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that
   the output reads {{ says("Off") }}, and leave it off. Tap {{ key("MODE") }} to go back to the oscilloscope.
2. Connect the probe to the **CH1** input and to the signal generator output port, so that channel 1 sees the square wave. The manufacturer's manual says to connect the probe to the signal output port for the measurement.
3. Read the picture. A square wave jumps between two flat levels. Count the divisions between the levels
   as you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

::: {.callout}
The voltage at the signal generator output port has not been measured. Do not assume a size for it.
:::
{% endif %}

{% if board.id == "zt706s" %}
### The ZT-706S test signal

{{ board.status }}

The ZT-706S has its own 1 kHz square wave for probe checks. OpenOSC's documentation says the probe compensation
signal works on this model again from version 0.22.11. {% if board.generator_terminals is defined %}
The firmware sends the square wave out of the signal terminal, {{ board.generator_terminals.signal }}. The two bare
terminals sit under the rubber cover marked **{{ board.markings.generator }}** and USB. The square wave is sent
while the generator output is {{ says("Off") }} and the oscilloscope is the screen in use, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is a 1 kHz, 50 % square wave.
{% else %}
The firmware sends the square wave out of the signal generator
output port, which is under the rubber cover on the right side of the instrument and marked **{{ board.markings.generator }}**,
while the generator output is {{ says("Off") }} and the oscilloscope is the screen in use, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. It is a 1 kHz, 50 % square wave.
{% endif %}
The firmware's source gives its amplitude as nominally 3.0 V.
The OpenOSC maintainer tested this on a ZT-703S. We have seen it on one ZT-706S: about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off. The probe's switch was at {{ board.observed.probe_reference.probe_switch }} and the channel was set to {{ board.observed.probe_reference.channel_setting }}, so the screen read {{ board.observed.probe_reference.screen_read }}, a tenth of it.

1. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that the output reads {{ says("Off") }},
   and leave it off.
2. Tap {{ key("MODE") }} to go back to the oscilloscope screen.
3. Connect the probe to the **CH1** input.
{% if board.generator_terminals is defined %}
4. Hook the probe's tip onto the signal terminal, {{ board.generator_terminals.signal }}. The probe's hook fits it.
{% else %}
4. Connect the probe to the signal generator output port.
{% endif %}
5. Read the picture. A square wave jumps between two flat levels. Count the divisions between the levels as
   you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

For other signals, such as a sine wave or a square wave at another frequency, set the generator yourself, as
described in {{ ref("generator/what-for", "What a signal generator is for") }}.

{% endif %}

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port.
With the output OFF, the 1 kHz square can still be on the generator output while the oscilloscope is in use. Disconnect the probe or lead from the output before you change the wiring or connect another circuit. Switching the output off is not enough.
{% if board.manual.generator_caution %}
The manufacturer's manual says that the oscilloscope input and the generator output share a common ground, so pay attention
to polarity when using them.
{% else %}
The manufacturer's manual for the ZT-703S has no caution about a voltage on this port; its manual for the ZT-706S does. The
ZT-703S manual does say, about the multimeter's serial output, that the ground of this port is the same as the ground of the
oscilloscope probe (page 28): mind which wire is which.
{% endif %}
:::

### When it goes wrong

- **The screen shows a flat line.** The probe is not reaching the signal, or the scale is too large for
  it. Check the connections first. Then change the scale as shown in
  {{ ref("scope-first/what-it-shows", "What the grid means") }}. A 1 kHz square with the output off is the reference, not a
  fault. No square with the output off is normal when the {{ says("1 kHz reference") }} setting is off, the oscilloscope is
  not the instrument in use, a zero calibration is running, or the multimeter's serial output is on: see
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}.
- **The square wave looks rounded or has a bump at each corner.** The probe may not be adjusted to the
  channel. Compensating the probe is covered in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
- **The screen shows the multimeter.** Press {{ key("MODE") }} to switch to the oscilloscope.

::: {.callout .try}
Once you see the square wave, press {{ key("HOLD") }} to freeze it. Count the divisions across one full
wave. Press {{ key("HOLD") }} again to let the picture move on.
:::
