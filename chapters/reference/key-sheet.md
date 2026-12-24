{#! sources: wiki:Controls; src:include/openosc/input/gestures.hpp; src:src/application/controller.cpp; src:src/ui/settings/catalog.cpp; src:src/ui/editors/property_navigator.cpp; src:include/openosc/input/scope_scale_repeat.hpp; src:src/application/instruments/recorder.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/settings/key_guide.cpp; release:v0.23.9 !#}
One page: the keys of the {{ board.label }}, what each does when you press it, and what it does when you
hold it. The keys are the same on both models. The label above F1 to F4 on the screen always says what
those four keys do right now.

| Key | Short press | Hold |
| --- | --- | --- |
| {{ key("MODE") }} | Switches between the oscilloscope and the multimeter. From the generator, returns to the oscilloscope. Closes an open panel. | Opens the generator from the oscilloscope or the multimeter. From the generator, opens the multimeter. |
| {{ key("MENU") }} | Opens the panel of the current screen. In a panel or a menu, takes the selected row. | From the oscilloscope, the multimeter or the generator: opens Settings, after about 1 second. In USB Remote, the first hold leaves Remote. |
| {{ key("HOLD") }} | Oscilloscope: run or stop. Multimeter: hold the reading. Generator: output on or off (off can still leave the 1 kHz reference on the terminal). | Takes a screenshot of the screen, after about 1 second. |
| {{ key("HOLD") }} and {{ key("MODE") }} together | Oscilloscope or multimeter: opens the Recorder. | |
| {{ key("AUTO") }} | Oscilloscope, Quick mode: Auto Setup, or cancel it. Classic mode: reset the pan, or cancel. Multimeter: manual range, then the next range. | Held 2 seconds: Quick mode opens Zoom & Pan, Classic mode starts Auto Setup. Multimeter: auto range. |
| {{ key("REL") }} and {{ key("POWER") }} | Oscilloscope: next readings, the measurements page. Multimeter: relative measurement on or off. While a session or CSV log records, it stops the log and finishes the files. | Hold the red key to switch the instrument off. The bar {{ says("Hold to power off") }} appears after half a second. The hold time is 1, 1.5 or 2 seconds. Let go before the bar appears and the key does its short-press job. Let go after it appears and nothing happens. |
| {{ key("F1") }} to {{ key("F4") }} | Each screen gives them their own job. The label above each key shows it. | On the oscilloscope, each hold does the choice you set under {{ menu("Settings", "Keys & tips", "Scope shortcuts") }}. The defaults are F1 Probe / MATH, F2 Home view, F3 Pretrigger + Level 50% and F4 Cursor settings. On other screens it depends on the screen. |
| Arrows: {{ key("←") }} {{ key("→") }} {{ key("↑") }} {{ key("↓") }} | Change the selected value. In menus, move between rows. | Repeat: after 0.4 seconds the arrow repeats every 0.08 seconds. On the Scale card, about twice a second. |

**Waveform screen.** {{ key("F1") }} selects Scale, and {{ key("F2") }} selects Position; press it again for the next trace.
{{ key("F3") }}: the first press selects the Trigger card, and each further press steps Auto, Normal and Single.
{{ key("F4") }}: with cursors on, the next cursor line or pair; in Zoom & Pan, Back; otherwise it opens Analyze.
{{ key("MENU") }} opens the menu of the card in front: Channel (or MATH), Trigger, or Analyze at Cursors.

**Bottom bar while a menu's first page is open.**

| Menu | F1 | F2 | F3 | F4 |
| --- | --- | --- | --- | --- |
| Channel | Measure | Probe (its list of ratios) | Settings | Back |
| Trigger | Measure | Level 50% | Settings | Back |
| Analyze | Measure | Cursors | Settings | Back |
| Measurement (meter) | Log (opens Logging) | Digits (its list) | Settings | Back |
| Settings, first level | previous page | next page | language | Back |

{{ key("F3") }} Settings, then Back, returns to the menu and row it came from. On deeper Settings pages, F1 and F2 page
only when the list is longer than one page.

**In every list.** {{ key("↑") }} and {{ key("↓") }} move and wrap round. {{ key("MENU") }} opens a list of choices, a number or a
page, or runs an action. {{ key("→") }} opens a page or takes the next choice. In an open list of choices, {{ key("↑") }} and
{{ key("↓") }} move, {{ key("MENU") }} accepts, {{ key("F4") }} cancels, and "<" marks the value in force. {{ key("F4") }} goes back one
level, and {{ key("←") }} does too, unless {{ menu("Settings", "Keys & tips", "Left key in menus") }} says {{ says("Step") }}; then
{{ key("←") }} moves to the previous choice instead.

**While you edit a number.** {{ key("←") }} and {{ key("→") }} change it finely, and {{ key("↑") }} and {{ key("↓") }} coarsely.
{{ key("MENU") }} keeps the new value. {{ key("F4") }} puts back the value you had before you started.

**On the multimeter's trend.** {{ key("↑") }} and {{ key("↓") }} lengthen and shorten the window, {{ key("←") }} goes back in time,
and {{ key("→") }} returns to now. Only then does {{ key("→") }} change the face. While HOLD is on, the function keys say that
HOLD must be released first.
