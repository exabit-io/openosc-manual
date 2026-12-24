{#! sources: wiki:Oscilloscope; wiki:Controls; wiki:Settings-Menu; locales/en.json; src:src/application/instruments/analyze_keys.cpp (Position & reset) !#}
Zoom & Pan lets you look inside one picture that is already on the screen. You make the visible part of the
record smaller, so the wave fills the grid with more detail, and you move that window along the record to see
the part you want. The picture is not taken again: the instrument already has all of it.

**What it is for.** Looking closely at one part of a picture, such as a single edge of a square wave, without
changing the time per division for the whole capture.

**When would I use it.** A picture is stopped, the wave looks right, but you want to see one corner or one
glitch at the middle of the wave, or one of the waves you can barely see across the grid.

The record is the block of readings kept for one picture, explained in
{{ ref("scope-first/run-stop", "Freeze and look") }}. The grid shows a window of it. Zoom makes the window smaller,
and pan moves the window along the record.

### Open Zoom & Pan

1. If the top line reads {{ says("RUN") }}, {{ says("TRIG'D") }}, {{ says("AUTO") }} or {{ says("WAIT") }}, press {{ key("HOLD") }} once to stop the picture, so the record stays still. If it reads {{ says("STOP") }}, or {{ says("SINGLE") }} after a single capture, leave {{ key("HOLD") }} alone: a press runs the scope again, and the captured picture is released.
2. Hold {{ key("AUTO") }} for two seconds. This opens Zoom & Pan when the {{ says("AUTO key") }} setting is {{ says("Quick: tap setup") }}, which is
   the default. The setting is at {{ menu("Settings", "Keys & tips", "Scope shortcuts", "AUTO key") }}.
3. Read the card at the bottom right. Its title is {{ says("Back") }}. Under it, the card shows the word Zoom and
   the zoom factor, such as 1x for no zoom.

Under {{ says("Classic: hold setup") }}, holding {{ key("AUTO") }} starts {{ ref("scope-first/auto-setup", "Auto Setup") }} instead, and Zoom & Pan does not open that way.

::: {.callout}
The time per division the instrument captures with stays as you set it. Zoom changes only the view of the
picture you already have.
:::

### Zoom in and out

1. Press {{ key("↑") }} or {{ key("↓") }}. The visible window gets smaller or larger around its reference
   point. The wave grows or shrinks on the grid.
2. Watch the zoom factor on the card. A factor below 1x, such as 1/2x, shows more of the record than the
   time per division alone.
3. The screen also shows a line of text that names the factor and what the arrows do.

### Move along the record

1. Press {{ key("←") }} or {{ key("→") }}. The window moves along the record.
2. A short press moves the window by one division. Holding the key speeds it up: the step doubles every eight
   repeats, up to eight times the first step.
3. Which way the arrows move depends on the {{ says("Pan direction") }} setting at
   {{ menu("Settings", "Keys & tips", "Scope shortcuts", "Pan direction") }}. Its choices are {{ says("Move waveform") }} and {{ says("Move view") }}.

While the view is away from the trigger, the plot shows the delay label {{ says("D") }} with the time from the trigger. When the view is back at the trigger, the label goes away. Its setting is at {{ menu("Analyze", "Display", "Zoom & pan", "Delay label (D)") }}: {{ says("Off") }}, {{ says("Auto") }} (the default, shown only while the view is away from the trigger) or {{ says("Always on") }}.

### Leave Zoom & Pan

1. Press {{ key("F4") }} to go back to the control you used before. Your zoom and pan stay as they are.
2. Press {{ key("F1") }}, {{ key("F2") }} or {{ key("F3") }} to select another control. Press
   {{ key("MENU") }} to open the panel of the control you were using.
3. To reset the view, hold {{ key("F2") }}. What the hold does depends on the {{ says("F2 hold") }} setting, at
   {{ menu("Settings", "Keys & tips", "Scope shortcuts", "F2 hold") }}. The default, {{ says("Home view") }}, centres both
   channels and resets the zoom and the pan. {{ says("Reset zoom & pan") }} keeps where each channel's zero is.

The page {{ menu("Analyze", "Position & reset") }} holds the same resets as rows, for when you would rather read a name than hold a
key: {{ says("Reset pan") }}, {{ says("Center channels") }}, {{ says("Center trigger") }}, {{ says("Trigger 50%") }} and
{{ says("Reset zoom & pan") }}. That last row does more than its name says: it centres both channels too, unless
{{ says("F2 hold") }} is set to {{ says("Reset zoom & pan") }}.

The words `ZOOM all` mean the whole record is visible. When you zoom out and the record is not long
enough to fill the view, the picture shows the whole record.

### When it goes wrong

- **Zoom & Pan does not open.** It needs a captured picture on the Y-T view that is not rolling. Stopping
  the picture first keeps the record still while you look at it. In Roll, it does not open, and the note says {{ says("Zoom & Pan: not in Roll") }}. See
  {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.
- **The arrows stop at a limit.** The instrument has reached the largest or the smallest zoom. It shows
  {{ says("Maximum zoom") }} or {{ says("Minimum zoom") }}.
- **The zoom changes when you start the picture again.** While the picture is stopped, zoom and pan change the
  stopped record. When you press {{ key("HOLD") }} to run again, the view you had while running comes back.

::: {.callout .try}
Stop the picture with {{ key("HOLD") }}. Hold {{ key("AUTO") }} for two seconds, then press {{ key("↑") }} until
the factor on the card is about 4x. Press {{ key("→") }} several times, and watch the wave move across the grid.
Then hold {{ key("F2") }} to reset the view.
:::
