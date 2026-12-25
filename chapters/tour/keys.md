{#! sources: wiki:Controls; zoyi:Panel Function Keys (PDF p. 11); src:include/openosc/platform/input.hpp; src:include/openosc/input/gestures.hpp; src:src/application/settings_actions.cpp; src:src/application/instruments/meter_keys.cpp; src:src/application/instruments/meter_qc.cpp; src:src/application/instruments/recorder.cpp; src:src/ui/settings/key_guide.cpp; src:include/openosc/input/scope_scale_repeat.hpp; docs/RECORDER.md; release:v0.24.4 !#}
The {{ board.label }} has nine keys and four arrow keys. Both models have the same keys. Most keys do
more than one thing, so this page lists them all. Other pages point back here.

{% if board.front_panel is defined %}{{ place("front") }}{{ front("Our own drawing of the front of the ZT-706S, made from photographs of one instrument, not the manufacturer's picture. The words on the case map to this manual's names: AUTO RANGE is AUTO, HOLD SAVE is HOLD, and the red key marked REL is REL, which is also POWER.") }}{% endif +%}

The case prints two of the names in full: **HOLD / SAVE** and **AUTO / RANGE**. The red key marked
**{{ ref("dmm-tools/relative", "REL") }}** is also the power key. This manual uses the short names:
{{ key("HOLD") }}, {{ key("AUTO") }}, {{ key("REL") }} and {{ key("POWER") }}.

| Key | Short press | Hold |
| --- | --- | --- |
| {{ key("MODE") }} | Switches between the oscilloscope and the multimeter. From the generator, returns to the oscilloscope. Closes an open panel. | Hold for 1 s to open the generator from the oscilloscope or the multimeter. From the generator, opens the multimeter. |
| {{ key("MENU") }} | Opens the panel of the current screen. Inside a panel or menu, takes the selected row. | Hold for 1 s to open Settings. |
| {{ key("HOLD") }} | Oscilloscope: starts or stops the trace (Run/Stop). Multimeter: holds the reading. Generator: turns the output on or off. | Hold for 1 s to save a screenshot of the screen. |
| {{ key("AUTO") }} | Oscilloscope: {{ ref("scope-first/auto-setup", "Auto Setup") }}, or cancels it (the Quick setting, the default). With the Classic setting, resets the pan. Multimeter: turns on manual range, then steps to the next range with each press. | Oscilloscope: hold for 2 s to open {{ ref("scope-controls/zoom-pan", "Zoom & Pan") }} (the Quick setting) or to start Auto Setup (the Classic setting). Multimeter: hold for 2 s to return to automatic range. You choose between the two in {{ ref("settings/keys-and-tips/scope-shortcuts/auto-key", "the AUTO key row of Settings") }}. |
| {{ key("REL") }} / {{ key("POWER") }} | Oscilloscope: changes the measurements page. Multimeter: {{ ref("dmm-tools/relative", "relative measurement") }}, {{ key("REL") }}. | Hold to switch the instrument off. See below. |
| {{ key("F1") }} to {{ key("F4") }} | Depends on the screen. See below. | Depends on the screen. See below. |
| {{ key("←") }} {{ key("→") }} {{ key("↑") }} {{ key("↓") }} | Change the selected value. In menus, move between rows. | Repeat. See below. |

**Two keys together.** On the oscilloscope or the multimeter, press {{ key("HOLD") }} and {{ key("MODE") }} together to open
the {{ ref("recorder", "Recorder") }}. Either key may go down first. On the oscilloscope one key can open it too, if you set the hold
of {{ key("F1") }} to {{ key("F4") }} to {{ says("Recorder") }}. Inside the Recorder, holding {{ key("F3") }} starts a
recording, a tap on {{ key("F3") }} stops it, and a tap on {{ key("HOLD") }} freezes the graph.

### The red key: REL and power

A short press on the red key is {{ key("REL") }} in the multimeter. On the oscilloscope it changes
the measurements page. While the multimeter is writing a logging file or a session, a short press stops it and finishes
its files.

To switch off, hold the key. After half a second the screen shows {{ says("Hold to power off") }}
with a bar that fills. Keep holding until the bar is full, and the instrument switches off and saves
its settings. The time is set in {{ menu("Settings", "Device", "Power", "Power-off hold") }}: 1 s,
1.5 s or 2 s, and 2 s is the default. Let go before the bar is full and the instrument stays on.

::: {.callout .jargon}
{{ key("REL") }} is short for *relative*. The reading on the screen becomes the zero point, and the multimeter then
shows how each new reading differs from it. Press {{ key("REL") }} again to clear it.
:::

### The four keys under the screen

{{ key("F1") }} to {{ key("F4") }} are the four keys under the screen. What they do changes from
screen to screen. The label above each key always says what that key does **right now**. If a page
tells you to press {{ key("F2") }}, look at the label above {{ key("F2") }} on your screen first.

Holding a function key often does a second thing. On the oscilloscope, for example, holding
{{ key("F2") }} resets the view. The oscilloscope chapter explains each one when you reach it:
{{ ref("scope-first", "Your first waveform") }}. On the multimeter, holding the key of the function in use for one second
starts a {{ ref("dmm-tools/qc-check", "QC check") }}, in the functions that have one, and opens its settings. When you have
closed those with {{ key("F4") }}, the same hold, or a tap on any of the four, ends the check. To see what each key does when it is tapped and held, on the screen
Settings was opened from, open {{ menu("Settings", "Keys & tips", "Key guide") }}.

While a menu is open, the same labels are the quickest way about. On the first page of each menu they are:

| Menu | F1 | F2 | F3 | F4 |
| --- | --- | --- | --- | --- |
| Channel | {{ says("Measure") }} | Probe, its list of ratios | Settings | Back |
| Trigger | {{ says("Measure") }} | {{ says("Level 50%") }} | Settings | Back |
| Analyze | {{ says("Measure") }} | Cursors | Settings | Back |
| Measurement, on the multimeter | {{ says("Log") }}, the page Logging | {{ says("Digits") }}, their size | Settings | Back |
| Settings | {{ says("Prev page") }} | {{ says("Next page") }} | the list of languages | Back |

If you go to Settings with {{ key("F3") }}, {{ key("F4") }} brings you back to the row you came from.

### Short press and hold

A **short press** is a quick tap. A **hold** is pressing a key and keeping it down until the time in
the table has passed. A hold does its own action. It does not also give the short press.

A key that is held down when the instrument starts must be let go before the instrument will use it.

### The arrow keys

The four arrow keys change the selected value, such as a voltage per division or a frequency. In a
menu they move from one row to the next. Hold an arrow key and it repeats: first after 0.4 seconds, then
every 0.08 seconds. On the Scale card, under F1, a held arrow repeats about twice a second instead. Each tap still
takes one step at once.

::: {.callout .try}
Press {{ key("MODE") }}. The screen changes from the oscilloscope to the multimeter, or back. Press
{{ key("MODE") }} again to return. Nothing is changed by doing this.
:::

::: {.callout .try}
Hold {{ key("MENU") }} for about a second. Settings opens. Press {{ key("F4") }} to close it. Nothing
is changed by doing this either.
:::
