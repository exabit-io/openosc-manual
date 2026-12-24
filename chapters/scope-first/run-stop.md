{#! sources: wiki:Oscilloscope; wiki:Controls; wiki:Settings-Menu; src:src/ui/screens/scope_status.cpp; locales/en.json; screenshot scope-first-hold !#}
The oscilloscope keeps taking new pictures all the time, many times a second. Stopping it freezes one
picture so that you can look at it closely without the wave moving. Starting it again goes back to live
pictures. The key that does both is {{ key("HOLD") }}.

**What it is for.** Looking at one picture of a signal that is too fast to follow, or that changes too
quickly to read.

**When would I use it.** A wave is moving across the screen and you want to count its divisions. Or you
want to look at a glitch that is gone before you can read it.

{{ shot("scope-first-hold", "The oscilloscope stopped. The red STOP at the top left says the picture is frozen. The traces stay still.") }}

::: {.callout .jargon}
A **record** is one capture: the block of samples the instrument took in one go. The picture on the screen
is a record drawn as a wave. When you stop the instrument, you freeze one record.
:::

### Stop and start

1. Look at the word at the top left of the screen. While the instrument takes new pictures it shows a
   word such as {{ says("TRIG'D") }}.
2. Press {{ key("HOLD") }} once. The wave stops moving, and the word at the top left changes to
   {{ says("STOP") }}.
3. Count the divisions on the frozen wave, as you learned in
   {{ ref("scope-first/what-it-shows", "What the grid means") }}.
4. Press {{ key("HOLD") }} again. The word goes back to a running state, and the wave moves again.

Some words you may see while the instrument runs are {{ says("AUTO") }} when it draws pictures without a
trigger, and {{ says("ROLL") }} when it scrolls slow signals across the screen. The trigger is explained in
{{ ref("scope-trigger", "Trigger") }}.

### Change the scale of a frozen picture

While the picture is stopped, you can change the scale without losing it. If the F1 card is not lit, press
{{ key("F1") }} once to select the scale. Then {{ key("↑") }} or {{ key("↓") }} for volts per division and {{ key("←") }} or
{{ key("→") }} for time per division. The frozen record is drawn again at the new scale, with the same
samples. Use this to look more closely at a part of a stopped wave.

A record cannot be stretched past its own samples. When the frozen picture cannot follow the scale you chose, the title of the F1
card reads **Next** and that scale. The instrument uses it from the moment you press {{ key("HOLD") }} to run again.

A change of position made while the picture is stopped stays when you press {{ key("HOLD") }} to run again. That is true of the arrows on the {{ says("Position") }} card: up and down move a channel's zero, and left and right move the picture in time. Zoom & Pan is different: it looks around the stopped record, and RUN comes back to the view you had before it.

### Zoom in on a stopped picture

A stopped picture can be zoomed with {{ ref("scope-controls/zoom-pan", "Zoom & Pan") }}.

### When it goes wrong

- **The picture does not start moving again after you press {{ key("HOLD") }}.** Look at the word at the top
  left. If it still says {{ says("STOP") }}, the instrument is still stopped. Press {{ key("HOLD") }} once more.
- **The word {{ says("WAIT") }} appears and the wave does not change.** The instrument is waiting for a
  trigger that has not happened yet. The trigger is explained in {{ ref("scope-trigger", "Trigger") }}.
- **A glitch you want to see is gone.** Stop the picture quickly after it happens, or set the trigger so
  that the glitch starts each picture. The trigger chapter explains how.

::: {.callout .try}
Press {{ key("HOLD") }} to stop the picture. Count the divisions across one full wave. Then press
{{ key("HOLD") }} again to start the picture again.
:::
