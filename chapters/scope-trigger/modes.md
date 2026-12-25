{#! sources: wiki:Oscilloscope; docs/SCOPE_TRIGGERS.md; release:v0.23.5; src:src/ui/screens/scope_status.cpp; src:src/ui/screens/scope_screen.cpp; src:src/application/instruments/editor_keys.cpp; src:src/application/data_actions.cpp; src:src/instrument/scope_capture.cpp !#}
The mode decides what the oscilloscope does when the trigger does *not* happen.

| Mode | If no trigger comes | Use it for |
|---|---|---|
| {{ says("Auto") }} | Draws a picture anyway | A signal that repeats, and looking around |
| {{ says("Normal") }} | Waits and keeps the last picture | Something that happens now and then |
| {{ says("Single") }} | Waits, takes one picture, then stops | Something that happens once |

Auto is the mode to start in: the screen is never empty. Normal and Single only show what the trigger
caught. Which crossing the trigger takes is in {{ ref("scope-trigger/edge#crossing", "Which crossing counts") }}.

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

At {{ constant("roll.from_ms_per_div") }} ms per division and slower, Auto mode normally switches to a scrolling display
called Roll, which has no trigger. Roll needs the scope running (the top line not {{ says("STOP") }}), {{ says("Rolling") }} set to {{ says("Auto") }}, the edge
trigger in Auto, and that timebase or slower. See {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}.

### Catch a one-off

Suppose you want to see what a signal does at the moment you connect it.

1. Connect the probe to the instrument's own test signal first, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off (then use a 1 kHz square
   wave from your generator, as in {{ ref("generator/what-for", "What a signal generator is for") }}), and set up the
   {{ ref("scope-trigger/edge", "edge trigger") }} so that the picture stands still. This puts the
   level in the right place.
2. Take the probe tip off the signal.
3. Press {{ key("F3") }} until the card shows {{ says("SNGL") }}. Read the top line: it reads {{ says("SGL WAIT") }}.
4. Read the top line before you make the event. If it reads {{ says("SGL WAIT") }}, the scope is armed: touch the probe tip
   to the signal again. If it reads {{ says("SINGLE") }} or {{ says("STOP") }}, the scope is stopped: press {{ key("HOLD") }} to arm it,
   and touch the tip to the signal only when the top line reads {{ says("SGL WAIT") }}. Then the badge changes to
   {{ says("SINGLE") }} and the picture of that moment stays on the screen.
5. To catch the next one, press {{ key("HOLD") }} to arm the scope, and make the event only when the top line reads
   {{ says("SGL WAIT") }}.

To go back to a repeating signal after a Single exercise, set {{ says("Type") }} to {{ says("Edge") }} and {{ says("Mode") }} to
{{ says("Auto") }} in the trigger panel. The top line reads {{ says("TRIG'D") }} when it runs and triggers, or {{ says("AUTO") }} when
it runs without a trigger. If it reads {{ says("STOP") }}, press {{ key("HOLD") }}.

If it fires before you touch anything, your level is too close to the voltage the loose probe reads.
Move the level further into your signal and try again.

::: {.callout}
After a finished Single, a change in the trigger panel, a move of the trigger level, or a change in the channel panel or
the vertical position arms the oscilloscope again ({{ says("SGL WAIT") }}), and the picture you had is released at that moment. Look at
it, measure it or save it first.
While the meter is on the screen the oscilloscope captures nothing, so an event made then is lost. {{ ref("computer/remote#parallel", "Parallel mode") }}, which only a program turns on, is the exception: both keep running, and the oscilloscope captures as its run and trigger state allow. The generator screen keeps the scope running
behind it. Back on the scope, a Single is as you left it. The {{ key("F3") }} mode step, the volts-per-division and time-per-division keys, and {{ says("Center trigger") }} leave it stopped.
:::

The {{ says("Trigger") }} panel and the {{ says("ANALYZE") }} panel ({{ key("F4") }}) both have {{ says("Rearm Single") }}, which waits for the next
single shot.

::: {.callout .try}
In Normal mode, move the level above the top of the test signal. The badge changes to
{{ says("WAIT") }} and the last picture stays, although the signal is still there. Bring the level
back down and it carries on.
:::

### When a mode surprises you

- **The screen looks frozen.** Read the badge. {{ says("WAIT") }} means nothing has triggered since
  the picture you see. {{ says("STOP") }} means you pressed {{ key("HOLD") }}.
- **The picture moves although the badge reads {{ says("WAIT") }}.** While the scope waits ({{ says("SGL WAIT") }} too), changing
  the time per division or moving sideways stretches or moves the old capture and its trigger marker at once. It holds no
  new detail until the next trigger. Roll is different: it has no trigger.
- **A slow signal in Normal mode** can show {{ says("WAIT") }} between triggers. That is correct: it
  is waiting.
- **You changed the mode while stopped.** The new mode applies when you press {{ key("HOLD") }} to
  run again; the held picture stays until then. The exception is a change in the trigger panel after a
  finished Single, which arms the oscilloscope at once.
