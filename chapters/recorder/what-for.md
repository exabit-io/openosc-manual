{#! sources: docs/RECORDER.md; docs/DMM_SESSION_LOGGING.md; src:src/application/instruments/recorder.cpp !#}
**What it is for.** Following one measurement over a long time: a battery voltage that falls over an hour, a temperature
that drifts, a signal that comes and goes. The Recorder draws the whole recording on the screen, and keeps it in a file.

**When would I use it.** You want to know what a value did while you were doing something else, and you want a picture of
it, not only a number. The instrument has other ways to keep an eye on a value, and they answer different questions:

- The oscilloscope's {{ ref("scope-controls/roll", "Roll mode") }} shows a slow signal as it moves across the screen. It
  does not save a file.
- The multimeter's {{ ref("dmm-tools/logging", "logging") }} writes readings to files in the background, as a table of numbers.
  Use it when you want every reading, and the numbers, in a spreadsheet.

The Recorder follows one source at a time: one channel of the oscilloscope, or the multimeter's current function. It shows
one measurement of that source, such as its peak-to-peak voltage, its frequency or its average.

::: {.callout .jargon}
A **recording** is what the Recorder keeps while it runs, from the moment you start it until you stop it. The **preview**
is the live picture before you start. It is kept in memory and is not a file.
:::
