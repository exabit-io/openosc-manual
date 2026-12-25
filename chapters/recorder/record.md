{#! sources: docs/RECORDER.md; src:src/application/instruments/recorder.cpp; screenshot recorder-ready; screenshot recorder-recording; screenshot recorder-source-held !#}
**What it is for.** Starting a recording of one measurement, and stopping it, so that the readings are kept in a file.

**When would I use it?** You have set up a circuit or a battery, and you want to see what it does over the next minutes.
Opening the Recorder does not start a recording: it starts a live preview only.

### Open the Recorder

1. Be on the oscilloscope or the multimeter screen.
2. Press {{ key("HOLD") }} and {{ key("MODE") }} together. Either key may go down first. Press the second one before the
   first has been held long enough for its own action.
3. The Recorder opens with the {{ says("LIVE") }} badge, on the source you came from: the multimeter from the multimeter
   screen, a channel from the oscilloscope. Nothing is written to the instrument yet.

If the screen was dark, let go of both keys and press them together again.

{{ shot("recorder-ready", "The Recorder screen before anything is recorded. The LIVE badge at the top left sits beside the title Recorder, and the graph shows the Vpp of CH1 with its highest and lowest labels. The word Ready is at the bottom right, and the keys read Source CH1, Field Vpp, Run HOLD and Back Scope.") }}

### Choose what to record

- {{ key("F1") }} is {{ says("Source") }}. It cycles through the enabled oscilloscope channels and the multimeter. Set up
  the channel, or choose the multimeter function, on that instrument first.
- {{ key("F2") }} is {{ says("Field") }}. It cycles through the peak-to-peak voltage ({{ says("Vpp") }}), the frequency
  ({{ says("f") }}), the duty cycle ({{ says("Duty") }}), the RMS voltage ({{ says("RMS") }}) and the mean voltage
  ({{ says("Avg") }}). For the multimeter, the function you have chosen decides the reading.

If the source is on a manual {{ says("HOLD") }} on its own screen, the Recorder shows that and waits. Press {{ key("F4") }}
to go back to that instrument and tap {{ key("HOLD") }} there, so that it runs again. Then press {{ key("HOLD") }} and
{{ key("MODE") }} together again.

{{ shot("recorder-source-held", "The Recorder opened while the oscilloscope stands on HOLD. A notice in the middle of the screen reads F4, then release HOLD.") }}

### Start and stop a recording

1. Press {{ key("HOLD") }} or {{ key("F3") }}. The badge changes from {{ says("LIVE") }} to {{ says("REC") }}, and the graph
   starts again from zero elapsed time. The preview before this moment is not part of the recording.
2. Watch the graph. The live graph shows up to the most recent minute. The labels inside the grid show the highest and the
   lowest reading in the part shown.
3. Press {{ key("HOLD") }} or {{ key("F3") }} again. The Recorder finishes writing the file and shows the whole recording.
4. To go back to the live source, press {{ key("MODE") }} or {{ key("F4") }}. If a recording is still running, it is
   finished and saved first. Hold {{ key("MODE") }} to open the generator instead.

{{ shot("recorder-recording", "The Recorder while it records. The REC badge is red at the top left, the file REC00001.CSV is named at the bottom left, and the key under F3 reads Stop HOLD.") }}

A recording also stops by itself when the file reaches about 4 MiB, or when the storage runs low. If the file cannot be
written, the Recorder stays open and shows the error. If the screen says {{ says("Not enough memory for Recorder") }} instead of
opening it, switch the instrument off and on, and open the Recorder first.

### How often the graph updates

The oscilloscope works out the chosen measurement from each full acquisition, up to about three times a second. A slow
sweep or a long wait for a trigger lowers that rate. The multimeter's graph follows each new reading: each value stays
level until the next one arrives.

A red mark at the top of the graph shows an overload. A red mark at the bottom shows missing data, which includes a source
that has been silent for two seconds.

::: {.callout .try}
Set the multimeter to DC voltage, with the red lead in the **V** jack and the black lead in **COM**, and touch the leads
across a small battery. Then open the Recorder from the multimeter screen with {{ key("HOLD") }} and {{ key("MODE") }}. Tap {{ key("HOLD") }} once and
let the recording run for a minute. Then tap {{ key("HOLD") }} again and look at the whole recording.
:::
