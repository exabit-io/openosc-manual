{#! sources: wiki:Oscilloscope; wiki:Signal-Generator; zoyi:probe (ZT-706S manual, PDF p13-14); zoyi:probe (ZT-703S manual, PDF p13-14); src:include/openosc/settings/instrument_preferences.hpp; src:src/ui/editors/channel_editor.cpp; src:include/openosc/generator/module_output.hpp; locales/en.json; board:probe (the leaflet of the P2060 probe) !#}
A probe is the cable with a tip that carries the signal from your circuit to the instrument. The probe
has a small switch on its body with two positions, **X1** and **X10**. The switch tells the probe how much
to shrink the signal before it reaches the instrument. The instrument must be told the same number, so
that its volts per division are right. This section explains how to set that number, and how to check the
probe.

**What it is for.** Making the volts on the screen match the volts at the probe tip.

**When would I use it.** Every time you change the switch on the probe, and once when you first connect a
probe. You also need it when a voltage reading looks ten times too big or too small.

::: {.callout .safety}
Keep your fingers behind the protective collar on the probe body. Do not touch the metal parts on the top of the probe
when it is connected to a high-voltage source.
The limits for the probe are in {{ ref("safety/limits", "What the inputs can take") }}.
:::

### Set the probe ratio

The instrument starts each channel at {{ says("1:1") }}, which is the same as X1. The list offers 1:1, 10:1, 20:1, 50:1,
100:1, 200:1, 500:1, 1000:1 and 10000:1. The Position card on the screen shows the current ratio with a lower
case x: {{ says("x1") }} for 1:1, and {{ says("x10") }} for 10:1.

1. Look at the switch on the probe. Note whether it is at **X1** or **X10**.
2. Hold {{ key("F1") }} for a moment. By default this opens the probe list for the selected channel directly. The
   same list opens from {{ key("MENU") }} on the scale, then the channel panel, then the {{ says("Probe") }} row, or from
   {{ key("F2") }} in the channel panel.
3. Choose the ratio that matches the switch: {{ says("1:1") }} for X1, or {{ says("10:1") }} for X10. Use {{ key("↑") }} or
   {{ key("↓") }} to move through the list.
4. Press {{ key("MENU") }} to keep it. If the channel panel is still open, press {{ key("F4") }} to close it.
5. Look at the Position card, under {{ key("F2") }}. It reads {{ says("CH1 DC x1") }} for 1:1. For 10:1 it
   reads the same with {{ says("x10") }}.

::: {.callout .jargon}
**X1** and **X10** name the two positions of the probe's switch. In X1 the probe passes the signal as it
is. In X10 it makes the signal one tenth as large before it reaches the input. A {{ says("10:1") }} ratio in the
instrument tells the readings to allow for that.
:::

The manufacturer's manual gives one reason for using X10: to use the full bandwidth of the oscilloscope, set the
switch to 10, or use a probe with a higher specification. The X10 range also takes a higher input voltage, as the probe's limits show.

::: {.callout .why}
If the probe switch is at X10 and the instrument is at 1:1, every voltage reading is ten times too small. The
instrument reads one tenth of the voltage at the tip and does not know it. Time and frequency readings do not change.
{% if board.observed is defined and board.observed.probe_reference is defined %}
On one ZT-706S, with the instrument at 1:1, the {{ board.observed.probe_reference.peak_to_peak }} test signal at the signal
terminal read as {{ board.observed.probe_reference.screen_read }}, a tenth of it: the probe's switch was at {{ board.observed.probe_reference.probe_switch }}.
{% endif %}
Always set the instrument to match the switch.
:::

### Compensate the probe

The manufacturer's manual recommends a compensation check when you first connect a probe to the
oscilloscope. Probes that have not been compensated, or that have compensation deviations, may give
measurement errors. The check uses a 1 kHz square wave. If {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off, set your generator to a 1 kHz square wave, as in {{ ref("generator/what-for", "What a signal generator is for") }}.

{% if board.probe is defined %}Before you adjust, set the probe switch to X10 and the channel to 10:1, as the leaflet asks for the
X10 position. {% else %}Before you adjust, set the probe switch and the channel's ratio to the same value, as described above. {% endif +%}

1. Connect the probe to channel 1 and to a 1 kHz square wave, as described in
   {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. The ground clip needs no connection for this
   check: inside the instrument, the probe's ground is already joined to the ground of the generator output, as
   {{ ref("tour/jacks", "Jacks and connectors") }} explains. Leave the clip free, away from anything metal.
2. Press {{ key("AUTO") }} and look at the square wave on the screen. On the Quick setting, the default, a tap starts Auto
   Setup; on the Classic setting, hold the key for two seconds. See {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
3. Look at the top corners of the square wave. The manufacturer's manual names three results: **Compensation Normal**,
   **Overcompensation** and **Undercompensation**. An overcompensated probe overshoots at the corners. An
   undercompensated probe has rounded corners. When the probe is compensated, the corners are flat.
4. If the corners are not flat, adjust the capacitance on the probe with the adjustment rod that comes with
   it, or with a non-metal rod of the same kind. Change it a little, and check the picture again.

{% if board.probe is defined %}
The leaflet of the {{ board.probe.model }} probe, the one in the box of the {{ board.label }} we photographed for
this manual, adds two things. The leaflet says the trimmer is for the X10 position. The trimmer is the small screw in the body of the plug that goes
into the instrument, and the rod is what the leaflet calls the adjustment tool. Turn the trimmer until
the top of the square wave is flat.
{% endif %}

{% if board.id == "zt706s" %}
{% if board.generator_terminals is defined %}
On this model the 1 kHz square wave comes from the signal terminal, {{ board.generator_terminals.signal }}, one of two
bare terminals under the rubber cover marked **{{ board.markings.generator }}** and USB, while the generator output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off,
as described in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. The OpenOSC maintainer tested this on a ZT-703S. We have seen it on one ZT-706S: about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off, read through a probe at {{ board.observed.probe_reference.probe_switch }}.
{% else %}
On this model the 1 kHz square wave comes from the signal generator output port (marked **{{ board.markings.generator }}**, under the rubber cover on the right side) while the generator output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off,
as described in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. The OpenOSC maintainer tested this on a ZT-703S. We have seen it on one ZT-706S: about {{ board.observed.probe_reference.peak_to_peak }} peak to peak at {{ board.observed.probe_reference.frequency }}, with the generator output off, read through a probe at {{ board.observed.probe_reference.probe_switch }}.
{% endif %}
{% endif %}

{% if board.id == "zt703s" %}
On this model the 1 kHz square wave comes from the signal generator output port while the generator output is off, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off,
as described in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}.
{% endif %}

### When it goes wrong

- **The voltage reading is ten times too big or too small.** Check the probe switch first. Then check the Position
  card. The two must match.
- **The corners of the square wave are not flat.** The probe needs compensating, as above.

::: {.callout .try}
Set the instrument to 10:1 with the probe switch at X10. Look at the Position card and the picture. Then
set the instrument back to 1:1 and look again. The same signal's voltage now reads ten times smaller on the screen.
Put the instrument back to 10:1 before you finish, so that it matches the switch.
:::
