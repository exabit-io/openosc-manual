{#! sources: wiki:Oscilloscope; docs/SCOPE_TRIGGERS.md; src:src/ui/editors/trigger_editor.cpp; src:src/ui/screens/scope_screen.cpp; locales/en.json !#}
The edge trigger fires on any crossing. The other types wait for a crossing that *also* has
something special about it, so you can pick one odd event out of thousands of normal ones. Skip this
section until you need it.

### How to choose a type

1. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once. Then press {{ key("MENU") }}.
2. Change {{ says("Type") }}. The panel shows only the rows that type needs.
3. Set the rows below, from the top down, and close the panel with {{ key("F4") }}.
4. Use Normal or Single mode if you want to see *only* matching events. Auto mode may still draw
   the screen without one. See {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}.

The Trigger card then names the type, and {{ key("↑") }} and {{ key("↓") }} on it move the level
that decides the trigger.

Time limits go from 1 ns to 1 s. {{ says("Less than") }} uses {{ says("Upper limit") }},
{{ says("More than") }} uses {{ says("Lower limit") }}, and {{ says("Between") }} and
{{ says("Outside") }} use both. A pulse exactly as long as a limit counts as neither shorter nor
longer.

### Pulse width

Fires on a complete pulse of a certain length. *Example:* a signal should have pulses 100 µs long,
and now and then you see something odd. Set {{ says("Polarity") }} to {{ says("Positive") }}, put
{{ says("Level") }} halfway up the pulse, choose {{ says("Time") }}: {{ says("Less than") }}, and set
{{ says("Upper limit") }} to 50 µs. Only short pulses are caught.

### Runt

A runt is a pulse that starts but never reaches full height. *Example:* a digital line whose pulses
should go all the way up. Set {{ says("Polarity") }} to {{ says("Positive") }}, put
{{ says("Low level") }} just above the bottom and {{ says("High level") }} just below the top of a
good pulse, and set {{ says("Time") }} to {{ says("Any") }}. A pulse that crosses the low level and
falls back without reaching the high level triggers.

### Rise/fall time

Fires on an edge that takes a certain time to travel between two voltages. *Example:* checking for
a sluggish edge. Set {{ says("Slope") }} to {{ says("Rise") }}, set {{ says("Low level") }} low on
the edge and {{ says("High level") }} high on it, then {{ says("Time") }}: {{ says("More than") }} and
a {{ says("Lower limit") }} a little longer than a good edge takes.

### Video

Fires on the timing marks (sync pulses) in a composite video signal, so a TV-style picture signal
holds still. *Example:* a composite output from an old camera. Set {{ says("Polarity") }} to
{{ says("Negative") }} for standard video, and put the level halfway between the tips of the sync
pulses and the blanking level just above them. Choose {{ says("Standard") }}: {{ says("PAL/SECAM") }}
or {{ says("NTSC") }}. Under {{ says("Sync on") }} pick {{ says("Any field") }},
{{ says("Field 1") }}, {{ says("Field 2") }}, {{ says("Any line") }} or {{ says("Line") }}, and with
{{ says("Line") }} the line number. Video needs a sample rate of at least 1 MS/s, and at fast time
settings the oscilloscope may lower the rate to fit the search into memory.

### Why a rare event can be missed

- The whole pulse or edge has to fit into the picture the oscilloscope saves. For long events, use a
  slower time per division.
- After it rejects a candidate, the oscilloscope is blind for a moment before it is ready again.
  A rare odd pulse among many normal ones is caught only when it happens inside a saved picture.
- Very short pulses can fall between two samples.

Every option of every type is described in the firmware's trigger guide,
`docs/SCOPE_TRIGGERS.md` in the OpenOSC repository.
