{#! sources: docs/SCOPE_WATERFALL.md; release:v0.23.24; release:v0.24.3; src:src/ui/components/scope_footer.cpp !#}
The waterfall shows how the frequencies in a signal change over time. Each new record adds one row, so a change shows as a
change from one row to the next.

**What it is for.** Following a frequency that moves, comes and goes, or changes pace: a drifting oscillator, a switching
circuit, or a glitch that happens now and then.

**When would I use it?** The spectrum shows one moment. Use the waterfall when you want to see how that moment changes from one
record to the next.

### Open the waterfall

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. Choose {{ says("Display") }}, then {{ says("View") }}.
2. Set {{ says("View") }} to {{ says("Waterfall") }}, and press {{ key("F4") }} until you are back on the waveform.

The source, window and scale of the spectrum are set at {{ menu("Analyze", "Display", "FFT settings") }}. The part of the
spectrum shown is set with {{ menu("Analyze", "Display", "Zoom & pan") }}.

### Reading the plot

Each record adds one row of colours. Frequency runs from left to right, as in the FFT view. New rows are written from the top
down, and a white line marks where the next row goes. When the plot is full, the line returns to the top and replaces the
oldest rows.

{{ shot("scope-waterfall", "The Waterfall view with a steady test signal. Coloured marks stand in a band at the top of the grid, one short row for each record, with a white line under them where the next row goes.") }}

The strip below the rows shows the frequency at the left and right edges, the FFT source, its coupling and window, and the
length of the transform. A tick marks each division when the grid is on. The first page of the boxes above the grid shows
{{ says("Pk") }}, the frequency of the tallest spike, on the dB scales with its level, and the frequency covered by one
division, as in the FFT view
({{ ref("scope-measure/math-fft", "MATH and FFT") }}). {{ key("REL") }} turns the pages; the picture shows the first page.

The colours mean amplitude. With the dBFS scale, which counts downwards from the largest signal the instrument can record, they run from black at minus 80 dBFS through blue, cyan, green, yellow and
red to white at 0 dBFS. {{ says("dBV") }} and {{ says("dBu") }} only relabel that scale
({{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}): a change among the three keeps the rows and
their colours. With the linear scale, they run from zero to the full-scale amplitude of the converter, so a colour
means the same amplitude in every row.

The time between rows follows the acquisition. It depends on the time per division, the record length, the trigger and the
other work the instrument is doing. Triggered records can have gaps between them, so the vertical axis has no time labels.

### What clears the rows

The rows are cleared when the frequency axis or the colours would change their meaning:

- another FFT source, window, Remove DC or Full rate setting;
- a change between the {{ says("Linear") }} scale and a dB scale;
- another zoom, pan or square grid setting;
- another time per division, record length, sample rate or bin spacing;
- another input range, coupling, probe setting or calibration for the FFT source;
- another view, or {{ menu("Analyze", "Display", "History", "Clear history and reference") }}.

The digital trace gain, the trace position and the persistence settings leave the rows in place.

### RUN, HOLD and Single

In RUN, each displayed record adds a row. {{ key("HOLD") }} freezes the rows, and repainting the held record adds no row. A
Single capture adds the row of its record.

### What the waterfall does not do

This version is for looking only. It has no cursors, no THD readout, no export of the history and no audio recording.
