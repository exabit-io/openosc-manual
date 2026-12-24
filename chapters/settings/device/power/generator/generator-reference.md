{#! fingerprint: 15fd54072b5168b9 !#}
{#! open: Whether the square still runs while HOLD freezes the picture is not checked on a board; the source keeps the scope active while it is held. !#}
{#! open: The sources do not say why a reader would switch the reference off. !#}
{#! open: ZT-703S: the generator terminals are reported but not checked on a ZT-703S. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/generator/waveform.hpp; src:src/generator/output.cpp; src:src/generator/module_output.cpp; src:src/instrument/poll.cpp; src:include/openosc/instrument/data_access.hpp; src:include/openosc/settings/preferences.hpp; src:src/settings/preferences_json.cpp; docs/SCPI_DESKTOP.md; release:v0.23.5; locales/en.json !#}
The 1 kHz reference is a square wave that the instrument puts out by itself, for checking a probe. This row
switches it on and off. Unless you change it, it is {{ default("settings/device/power/generator/generator-reference") }}.

**What it is for.** While the oscilloscope is the instrument in use and your own generator output is off, the
instrument drives a 1 kHz square wave out of the generator. You use it to check and adjust a probe, as in
{{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.

**When to change it.** Keep the reference on when you want the probe check ready without setting the generator.
Turn it off if you do not want the instrument to put this square wave out while your output is off. The sources
do not say why you would do that, so the choice is yours.

The choices are {{ choices("settings/device/power/generator/generator-reference") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Generator", "1 kHz reference") }}, on the {{ row_page("settings/device/power/generator/generator-reference") }} page of its list (Power itself is on the {{ row_page("settings/device/power") }} page of Device), and press {{ key("MENU") }}. The row flips to the other
   choice at once.

To go back, press {{ key("MENU") }} on the row again.

**When the square appears.** It comes out only when all of these hold:

- the row is {{ says("On") }};
- the oscilloscope is the instrument in use, not the multimeter;
- your generator output is {{ says("Off") }} (when you switch the output on, the reference stops);
- nothing is holding the generator output: the instrument is not switching off or changing its clock, no zero
  calibration is running, and the multimeter's serial output is not running (see
  {{ ref("dmm-tools/logging", "Logging") }}).
{% if board.id == "zt703s" %}
- after a fault in the generator output, it stays off until you switch the output off yourself.
{% endif %}

The check looks at which instrument is in use, not at what the screen shows. A menu open over the oscilloscope
does not stop it. In parallel mode, which a program turns on with SYST:PAR ON, the oscilloscope counts as in use even
while the multimeter is on screen. The square can then be on the output with the multimeter shown, so disconnect the
lead first.

**What it looks like.** The square is 1 kHz with a 50 % duty.
{% if board.id == "zt703s" %}
On the ZT-703S it is a logic-level signal from the generator output, where your own signal comes out too. The
sources give no voltage for it, so measure it on channel 1 to know its size.
{% else %}
On the ZT-706S the square comes out of the signal terminal, {{ board.generator_terminals.signal }}, under the
rubber cover marked **{{ board.markings.generator }}** and USB. The firmware's source gives its amplitude as
nominally 3.0 V.
{% endif %}

**Remembered.** The instrument keeps the choice with its other settings. An Off stays Off after you switch the
instrument off and on again, and a row that was never changed stays On.
