{#! sources: wiki:Oscilloscope; wiki:Controls; wiki:Settings-Menu; src:src/acquisition/auto_setup.cpp; src:src/acquisition/auto_setup_vertical.cpp; src:src/application/instruments/auto_setup.cpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/scope/view_zoom.cpp; src:include/openosc/settings/scope_keys.hpp; docs/SCPI_DESKTOP.md; release:v0.23.6; release:v0.23.12; locales/en.json !#}
Auto Setup is the instrument's own guess at the settings. It looks at a signal it can see, then sets the
scale and the trigger so that a steady picture fills the screen. You do not need to know the signal
first. That makes it the quickest way to see something you have never looked at before.

**What it is for.** Getting a readable picture of an unknown signal in one step, instead of turning
the scale and the trigger by hand until the wave appears.

**When would I use it?** You have connected a probe to a circuit and the screen shows a jumble, a flat
line or nothing you can count. Press {{ key("AUTO") }}, a tap or a hold as the AUTO key setting says, and let the instrument try.

### Check the {{ says("AUTO key") }} setting

The {{ key("AUTO") }} key works in one of two ways, and the setting decides which one.

1. Hold {{ key("MENU") }} for about a second to open Settings.
2. Choose {{ menu("Settings", "Keys & tips", "Scope shortcuts", "AUTO key") }} and press {{ key("MENU") }} (a short press).
3. Read the list. It shows {{ says("Quick: tap setup") }} and {{ says("Classic: hold setup") }}, and marks
   the current choice with <. {{ says("Quick: tap setup") }} is the default.
4. Press {{ key("F4") }} to go back.

The steps below are for the default, {{ says("Quick: tap setup") }}. Under {{ says("Classic: hold setup") }} you hold the key instead of tapping it.

### Run Auto Setup

1. Switch to the oscilloscope screen with {{ key("MODE") }} if the multimeter is showing.
2. Tap {{ key("AUTO") }} once and let go.
3. Read the notice. While the instrument works, it reads {{ says("Auto setup...") }}.
4. Wait for the notice to read {{ says("Auto setup complete") }}.
5. Look at the picture. The wave should now fill much of the grid, and the trigger should hold it still.

Under {{ says("Classic: hold setup") }}, hold {{ key("AUTO") }} instead of tapping it. A progress bar fills over two seconds. Let go
of the key when it is full. Letting go early cancels the hold.

### What Auto Setup changes

It changes the settings the picture depends on, so you can see what it chose:

- **Volts per division.** It picks a scale so the signal fits within about three eighths of the grid's height above and below the middle:
  three divisions on the standard grid, and less on the {{ says("Square grid") }}. On {{ says("Keep 0 V") }} it instead fits the signal into the room your zero line leaves above and below it.
- **Time per division.** It picks the smallest time scale in the list that shows at least three waves of the
  signal across the whole grid.
- **The zero.** It depends on {{ ref("settings/keys-and-tips/scope-shortcuts/auto-offset", "AUTO vertical offset") }}. On
  {{ says("Auto") }}, the default, it sets each channel's zero afresh: in the middle of the grid, or away from the middle
  so that a signal riding on a steady voltage fits better. On {{ says("Keep 0 V") }}, each channel keeps its zero line
  where you placed it, and Auto Setup changes only the volts per division around that line.
- **The trigger.** It sets an edge trigger on the channel it found the signal on, and the mode is Auto. The level sits
  in the middle of the signal. The slope is kept: an edge trigger on the falling slope stays falling. A trigger of another
  kind, such as a pulse-width trigger, becomes an edge trigger with a rising slope.
- **The view.** A successful Auto Setup brings the view back to normal. The pan is reset, and the zoom is reset too,
  unless {{ ref("settings/keys-and-tips/scope-shortcuts/keep-scope-zoom", "Keep zoom") }} is on.

Read the scale on the first card at the bottom left, as shown in
{{ ref("scope-first/what-it-shows", "What the grid means") }}.

### When it does not work

Auto Setup gives a short notice when it cannot finish. The notices are these:

- {{ says("Auto: no signal") }}. It found nothing it could use. The input's own small hiss, which never repeats, does not
  count as a signal, so a probe that touches nothing can end here. Check the probe and the connection. If the probe is on a circuit, disconnect its supply first, as in {{ ref("bench/safe", "Stay safe while you build") }}. If the probe is on the
  generator's signal terminal and the output is off, the 1 kHz reference is the signal you should see, unless it is switched
  off or the oscilloscope is not in use: see {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}.
- {{ says("Auto: signal outside range") }}. The signal is outside the range the instrument can show.
- {{ says("Auto: no stable capture / timeout") }}. The instrument did not get a steady picture in time.
- {{ says("Auto needs factory calibration") }}. Auto Setup cannot run until the instrument has its factory
  calibration. The calibration is described in {{ ref("calibration", "Calibration") }}.
- {{ says("Auto: cannot apply acquisition") }}. The settings it found could not be applied.

After any of these, the instrument goes back to the settings it had before you pressed
{{ key("AUTO") }}, and you can change the scale by hand.

To stop Auto Setup while it is running, tap {{ key("AUTO") }} again, or press {{ key("F4") }} or {{ key("HOLD") }}. The notice reads
{{ says("Auto cancelled") }} and the previous settings come back. Changing the volts per division or the
time per division by hand also cancels it.

::: {.callout .try}
Press {{ key("AUTO") }} the way the AUTO key setting says (a tap on Quick, a two-second hold on Classic: see
{{ ref("scope-first/auto-setup", "Check the AUTO key setting") }}). Wait until the run has finished, and write down the two
numbers on the first card. If the F1 card is not lit, press {{ key("F1") }} once. Then change the volts per division with
{{ key("↑") }} or {{ key("↓") }}: that cancels a run still in progress, so the comparison needs a fresh run. Run Auto Setup
again the same way (a tap on Quick, a two-second hold on Classic). Do the numbers come back to the same values? Try it on a steady signal, then on a flat line, and compare.
:::
