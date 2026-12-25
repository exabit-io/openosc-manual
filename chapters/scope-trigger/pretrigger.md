{#! sources: wiki:Oscilloscope; wiki:Settings-Menu; docs/SCOPE_TRIGGERS.md; release:v0.23.4; src:src/ui/scope/markers.cpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/editors/trigger_editor.cpp; src:src/ui/scope/viewport.cpp; src:src/settings/instrument_preferences.cpp; locales/en.json !#}
Often the interesting part is what happened **just before** something: what led up to a glitch, or
what a signal did before a button was pressed. The oscilloscope can show you that.

It records all the time into its memory, throwing away the oldest samples as new ones arrive. When
the trigger happens, the recent past is still there. The **pretrigger** setting says how much of the
saved picture comes from before the trigger and how much from after. The **trigger** is the event the oscilloscope
finds in the signal; the pretrigger setting places that event in the saved picture.

::: {.callout .jargon}
**Pretrigger**: the share of the picture recorded before the trigger, from 0 % to 100 %.
:::

The small triangle at the top edge of the grid marks the moment of the trigger. A dashed guide runs down from it through the picture. By default, {{ menu("Analyze", "Display", "Grid", "Trigger lines") }} is {{ says("Always on") }}; {{ says("F3 only") }} draws the guide only while {{ key("F3") }} is selected. Everything to its left happened
before, everything to its right after. A new instrument starts at 25 %, so the triangle sits a
quarter of the way across. For example, at 200 µs per division the ten divisions cover 2 ms: you
see 0.5 ms before the trigger and 1.5 ms after it.

### Move the trigger point

1. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once.
2. Press {{ key("→") }} to record more *before* the trigger. The triangle moves right and a message
   shows {{ says("Pretrigger") }} followed by the new percentage.
3. Press {{ key("←") }} for more *after* the trigger.

A short press changes the value by 1 %; holding the key changes it by 5 % at a time. While the oscilloscope runs, the
triangle moves with every step, also while you hold the key, without waiting for a new capture. At the ends, the
message reads {{ says("Pretrigger at 0%") }} or {{ says("Pretrigger at 100%") }}.

You can also set it in the trigger panel. With the card lit, press {{ key("MENU") }} and go down to
{{ says("Pretrigger") }}, right after {{ says(row_after("panel/scope/trigger/trigger-pretrigger")) }}. Choose {{ says("Center trigger") }} there to put the
trigger point in the middle of the screen, at 50 %. The message {{ says("Trigger centered") }}
confirms it. In the menu, the {{ says("Pretrigger") }} row steps by 2.5 % at a time.

::: {.callout .tip}
By default, holding {{ key("F3") }} sets the pretrigger to 50 % and the level to the middle of the signal at
once.
:::

### When it does not do what you expect

- **The picture is stopped.** After {{ key("HOLD") }} or a finished Single capture, {{ key("←") }},
  {{ key("→") }} and {{ says("Center trigger") }} set up the next capture. The picture on screen does
  not change, and the arrow keys' message ends in "for RUN". But after a finished Single,
  changing {{ says("Pretrigger") }} as a number in the trigger panel arms the oscilloscope again, and
  the next trigger replaces your picture. Save it first.
- **The display is rolling.** {{ ref("scope-controls/roll", "Roll") }} has no trigger point to move. Roll needs the scope running (the top line not {{ says("STOP") }}),
  {{ says("Rolling") }} set to {{ says("Auto") }}, the edge trigger in {{ says("Auto") }}, and a timebase of {{ constant("roll.from_ms_per_div") }} ms per division or
  slower. The message reads {{ says("Pretrigger: not in Roll") }}.
- **The triangle is not where you expect.** If you have moved or zoomed the picture sideways, the
  trigger point moves with it, and it can be off the edge of the screen. Hold {{ key("F2") }} to
  reset the view.

::: {.callout .try}
With the test signal on screen, press {{ key("→") }} on the Trigger card until the triangle is near
the middle. Press {{ key("F3") }} until the card says {{ says("SNGL") }}. The oscilloscope takes one
picture and stops: part of it was recorded before the moment of the trigger.
:::
