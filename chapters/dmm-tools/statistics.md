{#! sources: src:src/measurement/dmm/session.cpp; src:include/openosc/measurement/dmm/session.hpp; wiki:Multimeter; wiki:Controls; src:src/measurement/dmm/statistics.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; src:include/openosc/settings/instrument_preferences.hpp; screenshots dmm-vdc, dmm-statistics, dmm-large, dmm-trend, dmm-trend-wave, dmm-analog !#}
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

The row is controlled by the **Show statistics** switch, {{ menu("Measurement", "Statistics", "Show statistics") }}, the
{{ row_number("panel/meter/measurement/meter-show-statistics") }} row of the Statistics page. When that switch is on, the values stay on the main screen. When it is off, the values are hidden there, and the Statistics view
becomes available in its place, as described in the next section.

{{ shot("dmm-statistics-menu-1", "The STATISTICS page: Show statistics is on, and Reset statistics is the row below it.") }}

{{ shot("dmm-statistics", "The reading on DC volts with MIN, MAX and AVG under it, on the main screen.") }}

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

- the **Reset statistics** row, {{ menu("Measurement", "Statistics", "Reset statistics") }}, the {{ row_number("panel/meter/measurement/meter-reset-statistics") }} row of the Statistics page;
- a change of function, such as from DC volts to AC volts, or from volts to ohms;
- a change to the reference set with {{ key("REL") }}, as described in {{ ref("dmm-tools/relative", "Relative measurement") }}.

Reset the statistics before a test, so that the MIN and MAX belong only to the test.

### The trend chart

Press {{ key("→") }} until the trend chart appears, or choose Trend in the {{ menu("Measurement", "Display") }} row of the
Measurement list. That row offers {{ choices("panel/meter/measurement/analyze-display") }}.
The chart draws the reading as a line over its time window. The window runs from 10 seconds to 24 hours, and the
default is one minute. The windows are 10 seconds, 30 seconds, one, two, five, ten and thirty minutes, and one, three,
six, twelve and 24 hours.
Press {{ key("↑") }} to lengthen the window, and {{ key("↓") }} to shorten it, while the trend is on the screen. At
the live end the chart stays at the live end; once you have scrolled back, it zooms about the middle of the window.

The trend keeps the readings from before the window you are looking at. Press {{ key("←") }} to look back through them, and
{{ key("→") }} to scroll forward again. A press of {{ key("→") }} at {{ says("Now") }} returns to the live reading, and a further
press changes the view.

{{ shot("dmm-trend", "The trend chart: the reading at the top, its highest and lowest values on the scale, and the time axis from one minute ago to now.") }}

The chart labels its axes. The time axis runs from the start of the window to **Now**. The value scale shows the highest
and lowest values in the window, and the divisions of both axes are written at the bottom. The line is drawn from the
right, so the newest reading is always at the edge.

{{ shot("dmm-trend-wave", "A trend of a resistance that rises and falls: the chart shows the change as a wave over the minute.") }}

If you hold a reading with {{ key("HOLD") }} in manual mode, the chart pauses and two dashed lines mark where the break
is. When the readings resume, the line carries on from there. An overload breaks the line too.

Manual HOLD, and the meter's own HOLD, pause the statistics and the trend, because a held reading is one value and
nothing new is added. Delayed, Stable and Auto keep the digits on a held value, but the statistics and the trend keep
counting the live readings, so MIN, MAX and the average can change while the digits are held.

::: {.callout .jargon}
**Trend** means direction over time. A trend chart is a picture of how a value has moved, so a slow drop or a sudden step
shows at a glance, even when each single reading looks normal.
:::

### Catching an intermittent fault

An intermittent fault is one that comes and goes: a loose connector, a cable that breaks when it moves, a switch that
sometimes fails to make contact. A single reading may miss it. Statistics and the trend catch it:

1. Reset the statistics, and set the trend window to a few minutes. For a cable, connector or switch, disconnect every
   source first, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then select resistance, as in
   {{ ref("dmm-functions/resistance", "How to measure") }}, and check four things before the leads touch the part: the top left
   shows the resistor symbol, the unit beside the number is Ω, kΩ or MΩ, the black lead is in COM, and the hint at the top reads
   {{ says("COM+V") }}. For a fault that shows as a voltage, select DC volts and check the three things in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}.
2. With every source still disconnected, connect the black lead to one end of the cable, connector or switch, then the red lead to the other end, clip them on rather than holding them, and move the part slowly while you watch the
   screen on resistance. Only a fault that shows as a voltage needs the circuit running. For that, lift both leads and select DC volts, as in
   {{ ref("dmm-functions/dc-voltage", "How to measure") }}, and do this only on a circuit that you know is separated from mains and
   that stays below the manufacturer's caution voltages, {{ board.manual.caution_dc }} DC and {{ board.manual.caution_ac }} AC.
   Above that, or if you do not know, do not do it. Touch only insulated parts.
3. Look at the MIN and MAX afterwards. If the MAX or MIN has moved far from the reading at rest, something changed,
   even though the reading now looks normal. A break shows as {{ says("OL") }}, and MIN and MAX leave out an overload, so an
   unmoved MIN and MAX do not mean there is no fault: look for a gap in the trend. A poor contact that only raises the
   resistance moves MAX.
4. Look at the trend to see when the change happened.

The meter takes about three readings a second, so a spike shorter than that may not be among the readings at all. The
statistics show the readings the meter received; they do not establish a peak or a spike. An
overload is left out of the statistics, and it shows as a gap in the trend. A reading with no value is left out as well.

### What can go wrong

- **MIN or MAX looks wrong.** The statistics include readings from before your test. Reset them, then repeat the test.
- **The statistics row is missing.** The Statistics setting is off, and the Statistics view is the place to find it. Turn
  the Show statistics switch on, on the Statistics page of the Measurement list, to see the row on Primary again.
- **The trend is empty.** The meter has no valid reading yet, or it has been held. Wait for a number, and release the hold.
- **The trend line jumps.** An overload or an invalid reading broke the line. This is correct: the chart does not invent a
  value.

::: {.callout .try}
If the meter is showing another function, select DC volts and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Push the battery's red wire and black wire into two breadboard rows, one wire to each row, then connect the battery. Clip the black probe's lead to one jumper wire, and push that wire's other end into one of those rows; clip the red probe's lead to a second jumper wire, pushed into the other row, so that the probes stay where they are without a hand. Read the battery's voltage. Disconnect the
battery, fit a 10 kΩ resistor between the two rows, and connect the battery again. With the probes still clipped to the wires, reset the
statistics, so that MIN records the battery and not open probes, and let the trend run for a minute. Write down the MIN and MAX.
Disconnect the battery, take the resistor out, and connect the battery again. Reset the statistics again, so that the second MIN is
not the unpowered moment, then watch the trend and write down the MIN and MAX again. A small load draws little current, so the voltage may hardly move, and that is a result too. Disconnect the battery when you
are done.
:::

For the statistics that the session log records on the instrument, see {{ ref("dmm-tools/logging", "Logging to a file") }}.
