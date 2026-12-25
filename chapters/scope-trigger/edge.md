{#! sources: wiki:Oscilloscope; wiki:Controls; docs/SCOPE_TRIGGERS.md; release:v0.23.5; src:src/acquisition/trigger_record.cpp; src:src/acquisition/trigger_search.cpp; src:src/ui/editors/trigger_editor.cpp; src:src/ui/screens/scope_status.cpp; src:src/ui/scope/markers.cpp; src:src/application/instruments/scope_keys.cpp; locales/en.json; screenshots trig-edge-just-right, trig-panel !#}
The **edge trigger** is the one you will use nearly all the time. It lines the picture up where the
signal passes one voltage going one way. Use it for any repeating signal: a test square wave, a
sensor output, a clock line on a circuit board.

You set three things: which channel to watch (**source**), which direction counts (**edge**), and at
which voltage (**level**).

### Set up an edge trigger

You need a repeating signal on channel 1. The instrument's own test signal is ideal. While the oscilloscope is in use and the generator output is off, the instrument
puts a 1 kHz square on the generator's signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. Then set a 1 kHz square wave on your generator, as in
{{ ref("generator/what-for", "What a signal generator is for") }}.

1. Press {{ key("F3") }} once. The {{ says("Trigger") }} card at the bottom of the screen lights up
   and shows the source and mode, for example {{ says("CH1 AUTO") }}. If it was already lit, do not
   press {{ key("F3") }}: on a lit card each press changes the mode.
2. Press {{ key("MENU") }}. The {{ says("TRIGGER") }} panel opens: it is pictured after step 7.

3. Check that {{ says("Type") }} says {{ says("Edge") }}. If it does not, choose the row with
   {{ key("↑") }} or {{ key("↓") }}, press {{ key("MENU") }}, pick {{ says("Edge") }} and press
   {{ key("MENU") }} again.
4. Set {{ says("Source") }} the same way to {{ says("CH1") }}, the channel your signal is on.
5. Set {{ says("Edge") }} to {{ says("Rising") }} (the signal going up) or {{ says("Falling") }}
   (going down).
6. Press {{ key("F4") }} to close the panel.
7. Press {{ key("↑") }} or {{ key("↓") }} to move the level. Watch the small triangle at the right
   edge move, and stop where it is about halfway up your wave. Holding the key moves it faster.

{{ shot("trig-panel", "The trigger panel. More at the bottom means there is a second page.") }}

The badge at the top left reads {{ says("TRIG'D") }} and the picture stands still.

{{ shot("trig-edge-just-right", "A level inside the wave: the picture stands still and the badge reads TRIG'D.") }}

The small triangle at the top edge of the grid marks the moment of the trigger. This simulator picture has it at
the left edge. On your instrument it starts a quarter of the way across, and you can move it: see
{{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}.

::: {.callout .tip}
By default, holding {{ key("F3") }} sets the level to the middle of the signal in one go. It also moves the
trigger point to the middle of the screen. The signal has to be captured first.
:::

### Which crossing counts

{{ place("crossing") }}In Normal and Single, the trigger takes the first crossing of the level after the trigger has armed. With
{{ says("Noise reject") }} on, the signal must first move away from the level. In Auto, it takes the crossing
nearest the trigger point instead, so the picture lines up with the trigger point.

### Too high, too low, just right

The level has to be a voltage that your signal actually passes through.

**Too high.** The triangle sits above the top of the wave. The signal never gets there, so there is
no trigger. In Auto mode the oscilloscope draws anyway: the badge reads {{ says("AUTO") }} and the
picture slides or flickers. In Normal mode the badge reads {{ says("WAIT") }} and the last picture
stays on the screen. It still follows the time per division and sideways moves, without new detail.

**Too low.** The triangle sits below the bottom of the wave. The same thing happens, for the same
reason.

**Just right.** The triangle is inside the wave. The badge reads {{ says("TRIG'D") }} and the
picture holds still, as in the figure above.

See {{ ref("scope-trigger/modes", "Auto, Normal and Single") }} for the modes.

::: {.callout .try}
With the test signal on screen, press {{ key("↑") }} until the triangle is above the wave. Watch the
badge change to {{ says("AUTO") }} and the picture start to move. Press {{ key("↓") }} until it
stands still again.
:::

### If the picture still moves

- **The wrong source.** The source must be the channel that carries the signal.
- **A very small wave.** The oscilloscope has {{ says("Noise reject") }}, on by default, in the
  trigger panel. It ignores wiggles that only just cross the level, so a tiny wave may never count.
  Make the wave taller first with {{ ref("scope-controls/vertical", "Volts per division") }}.
- **The level at the end of its travel.** The level can only be set to voltages on the grid. At the
  end, a small warning triangle appears beside the marker, and the panel shows {{ says("(max)") }} or
  {{ says("(min)") }} after the level.

The level keeps its voltage when you change volts per division or move the trace. If that voltage
no longer fits on the grid, the marker waits at the edge and returns when there is room again.
