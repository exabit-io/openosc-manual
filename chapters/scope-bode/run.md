{#! sources: wiki:Bode-Analyzer; circuits/circuits.yml (rc-lowpass); zoyi:Signal Generator Operation Guide (ZT-706S manual, PDF p. 25); zoyi:Safety Instructions (ZT-703S manual, PDF pp. 5-6); zoyi:Multimeter Extended Functions (ZT-703S manual, PDF p. 32); src:src/application/bode.cpp; src:src/application/data_display.cpp; src:src/application/bode_csv_file.cpp; src:include/openosc/settings/bode_preferences.hpp; src:include/openosc/acquisition/bode.hpp; src:src/ui/components/bode_view.cpp; screenshot bode-results; screenshot bode-table; locales/en.json !#}
{% set c = circuits["rc-lowpass"].facts %}
A **sweep** is one run of the analyzer. It plays a sine wave at each frequency in turn, measures the
circuit at each one, and draws the result. The circuit must be wired before you start, and the
oscilloscope must be running.

::: {.callout .safety}
Use the analyzer only on a circuit whose common you have identified and which you know is separated from mains. Put every
ground clip on that one common. Unplugging the USB cable, running on battery or using a USB isolator only takes the computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know that it is separated from mains, do not connect. Do not run a sweep. Read
{{ ref("safety/usb-not-isolated", "the USB isolation section") }} first.
:::

**You need:** the circuit to test, the two probes for CH1 and CH2, and a lead for the generator output.

### Before you start

The analyzer refuses to start, and says why, if the record on the screen does not meet these conditions:

- The oscilloscope is running. If the top line says {{ says("STOP") }}, the analyzer says {{ says("Press RUN first: Bode needs a running capture") }}. Press {{ key("HOLD") }} to run it.
- Both CH1 and CH2 are on. Otherwise it says {{ says("Enable CH1 and CH2 for Bode") }}.
- The record is not interleaved. Otherwise it says {{ says("Turn Interleave CH1 off for Bode") }}. Press {{ key("HOLD") }} to stop, then press it again to run, so that a new record is taken. If the {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1 row") }} still reads {{ says("Auto, active") }}, set it to {{ says("Off") }} and take the record again. With {{ says("Off") }} the row can no longer interleave. The analyzer checks the record, not the setting.

### Wiring

1. Clip the channel 1 probe to the circuit's input, so that CH1 sees the signal that goes into the circuit.
2. Connect the circuit's output to CH2, and clip both probe ground clips to the same point of the circuit: its one common.
3. Last, connect the generator. The generator's signal lead goes on last, after everything else is in place.
{% if board.generator_terminals is defined %}
   Put a lead with a small hook clip on each generator terminal: one on the signal terminal, {{ board.generator_terminals.signal }},
   and one on the ground terminal, {{ board.generator_terminals.ground }}. The terminals are shown in
   {{ ref("tour/jacks", "Jacks and connectors") }}. Connect the ground lead to the circuit's ground first, and the signal
   lead to the circuit's input last.
   {% if not board.generator_terminals_checked %}
   Nobody on this project has checked these terminals on a ZT-703S. Compare the drawing in
   {{ ref("tour/jacks", "Jacks and connectors") }} with your instrument before you rely on it.
   {% endif %}
{% else %}
   Connect the generator's ground to the circuit's common first, and its output to the circuit's input last.
{% endif %}

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port.
:::

{% if board.manual.generator_caution %}
The same caution is in {{ ref("safety/limits", "What the inputs can take") }}.
{% else %}
The ZT-703S manual does not give this caution for the generator output.
{% endif %}

Put both probe ground clips, and the generator's ground lead, on the same point of the circuit: its one common.
{% if board.manual.generator_caution %}
The generator output and the oscilloscope inputs share one ground too, as the ZT-706S manual says.
{% else %}
The ZT-703S manual says that the ground of its serial output, which is the signal generator output port, is the
same as the ground of the oscilloscope probe (manufacturer's manual, page 28).
{% endif %}

### Open the analyzer

1. On the oscilloscope screen, press {{ key("F4") }} when the label above it reads {{ says("Analyze") }}.
2. Choose {{ says("Bode (FRA)") }} and press {{ key("MENU") }}.

While a sweep runs, the instrument sets both channels to AC coupling, and it puts your coupling back when the
sweep ends.

### The setup rows

The setup rows keep their values when you switch off. {{ says("Drive") }} and {{ says("Sampling") }} are pages of their own: press {{ key("MENU") }} on the row to open one, and {{ key("F4") }} to come back.

| Row | What it sets | Default |
| --- | --- | --- |
| {{ says("Start") }}, {{ says("Stop") }} | The lowest and highest frequency, from the steps 1, 2 and 5 times a power of ten (for example 10 kHz, 20 kHz or 50 kHz). The top is limited by the highest frequency the generator can play. | 100 Hz, 100 kHz |
| {{ says("Points/decade") }} | How many points are measured in each factor of ten: 5, 10, 20 or 50. | 10 |
| {{ says("Settle") }} | On the {{ says("Sampling") }} page: how long to wait after each frequency change before measuring: 0, 20, 50, 100, 200, 500, 1000 or 2000 ms. Give slow circuits more time. | 50 ms |
| {{ says("Averages") }} | On the {{ says("Sampling") }} page: how many records are averaged at each point: 1, 3 or 10. | 1 |
| {{ says("Drive") }} | A page with the level of the sine wave. The first choice is the generator's own level, shown as GEN with that level. | GEN |
{% if board.id == "zt703s" %}
| {{ says("Custom low code") }}, {{ says("Custom high code") }} | Shown only when Drive is Custom. DAC codes from 0 to 4095. | 0 and 1600 |
{% endif %}

{% if board.id == "zt706s" %}
On the ZT-706S the sweep plays the generator's amplitude. Set it on the generator screen before the sweep.
{% else %}
On the ZT-703S, the other choices of Drive are Dedicated, Low, High and Custom. Their levels are in
{{ ref("generator/level-dac", "Output level") }}.
{% endif %}

### Run the sweep

1. Choose {{ says("Run sweep") }} and press {{ key("MENU") }}. The sweep starts.
2. Wait. At low frequencies one capture can take several seconds.
3. To stop early, press {{ key("F1") }}. The points measured so far stay on the plot and in the table. They go to a CSV
   file only if you save it, as in {{ ref("scope-bode/run#save", "Save the sweep") }} below.

When the sweep ends, the plot is on the screen. To reach the rows {{ says("Show plot") }},
{{ says("Results") }} and {{ says("Save CSV") }}, press {{ key("F2") }}. They are the last three rows of the setup list, below
{{ says("Run sweep") }}: press {{ key("↓") }} past the rows above them, and look for {{ says("More ↓") }} at the foot of a page. Those rows appear only after a sweep.

### Read the plot

After a sweep the plot is already on the screen. On the setup rows, choose {{ says("Show plot") }} and press
{{ key("MENU") }}. On the Bode screen the keys do this:

| Key | What it does |
| --- | --- |
| {{ key("F1") }} | Runs the sweep, or stops it while it runs. |
| {{ key("F2") }} | Opens the setup rows. It does nothing while a sweep runs. |
| {{ key("F3") }} | Changes the view. The label above it names the view it goes to: Gain, Phase, Table or Plot. |
| {{ key("F4") }} | Leaves the Bode screen. The oscilloscope comes back as it was. |
| {{ key("MENU") }} | Switches the active cursor between A and B. |
| {{ key("←") }} and {{ key("→") }} | Move the active cursor from one point to the next. |
| {{ key("↑") }} and {{ key("↓") }} | Jump between the markers on the plot. In the table they turn the page. |
| {{ key("MODE") }} | Leaves the Bode screen, as {{ key("F4") }} does. |

The cursors A and B mark points. The top line gives the frequency, gain and phase at the active cursor, and
Δ B−A gives the difference between them.

{{ shot("bode-table", "The first page of the table, with its point numbers, frequencies, gain in dB and phase in degrees.") }}

### Read the table and the results

The table has one row for each point, with its frequency, gain in dB and phase in degrees. A point marked
{{ says("low CH2") }} has too small a response on CH2 to report a phase. A point marked {{ says("part avg") }} has fewer good records than you asked for in {{ says("Averages") }}.

Unusable points show a message, such as {{ says("CH1 clipped") }} or
{{ says("CH2 clipped") }}. Clipped means the signal is bigger than the range the channel shows. Use a larger
V/div on that channel, so the whole wave fits, and run the sweep again.

To open the Results page, press {{ key("F2") }}, choose {{ says("Results") }} and press {{ key("MENU") }}. It
lists the peak gain, the points where the gain is 3 dB down, the bandwidth between them, and the gain and phase
margins.

{{ shot("bode-results", "The rows of the Results page. This picture has nothing measured, so every value shows two dashes.") }}

Some results stay blank, and that is correct. They are worked out from the points of your sweep only.

- **The −3 dB points.** They are worked out by interpolating between the two points either side of the level, so they
  need a point on each side. A low-pass filter has its peak at the bottom of the sweep: it gives one −3 dB point, and
  the bandwidth stays blank. A band-pass filter has its peak in the middle, so it gives both points if the sweep reaches far
  enough on each side of the peak. Quote a bandwidth only when both points are inside the sweep; it is the distance between them.
- **The gain margin** is how far below 0 dB the gain is at the frequency where the phase crosses −180°. It stays blank if
  the phase does not cross −180° inside the sweep. **The phase margin** is 180° plus the phase at the frequency where the
  gain crosses 0 dB. It stays blank if the gain does not cross 0 dB.
- **The margins describe a feedback loop.** They are read from the curve you measured. They mean something about stability
  only when the sweep measured the loop gain of a feedback loop. For an ordinary filter, read them as numbers.

The −3 dB points are not sweep points. Their accuracy depends on the spacing of the points. At 10 points per decade, each
point is about 26 % above the one before it: about 4 kHz at 16 kHz. At 50 points per decade the step is about 4.7 %: about
0.75 kHz at 16 kHz. For a narrow peak, set {{ says("Points/decade") }} to 50, set {{ says("Start") }} and {{ says("Stop") }} close
around the peak, for example 10 kHz and 20 kHz, or 10 kHz and 50 kHz if the crossings are not both inside, and run the sweep
again.

### A finished example

The firmware's screen test calculates this sweep for an ideal RC low-pass: 1 kΩ and 100 nF, the circuit of {{ ref("practice/rc-lowpass", "the low-pass practice circuit") }}. It is calculated, not measured. Your own sweep of that circuit should show the same shape: the gain falls to about minus 3 dB at the cutoff, {{ c.cutoff }}, where the phase lags by about {{ c.lag_cutoff }}. A low-pass has no second crossing, so the Results bandwidth stays blank. Its usual bandwidth is the cutoff, from DC to about {{ c.cutoff }}; the cutoff is worked out in {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}.

{{ shot("bode-lowpass", "A finished sweep calculated by the firmware's screen test for the low-pass filter of the practice circuit, 1 kΩ and 100 nF. It is calculated, not measured.") }}

{% if board.id == "zt706s" %}{{ shot("bode-lowpass-results-706", "The Results page of that calculated sweep. Bandwidth and both margins are dashes: the peak is at the bottom of the sweep, so only one -3 dB point exists, and neither margin has a crossing inside the sweep.") }}{% else %}{{ shot("bode-lowpass-results-703", "The Results page of that calculated sweep. Bandwidth and both margins are dashes: the peak is at the bottom of the sweep, so only one -3 dB point exists, and neither margin has a crossing inside the sweep.") }}{% endif +%}

### Save the sweep

{{ place("save") }}Press {{ key("F2") }} to open the setup rows. Press {{ key("↓") }} down the list, past {{ says("Run sweep") }}, to {{ says("Save CSV") }}, and press {{ key("MENU") }}. The file
goes to `/openosc/FRA`, one row for each point measured, named FRA with five digits and ending in .CSV. It holds the
points of the last sweep, whether it finished or was stopped early. Save before you start another sweep: a new sweep
clears the points on the screen.

### What can go wrong

- **{{ says("Bode: Stop must be above Start") }}**: the two frequencies are the wrong way round.
- **{{ says("Bode stopped: generator refused the frequency") }}**: the generator could not play one of the
  frequencies. Check its amplitude and frequency on its screen.
- **{{ says("Bode: GEN amplitude is 0 V") }}**: the generator is set to zero, so there is nothing to measure.
- **A flat plot**, where the gain does not change across the frequencies, may mean the sweep range does not
  include the circuit's cutoff. Change {{ says("Start") }} and {{ says("Stop") }} in the setup rows.
- **{{ says("no CH1 reference") }}** in the table: CH1 did not see the signal. Check that the signal generator output port is wired to CH1, as in the wiring list.
  While the oscilloscope is in use and the generator output is off, the instrument puts a 1 kHz square on the generator's signal
  terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. A 1 kHz square with the output off is that reference, not your signal.

::: {.callout .try}
Change {{ says("Points/decade") }} to 5 and run the sweep again. The table gets shorter.
:::
