{#! sources: wiki:Oscilloscope; docs/SCOPE_TRIGGERS.md; release:v0.23.5; src:src/ui/screens/scope_status.cpp; src:src/ui/screens/scope_screen.cpp; src:src/application/instruments/editor_keys.cpp; src:src/application/data_actions.cpp; src:src/instrument/scope_capture.cpp !#}
The mode decides what the oscilloscope does when the trigger does *not* happen.

| Mode | If no trigger comes | Use it for |
|---|---|---|
| {{ says("Auto") }} | Draws a picture anyway | A signal that repeats, and looking around |
| {{ says("Normal") }} | Waits and keeps the last picture | Something that happens now and then |
| {{ says("Single") }} | Waits, takes one picture, then stops | Something that happens once |

Auto is the mode to start in: the screen is never empty. Normal and Single only show what the trigger
caught. Which crossing the trigger takes is in {{ ref("scope-trigger/edge", "Which crossing counts") }}.

### Change the mode

1. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once. The card lights up.
2. Press {{ key("F3") }} again. Each short press moves to the next mode: Auto, Normal, Single, then
   Auto again. The card shows {{ says("AUTO") }}, {{ says("NORM") }} or {{ says("SNGL") }} after the
   channel.

You can also set {{ says("Mode") }} in the trigger panel: with the card lit, press {{ key("MENU") }}.

### What the badge tells you

The badge at the top left shows what is happening right now.

| Badge | Meaning |
|---|---|
| {{ says("TRIG'D") }} | The trigger is happening |
| {{ says("AUTO") }} | Auto mode, no trigger: the picture is drawn anyway |
| {{ says("WAIT") }} | Normal mode, waiting for the trigger |
| {{ says("SGL WAIT") }} | Single mode, waiting for its one trigger |
| {{ says("SINGLE") }} | Single caught it and stopped |

At 200 ms per division and slower, Auto mode normally switches to a scrolling display
called Roll, which has no trigger. See {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.

### Catch a one-off

Suppose you want to see what a signal does at the moment you connect it.

1. Connect the probe to the instrument's own test signal first, unless {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is switched off (then use a 1 kHz square
   wave from your generator, as in {{ ref("generator/what-for", "What a signal generator is for") }}), and set up the
   {{ ref("scope-trigger/edge", "edge trigger") }} so that the picture stands still. This puts the
   level in the right place.
2. Take the probe tip off the signal.
3. Press {{ key("F3") }} until the card shows {{ says("SNGL") }}. The badge reads
   {{ says("SGL WAIT") }}.
4. Touch the probe tip to the signal again. The badge changes to {{ says("SINGLE") }} and the
   picture of that moment stays on the screen.
5. To catch the next one, press {{ key("HOLD") }}. The oscilloscope waits again.

If it fires before you touch anything, your level is too close to the voltage the loose probe reads.
Move the level further into your signal and try again.

::: {.callout}
After a Single capture, moving the trigger level, or changing a setting in the trigger or channel
panel, arms the oscilloscope again, and the next trigger replaces your picture. Look at it, measure it
or save it first.
:::

The {{ says("ANALYZE") }} panel ({{ key("F4") }}) also has {{ says("Rearm Single") }}, which waits for the next
single shot.

::: {.callout .try}
In Normal mode, move the level above the top of the test signal. The badge changes to
{{ says("WAIT") }} and the last picture stays, although the signal is still there. Bring the level
back down and it carries on.
:::

### When a mode surprises you

- **The screen looks frozen.** Read the badge. {{ says("WAIT") }} means nothing has triggered since
  the picture you see. {{ says("STOP") }} means you pressed {{ key("HOLD") }}.
- **A slow signal in Normal mode** can show {{ says("WAIT") }} between triggers. That is correct: it
  is waiting.
- **You changed the mode while stopped.** The new mode applies when you press {{ key("HOLD") }} to
  run again; the held picture stays until then. The exception is a change in the trigger panel after a
  finished Single, which arms the oscilloscope at once.
