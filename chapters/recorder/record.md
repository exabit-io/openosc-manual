{#! sources: docs/RECORDER.md; src:src/application/instruments/recorder.cpp; src:src/ui/components/recorder_view.cpp; screenshot recorder-ready; screenshot recorder-recording; screenshot recorder-source-held; screenshot recorder-frozen-low-battery !#}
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

The oscilloscope can also open it with one key. In {{ menu("Settings", "Keys & tips", "Scope shortcuts") }}, set
{{ says("F1 hold") }}, {{ says("F2 hold") }}, {{ says("F3 hold") }} or {{ says("F4 hold") }} to {{ says("Recorder") }}.
Then hold that key for one second on the oscilloscope screen. {{ key("HOLD") }} with {{ key("MODE") }} still works,
whatever you choose.

{{ shot("recorder-ready", "The Recorder screen before anything is recorded. The LIVE badge at the top left sits beside the title Recorder, and the graph shows the Vpp of CH1 with its highest and lowest labels. The keys read Source CH1, Field Vpp, Run F3 1 s and Back Scope.") }}

The top line also shows the battery, as an icon and a percentage. Both turn red when the battery is low. While the battery
charges from a cable, the icon shows a plus and there is no percentage. A question mark and two dashes mean that the battery has not been measured,
as in the first pictures on this page, which were made without one.

### Choose what to record

- {{ key("F1") }} is {{ says("Source") }}. It cycles through the enabled oscilloscope channels and the multimeter. Set up
  the channel, or choose the multimeter function, on that instrument first.
- {{ key("F2") }} is {{ says("Field") }}. It cycles through the peak-to-peak voltage ({{ says("Vpp") }}), the frequency
  ({{ says("f") }}), the duty cycle ({{ says("Duty") }}), the RMS voltage ({{ says("RMS") }}) and the mean voltage
  ({{ says("Avg") }}). For the multimeter, the function you have chosen decides the reading. With the
  {{ ref("dmm-functions/clamp", "current clamp") }} set, that reading is a current.

If the source is on a manual {{ says("HOLD") }} on its own screen, the Recorder shows that and waits. Press {{ key("F4") }}
to go back to that instrument and tap {{ key("HOLD") }} there, so that it runs again. Then press {{ key("HOLD") }} and
{{ key("MODE") }} together again.

{{ shot("recorder-source-held", "The Recorder opened while the oscilloscope stands on HOLD. A notice in the middle of the screen reads F4, then release HOLD.") }}

### Start and stop a recording

1. Hold {{ key("F3") }} for one second. The badge changes from {{ says("LIVE") }} to {{ says("REC") }}, and the graph
   starts again from zero elapsed time. The preview before this moment is not part of the recording. A short tap starts
   nothing: the screen only reminds you with {{ says("Hold F3 to record") }}.
2. Watch the graph. The live graph shows up to the most recent minute. The labels inside the grid show the highest and the
   lowest reading in the part shown.
3. Tap {{ key("F3") }} to stop. The Recorder finishes writing the file and shows the whole recording.
4. To make another recording, tap {{ key("F3") }} or {{ key("HOLD") }}. The live preview comes back, and step 1 works
   again.
5. To leave the Recorder, tap {{ key("MODE") }} or press {{ key("F4") }}: you are back on the oscilloscope or the
   multimeter. If a recording is still running, it is finished and saved first. Hold {{ key("MODE") }} to open the
   generator instead.

{{ shot("recorder-recording", "The Recorder while it records. The REC badge is red at the top left, the file REC00001.CSV is named at the bottom left, and the key under F3 reads Stop F3.") }}

The instrument does not switch itself off for being idle while it records, so look at the battery during a long
recording. A battery that runs too low still switches it off, as
{{ ref("tour/power", "Switching on and off") }} says. When the instrument switches off, it finishes the recording first. If
that takes more than ten seconds, the screen says {{ says("Recording cancelled; powering off") }}, and the recording is left
as a `.TMP` file, which {{ ref("recorder/saved", "the file list") }} can open.

A recording also stops by itself when the file reaches about 4 MiB, or when the storage runs low. If the file cannot be
written, the Recorder stays open and shows the error. If the screen says {{ says("Not enough memory for Recorder") }} instead of
opening it or its file list, switch the instrument off and on, and open the Recorder first.

### Freeze the graph to read it

You can stop the picture to read a value while a recording runs, without stopping the recording.

1. On the {{ says("LIVE") }} or {{ says("REC") }} screen, tap {{ key("HOLD") }}. A second badge, {{ says("HOLD") }},
   appears, with a cursor on the newest reading.
2. Press {{ key("←") }} or {{ key("→") }} to move the cursor. Hold a key to move faster. The large number and the time
   under the graph follow it.
3. Tap {{ key("HOLD") }} again to return to the current readings.

Under a frozen graph, a recording goes on: the count and the elapsed time at the top keep running, and every reading
still goes to the file. Stopping the recording with {{ key("F3") }} ends the freeze. In the preview, {{ key("F1") }},
{{ key("F2") }} or starting a recording ends it too.

{{ shot("recorder-frozen-low-battery", "A frozen graph while recording: the badges REC and HOLD, a dashed cursor near the right, the value -121.3V at the top right, and a red battery reading 7% in the top line. The firmware's screen test made the picture, so its count and time are invented.") }}

### How often the graph updates

The oscilloscope works out the chosen measurement from each full acquisition, up to about three times a second. A slow
sweep or a long wait for a trigger lowers that rate. The multimeter's graph follows each new reading: each value stays
level until the next one arrives.

A red mark at the top of the graph shows an overload. A red mark at the bottom shows missing data, which includes a source
that has been silent for two seconds, or for longer on a slow sweep of the oscilloscope.

::: {.callout .try}
Set the multimeter to DC voltage, with the red lead in the **V** jack and the black lead in **COM**, and touch the leads
across a small battery. Then open the Recorder from the multimeter screen with {{ key("HOLD") }} and {{ key("MODE") }}.
Hold {{ key("F3") }} until the badge reads {{ says("REC") }}, and let the recording run for a minute. Then tap
{{ key("F3") }} and look at the whole recording.
:::
