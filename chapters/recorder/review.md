{#! sources: docs/RECORDER.md; src:src/application/instruments/recorder.cpp; release:v0.24.4; screenshot recorder-held !#}
**What it is for.** Reading a finished recording: where a value was, when it happened, and what it looked like around that
moment.

**When would I use it?** A recording is done, and you want the reading at a particular time, such as the moment a battery
dropped, or the highest point of a rise.

### Look at a recording

1. Tap {{ key("F3") }} to stop the recording, as on the previous page. The whole recording is shown, with the
   {{ says("HOLD") }} badge.
2. Press {{ key("←") }} or {{ key("→") }} to move the cursor along the time axis. Hold a key to move faster.

While the cursor is on, the time under it is counted from the start of the file. The large number shows the value at the
cursor. If several readings fall in the same column of the grid, the screen shows their lowest and highest values instead.

{{ shot("recorder-held", "The Recorder with HOLD on, looking back at a finished recording. A dashed cursor line stands in the middle of the graph at 0:30.0, and the value there, 3.141V, is large at the top right. The keys read Zoom -, Zoom +, Live HOLD and Back Scope.") }}

### The keys in a recording

| Key | What it does |
| --- | --- |
| {{ key("←") }} and {{ key("→") }} | Move the cursor. Hold to move faster. |
| {{ key("↑") }} and {{ key("↓") }} | Pan toward earlier or later readings. |
| {{ key("F1") }} and {{ key("F2") }} | Zoom out and in around the cursor. The smallest window is five seconds, or the whole file if it is shorter. |
| {{ key("MENU") }} | Fit the whole recording on the screen. |
| {{ key("HOLD") }} or {{ key("F3") }} | Go back to the live preview. |
| {{ key("F4") }} or {{ key("MODE") }} | Leave the Recorder. |

### Things to know

- Use the cursor to read a value. To see how the value changes between two readings, zoom in. The zoom window does not go
  below five seconds, unless the whole file is shorter.
- On a very stable signal, the Recorder can round both limits of the graph to the same label. The file keeps the extra
  digits, so the file is the place to read them. This is a known issue of v0.24.4.
- The labels inside the grid show the highest and lowest readings in the part of the recording on the screen. A steady
  signal has one label.

::: {.callout .try}
After a short recording of a steady voltage, press {{ key("MENU") }} to fit it, then {{ key("F2") }} to zoom in around the
cursor. Move the cursor with {{ key("←") }} and {{ key("→") }}, and watch the large number change as you move it.
:::
