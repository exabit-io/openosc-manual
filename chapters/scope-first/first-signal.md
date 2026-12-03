{#! sources: wiki:Oscilloscope; wiki:Signal-Generator; wiki:Controls; zoyi:generator; src:include/openosc/generator/module_output.hpp; screenshot scope-first-look; board:markings !#}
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

While the generator output is {{ says("OFF") }}, the oscilloscope screen drives the signal generator output port with a 1 kHz square wave. It is the signal used to adjust the X10 probes. After you switch the instrument on, the generator
output is off by default. It comes on again only if **Generator at startup** is set to {{ says("Restore last") }}
and the output was on when you last switched the instrument off.

1. Switch the instrument on. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that
   the output reads {{ says("OFF") }}, and leave it off. Tap {{ key("MODE") }} to go back to the oscilloscope.
2. Connect the probe to the **CH1** input and to the signal generator output port, so that channel 1 sees the square wave.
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
signal works on this model again from version 0.22.11. The firmware sends the square wave out of the generator
module's signal generator output port while the generator output is {{ says("OFF") }} and the oscilloscope is the screen in use. It is
a 1 kHz, 50 % square wave, nominally 3.0 V. The OpenOSC maintainer has not confirmed this on a ZT-706S: the
test was made on a ZT-703S.

1. Hold {{ key("MODE") }} for about one second to open the generator screen. Check that the output reads {{ says("OFF") }},
   and leave it off.
2. Tap {{ key("MODE") }} to go back to the oscilloscope screen.
3. Connect the probe to the **CH1** input.
4. Connect the probe to the signal generator output port.{% if board.markings.generator is defined %} It is under the rubber cover on the right side of
   the instrument, which is marked **{{ board.markings.generator }}**.{% endif %}
5. Read the picture. A square wave jumps between two flat levels. Count the divisions between the levels as
   you learned in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

For other signals, such as a sine wave or a square wave at another frequency, set the generator yourself, as
described in {{ ref("generator/what-for", "What a signal generator is for") }}.

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port. The oscilloscope input and the signal
generator output share a common ground, so pay attention to polarity when using them.
:::
{% endif %}

### When it goes wrong

- **The screen shows a flat line.** The probe is not reaching the signal, or the scale is too large for
  it. Check the connections first. Then change the scale as shown in
  {{ ref("scope-first/what-it-shows", "What the grid means") }}.
- **The square wave looks rounded or has a bump at each corner.** The probe may not be adjusted to the
  channel. Compensating the probe is covered in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
- **The screen shows the multimeter.** Press {{ key("MODE") }} to switch to the oscilloscope.

::: {.callout .try}
Once you see the square wave, press {{ key("HOLD") }} to freeze it. Count the divisions across one full
wave. Press {{ key("HOLD") }} again to let the picture move on.
:::
