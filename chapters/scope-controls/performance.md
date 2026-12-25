{#! sources: wiki:Performance-Profiles; wiki:Supported-Devices; wiki:Oscilloscope; src:include/openosc/board/capabilities.hpp; src:src/ui/settings/properties.cpp; board:observed.performance_page (one ZT-706S); locales/en.json !#}
The instrument has three performance profiles. Each one sets how fast the processor runs and how many readings
per second the oscilloscope takes from each channel. The 280/140 profile takes the most readings, so a fast edge
has more points on it. The default, 200/100, is the only profile that also keeps the USB data connection working.
You choose the profile in Settings, and the choice applies at once.

**What it is for.** Trading sampling speed against the USB data connection: the profile with the fastest
sampling does not allow USB data.

**When would I use it?** A fast edge looks rounded or has too few points on it: a faster profile helps. You
want to control the instrument from a computer over USB: the default profile is the one that allows it.

::: {.callout .jargon}
**MS/s** means millions of samples per second.
:::

The **sample rate** is the number of readings the oscilloscope takes each second from one channel, written as
samples per second (S/s). It is explained in {{ ref("scope-controls/horizontal", "Time per division") }}. A faster
sample rate puts more points on each fast edge.

### The three profiles

| Profile | Processor clock | Sample rate per channel | USB data |
| --- | --- | --- | --- |
| **200/100** (default) | 200 MHz | 100 MS/s | Yes |
| **280/140** | 280 MHz | 140 MS/s | No |
| **360/90** | 360 MHz | 90 MS/s | No |

The sample rate shown is the highest one. A slower time per division uses a slower sample rate, as usual.

This manual calls each profile by its two numbers. Its entry in the list reads as the processor clock, then the capture
rate: the 280/140 profile is {{ says("CPU 280 MHz  ADC 140") }}, and the 200/100 profile is {{ says("CPU 200 MHz  ADC 100") }}. The Run mode row shows
the processor clock alone.{% if board.observed is defined and board.observed.performance_page is defined %} On one
ZT-706S, with the 280/140 profile chosen, the row read {{ says(board.observed.performance_page.run_mode) }}.{% endif +%}

### Change the profile

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Device", "Performance", "Run mode") }} and give {{ key("MENU") }} a short press to open the list.
3. Choose the profile, and give {{ key("MENU") }} a short press to keep it.
4. Press {{ key("F4") }} until you are back on the picture.

The change takes effect at once and does not need a restart. Changing the profile keeps your Interleave CH1 setting and restarts
the capture.

::: {.callout}
The USB data connection, for SCPI and {{ ref("computer/remote", "USB Remote") }} mode, works only in **200/100**. The other two profiles do not
allow it. How to connect is in {{ ref("computer/usb-modes", "USB modes") }}.
:::

::: {.callout .safety}
The 360/90 profile runs the processor beyond its rated clock. It is offered for experiments. Use it at your own
risk.
:::

If the instrument cannot confirm a start at 360/90, the next start uses 200/100 by itself and shows a message.

{% if board.id == "zt703s" %}
While the generator streams from its DAC, the highest sample rate of the oscilloscope is halved, in every profile.
See {{ ref("generator/background", "Keeping the output on") }}.
{% endif %}

### Interleave CH1

Interleave CH1 is a second way to get a faster sample rate on channel 1. It samples channel 1 with both converters in
turn, so the rate doubles. It works only when channel 1 is the only channel on. Choosing Interleave does not switch channel 2 off for you. The same row is also on the Analyze screen, under Acquisition.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Device", "Performance", "Interleave CH1") }} and give {{ key("MENU") }} a short press to open the list.
3. Choose the setting, and give {{ key("MENU") }} a short press to keep it. The choices are {{ says("Off") }},
   {{ says("On: CH1 alone") }} and the automatic setting.
4. Press {{ key("F4") }} until you are back on the picture.

The fastest rates with interleave are 200 MS/s in 200/100, 280 MS/s in 280/140, and 180 MS/s in 360/90.

{% if board.id == "zt706s" %}
On this model the automatic choice is {{ says("Auto: factory rules") }}, and it is the default. The firmware's rule is to
use interleave on channel 1 alone at 10 or 25 nanoseconds per division, in the 280 MHz profile. The maintainer has not
measured that rule on a ZT-706S.
{% endif %}

{% if board.id == "zt703s" %}
On this model the automatic choice is {{ says("Auto: CH1, 10/25 ns") }}. It uses interleave on channel 1 alone at 10
or 25 nanoseconds per division, in the 200 and 280 MHz profiles. The default is Off. Interleave on the ZT-703S is experimental.
The offset corrections for it are measured in {{ ref("calibration", "Calibration") }}.
{% endif %}

The row on the Performance page shows what is in force. It reads {{ says("On, active") }} or {{ says("Auto, active") }}, as you chose, when interleave runs. When
interleave waits for a condition, the row names the reason, such as {{ says("CH2 on") }}, {{ ref("scope-controls/roll", "Roll") }} or {{ says("run mode") }}. The
automatic setting waits during Roll.{% if board.id == "zt703s" %} On the ZT-703S it also waits while the generator
streams from its DAC.
{% endif %}


### When it goes wrong

- **The sample rate is lower than the table says.** A slower time per division uses a slower sample rate, as usual.
{% if board.id == "zt703s" %}  While the generator streams from its DAC, the rate is halved.
{% endif %}- **Interleave does not work.** It needs channel 2 off, and the row shows what it is waiting for.

::: {.callout .try}
Look at the Run mode row, then choose the entry {{ says("CPU 280 MHz  ADC 140") }} (the 280/140 profile). Look at the USB row in the
table: with that profile, the USB data connection does not work. Change back to 200/100 before you finish, so the connection keeps working.
:::
