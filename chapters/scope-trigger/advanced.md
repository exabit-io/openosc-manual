{#! sources: src:src/ui/editors/acquisition_editor.cpp; wiki:Oscilloscope; docs/SCOPE_TRIGGERS.md; release:v0.23.6; src:src/acquisition/trigger_qualifier.cpp; src:src/ui/editors/trigger_editor.cpp; src:src/ui/screens/scope_screen.cpp; locales/en.json !#}
The edge trigger fires on any crossing. The other types wait for a crossing that *also* has
something special about it, so you can pick one odd event out of thousands of normal ones. Skip this
section until you need it.

### How to choose a type

1. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once. Then press {{ key("MENU") }}.
2. Change {{ says("Type") }}. The panel shows the rows that type needs. For pulse width, runt and rise/fall, the {{ says("Timing") }} row opens a page with {{ says("Time") }}, {{ says("Lower limit") }} and {{ says("Upper limit") }}: press {{ key("MENU") }} on it. The video type has its own {{ says("Video") }} row.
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

Fires on a pulse of a certain length. *Example:* a signal should have pulses 100 µs long,
and now and then you see something odd. Use channel 1 in {{ says("Normal") }} mode, with the time per division at 20 µs, so
the ten divisions cover 200 µs. Set the pretrigger to 60 %, so that 120 µs of the picture comes before the trigger and
the whole of a 100 µs pulse fits before it. Set {{ says("Polarity") }} to {{ says("Positive") }}, put
{{ says("Level") }} halfway up the pulse, choose {{ says("Time") }}: {{ says("Less than") }}, and set
{{ says("Upper limit") }} to 50 µs. The trigger fires when a short pulse ends, and only short pulses are caught. Normal
arms again after each capture, so you need not press a key to catch the next one.

With {{ says("More than") }} (the trigger guide calls it Greater), a pulse that began before the saved picture can still trigger the oscilloscope, at its
trailing edge, when the part of it that was saved is longer than the lower limit.

{{ place("idle-high-bus") }}A bus that idles high is the example. Set {{ says("Polarity") }} to {{ says("Positive") }}, {{ says("Time") }} to
{{ says("More than") }}, and the lower limit longer than every gap inside an exchange but shorter than the pause between
exchanges. In {{ says("Normal") }} mode the trigger then fires on the first falling edge of the next exchange. The pretrigger must
be long enough to show that the limit is passed.

### Runt

A runt is a pulse that starts but never reaches full height. *Example:* a digital line whose pulses
should go all the way up. Use channel 1 in {{ says("Normal") }} mode, with at least two pulses on the screen. Set {{ says("Polarity") }} to {{ says("Positive") }}, put
{{ says("Low level") }} just above the bottom and {{ says("High level") }} just below the top of a
good pulse, and set {{ says("Time") }} to {{ says("Any") }}. A pulse that crosses the low level and
falls back without reaching the high level triggers.

### Rise/fall time

Fires on an edge that takes a certain time to travel between two voltages. *Example:* checking for
a sluggish edge. Use channel 1 in {{ says("Normal") }} mode, with the edge in the middle of the picture. Set {{ says("Slope") }} to {{ says("Rise") }}, set {{ says("Low level") }} low on
the edge and {{ says("High level") }} high on it, then {{ says("Time") }}: {{ says("More than") }} and
a {{ says("Lower limit") }} a little longer than a good edge takes.

### Video

Fires on the timing marks (sync pulses) in a composite video signal, so a TV-style picture signal
holds still. *Example:* a composite output from an old camera. Set {{ says("Polarity") }} to
{{ says("Negative") }} for standard video, and put the level halfway between the tips of the sync
pulses and the blanking level just above them. On its page, choose {{ says("Standard") }}: {{ says("PAL/SECAM") }}
or {{ says("NTSC") }}. Under {{ says("Sync on") }} pick {{ says("Any field") }},
{{ says("Field 1") }}, {{ says("Field 2") }}, {{ says("Any line") }} or {{ says("Line") }}, and with
{{ says("Line") }} the line number. Video needs a sample rate of at least 1 MS/s, and at fast time
settings the oscilloscope may lower the rate to fit the search into memory.

### Time limits and the sample rate

The time limits run from 1 ns to 1 s, but the oscilloscope counts whole samples, not nanoseconds. A sample is one
reading, and the sample period is one over the sample rate. Without interleave the rate is at most 100 MS/s in the 200/100
profile, so a sample is at least 10 ns long. With {{ says("Interleave CH1") }} the rate is at most 280 MS/s in the 280/140 profile, so a
sample is at least about 3.57 ns long. A limit of 1 ns is finer than one sample at 100 MS/s: a pulse that covers one sample passes it, and a pulse
that falls between two samples can be missed.

To read the rate, open the Acquisition panel. Its {{ says("Sample rate") }} row gives the rate in S/s for the current time
per division. A ~ before the value means the timing is not yet verified.

### Why a rare event can be missed

- The whole pulse or edge usually has to fit into the picture the oscilloscope saves, except for the
  {{ says("More than") }} case above. For long events, use a slower time per division.
- After it rejects a candidate, the oscilloscope is blind for a moment before it is ready again.
  A rare odd pulse among many normal ones is caught only when it happens inside a saved picture.
- A pulse shorter than one sample can fall between two samples and be missed. At 100 MS/s that is any pulse under 10 ns.

Every option of every type is described in the firmware's trigger guide,
`docs/SCOPE_TRIGGERS.md` in the OpenOSC repository.
