{#! sources: wiki:Multimeter; wiki:Controls; src:src/measurement/dmm/statistics.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; src:include/openosc/settings/instrument_preferences.hpp; screenshots dmm-vdc, dmm-statistics, dmm-large, dmm-trend, dmm-trend-wave, dmm-analog !#}
A single reading shows one moment. **Statistics** remember the others: the **MIN** (the lowest value since you started),
the **MAX** (the highest) and the **AVG** (the average of all of them). The **trend chart** shows how the reading has moved
over the last minute or so. Together they catch what a single reading misses, such as a short drop, a slow drift, or a
fault that comes and goes.

**You need:** the {{ board.label }}, the test leads, and something to measure over time, such as a battery with a load
connected to it.

### The MIN, MAX and AVG row

By default the three values appear in a row under the big reading. Each one is labelled, and each one keeps the unit it
needs: when MIN and MAX are in different units from the reading, each shows its own unit.

{{ shot("dmm-vdc", "The reading with its statistics row underneath: MIN, MAX and AVG, in the default view.") }}

The row is controlled by the **Statistics** row of the Measurement menu, {{ menu("Measurement", "Statistics") }}. When that
row is on, the values stay on the main screen. When it is off, the values are hidden there, and the Statistics view
becomes available in its place, as described in the next section.

{{ shot("dmm-statistics", "The Statistics view: the reading with MIN, MAX and AVG under it. It is shown on its own when the Statistics setting is off.") }}

With the Statistics row and the bar graph both off, the reading grows to fill the free lines of the screen. That is the
easiest view to read from across a bench.

{{ shot("dmm-large", "The bar graph and the statistics off: the reading fills the screen.") }}

### Changing the view

Press {{ key("→") }} to move to the next view, and {{ key("←") }} to go back. The views are:

1. **Primary**: the reading, with the statistics row if the Statistics setting is on.
2. **Statistics**: the reading with its MIN, MAX and AVG. This view is offered only when the Statistics setting is off,
   because Primary already shows them.
3. **Trend**: the chart described below.
4. **Analog**: the dial, described in {{ ref("dmm-tools/analog", "The analog dial") }}.

The views loop: from the last one, a press of {{ key("→") }} returns to the first.

### Resetting the statistics

The statistics run on from the moment the meter starts, until something starts them again. These things do:

- the **Reset statistics** row of the Measurement menu, {{ menu("Measurement", "Reset statistics") }};
- a change of function, such as from DC volts to AC volts, or from volts to ohms;
- a change to the REL reference, as described in {{ ref("dmm-tools/relative", "Relative measurement") }}.

Reset the statistics before a test, so that the MIN and MAX belong only to the test.

### The trend chart

Press {{ key("→") }} until the trend chart appears, or choose it in the Display row of the Measurement menu. The chart
draws the reading as a line over its time window. The window runs from 10 seconds to 1 hour, and the default is 1 minute.
Press {{ key("↑") }} to lengthen the window and {{ key("↓") }} to shorten it, while the trend is on the screen.

{{ shot("dmm-trend", "The trend chart: the reading at the top, its highest and lowest values on the scale, and the time axis from one minute ago to now.") }}

The chart labels its axes. The time axis runs from the start of the window to **Now**. The value scale shows the highest
and lowest values in the window, and the divisions of both axes are written at the bottom. The line is drawn from the
right, so the newest reading is always at the edge.

{{ shot("dmm-trend-wave", "A trend of a resistance that rises and falls: the chart shows the change as a wave over the minute.") }}

If you hold a reading with {{ key("HOLD") }} in manual mode, the chart pauses and two dashed lines mark where the break
is. When the readings resume, the line carries on from there. An overload breaks the line too.

::: {.callout .jargon}
**Trend** means direction over time. A trend chart is a picture of how a value has moved, so a slow drop or a sudden step
shows at a glance, even when each single reading looks normal.
:::

### Catching an intermittent fault

An intermittent fault is one that comes and goes: a loose connector, a cable that breaks when it moves, a switch that
sometimes fails to make contact. A single reading may miss it. Statistics and the trend catch it:

1. Reset the statistics, and set the trend window to a few minutes.
2. Connect the leads to the circuit, and move the cable, the connector or the switch slowly while you watch the screen.
3. Look at the MIN and MAX afterwards. If the MAX or MIN has moved far from the reading at rest, something changed,
   even though the reading now looks normal.
4. Look at the trend to see when the change happened.

The meter takes about three readings a second, so a spike shorter than that may not reach the statistics at all. An
overload is left out of the statistics, and it shows as a gap in the trend. A reading with no value is left out as well.

### What can go wrong

- **MIN or MAX looks wrong.** The statistics include readings from before your test. Reset them, then repeat the test.
- **The statistics row is missing.** The Statistics setting is off, and the Statistics view is the place to find it. Turn
  the setting on in the Measurement menu to see the row on Primary again.
- **The trend is empty.** The meter has no valid reading yet, or it has been held. Wait for a number, and release the hold.
- **The trend line jumps.** An overload or an invalid reading broke the line. This is correct: the chart does not invent a
  value.

::: {.callout .try}
Connect a 10 kΩ resistor across a battery, and measure the voltage across the battery with the trend on the screen. Let it
run for a minute. Then disconnect the resistor, and watch the trend rise. Reset the statistics, and note how far the MIN and
MAX moved from the reading at rest. Disconnect the battery when you are done.
:::

For the statistics that the session log records on the instrument, see {{ ref("dmm-tools/logging", "Logging to a file") }}.
