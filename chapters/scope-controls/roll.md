{#! sources: wiki:Oscilloscope; wiki:Controls; src:include/openosc/acquisition/timebases.hpp; src:include/openosc/acquisition/request.hpp; docs/SCOPE_TRIGGERS.md; locales/en.json !#}
Most of the time the instrument waits for a trigger, then draws the whole picture at once. When the time per
division is very slow, waiting for a trigger makes the screen wait for seconds, too. **Roll** mode works
differently. The picture scrolls from right to left, like a chart that is being written as the readings
arrive. You see each new reading appear at the right edge.

**What it is for.** Watching a slow change as it happens, such as a voltage that rises or falls over several
seconds.

**When would I use it.** The time per division is so long that a normal picture would sit still for a long time
before it updated. You want to see the change as it happens.

::: {.callout .jargon}
A **trigger** is the rule that picks the moment each picture is lined up on. The trigger is explained in
{{ ref("scope-trigger", "Trigger") }}. In Roll mode, with the trigger set to Auto, the picture does not wait
for one.
:::

Roll works when the scope runs (the top line does not read {{ says("STOP") }}), and four things are set together: the {{ says("Rolling") }} row in the ANALYZE panel is on {{ says("Auto") }}, the
trigger mode is {{ says("Auto") }}, the trigger type is {{ says("Edge") }}, and the scope is at {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower. A pulse-width, runt, rise/fall time or video trigger does not roll.

### Switch Roll on

1. Press {{ key("F4") }} to open the ANALYZE panel.
2. Choose {{ says("Acquisition") }}, and press {{ key("MENU") }}.
3. Look at the {{ says("Rolling") }} row. It is a switch. It reads {{ says("Auto") }} by default. If it reads {{ says("Off") }},
   press {{ key("MENU") }} once to switch it to Auto.
4. Press {{ key("F4") }} until you are back on the picture. One press returns you to the ANALYZE panel, not to the picture.
5. If the F1 card is not lit, press {{ key("F1") }} once to select the scale. Then press {{ key("→") }} until the scope is at {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower. Each press moves to the next time value.
6. Press {{ key("F3") }} to select the Trigger card, even if it already reads {{ says("CH1 AUTO") }}. If it does not read
   AUTO, keep pressing {{ key("F3") }} until it does.
7. With the Trigger card selected, press {{ key("MENU") }} to open the trigger panel. If the {{ says("Type") }} row reads
   {{ says("Edge") }}, leave it. If it reads anything else, choose {{ says("Edge") }}. Press {{ key("F4") }} to close the panel.
8. Check that the top line does not read {{ says("STOP") }}. If it does, press {{ key("HOLD") }}.

Now the picture scrolls. The newest part of the wave appears at the right edge of the grid, and the older part
moves to the left and leaves the screen. The word at the top left reads {{ says("ROLL") }} while the picture is
rolling.

To freeze a rolling picture, press {{ key("HOLD") }}. The word at the top left then reads STOP. Press
{{ key("HOLD") }} again to let it roll on.

### What Roll does not do

Roll has its own controls, so some of the usual ones are not there. The instrument tells you when you try one:

- Under {{ says("Quick: tap setup") }}, which is the default, holding {{ key("AUTO") }} gives the note {{ says("Zoom & Pan: not in Roll") }}. Under {{ says("Classic: hold setup") }}, holding {{ key("AUTO") }} starts {{ ref("scope-first/auto-setup", "Auto Setup") }} instead.
- Changing the pretrigger, as in {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}, gives the note
  {{ says("Pretrigger: not in Roll") }}.


### When it goes wrong

- **The picture does not scroll.** Check that the top line does not read {{ says("STOP") }}, and check the four settings: the {{ says("Rolling") }} row must read Auto, the trigger
  mode must read Auto, the trigger type must read {{ says("Edge") }}, and the scope must be at {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower.
- **The picture jumps back to a normal, still picture.** A time per division faster than {{ constant("roll.from_ms_per_div") }} milliseconds per division leaves Roll. Set it
  back to {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower.
- **A repeating wave is hard to read in Roll.** Roll is for slow changes. A repeating wave is easier to read with
  a trigger, as explained in {{ ref("scope-trigger", "Trigger") }}.

::: {.callout .try}
Before you turn Roll on, check the conditions above: the top line does not read STOP, Rolling reads Auto, the trigger mode and type are Auto and Edge, and the scope is at {{ constant("roll.from_ms_per_div") }} milliseconds per division or slower. Then, if the F1 card is not lit, press {{ key("F1") }} once. Then press {{ key("←") }} to make the time per
division faster, one step at a time. Watch the picture until it stops scrolling. Then press {{ key("→") }} to make it slow again.
:::
