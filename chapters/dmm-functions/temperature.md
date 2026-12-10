{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/temperature.hpp; src:src/measurement/dmm/thermocouple.cpp; src:src/ui/editors/meter_properties.cpp; src:src/application/instruments/meter_keys.cpp; screenshots dmm-tc-menu, dmm-tc-manual, dmm-tc-mcu, dmm-tc-warning !#}
The multimeter can read temperature with a **thermocouple**: a probe made of two different metal wires joined at one
tip. Where the tip is hot or cold, a small voltage appears across the two wires, and the meter turns that voltage into
a temperature. You do not need any other part, only the probe and the instrument. The manufacturer's manual does not
describe a thermocouple, so the steps below follow the OpenOSC firmware.

**You need:** the {{ board.label }}, a thermocouple probe, and the Measurement panel of the multimeter. The probe's plug goes into the
instrument, not across a circuit: you measure at the tip.

::: {.callout .jargon}
**Cold junction** is the place where the probe's wires meet the instrument's own terminals. That point is also a
junction of two metals, and it has a temperature too. The meter adds its effect to the probe's voltage before it
converts the sum into a temperature. That is why the panel asks for a junction temperature: the meter needs to know it.
:::

### When you would use it

Use a thermocouple to measure something you cannot touch with a thermometer, such as a hot surface or the inside of a
small oven. Choose the probe for the range of temperature you expect, and make sure the probe's type matches the setting
in the panel. The manufacturer does not say how to tell a probe's type from its markings, so check its label
or the supplier's data.

### How to measure

1. Switch the instrument on, and press {{ key("MODE") }} once if the screen shows a waveform grid.
2. Plug the thermocouple into **COM** and the **V** jack. The probe's own label shows which wire is positive: that wire goes to
   the V side, and the other wire to COM.
3. Press {{ key("MENU") }} briefly to open the Measurement panel. Go down to {{ menu("Measurement", "Thermocouple type") }}, the
   {{ row_number("panel/meter/measurement/meter-thermocouple-type") }} row, after {{ says(row_after("panel/meter/measurement/meter-thermocouple-type")) }} (More ↓ at the foot of a page means more rows below); a long press of {{ key("MENU") }} opens Settings instead. Choose the type
   that matches your probe.
   The types are B, E, J, K, N, R, S and T. The default is K.
4. Go down to {{ menu("Measurement", "Junction source") }}, the {{ row_number("panel/meter/measurement/meter-junction-source") }} row, and choose it. The default is **Manual**, with a manual junction of 25.0 °C.
   Set it to the temperature where the probe's wires meet the instrument's leads, between −50.0 °C and 100.0 °C. The
   other two choices, **MCU at startup** and **MCU live**, use the temperature inside the instrument's processor instead.
5. Press {{ key("F4") }} to close the panel. Then press {{ key("F1") }} to return to the voltage group: the top left reads {{ says("DC") }}
   and the hint reads {{ says("COM+V") }}. Press {{ key("F4") }} until the thermometer symbol appears: the thermocouple is the third
   press of {{ key("F4") }} in that group, as in {{ ref("dmm-functions/millivolts#third", "The third press") }}. The unit is set in {{ menu("Measurement", "Temp units") }}, the {{ row_number("panel/meter/measurement/meter-temperature-units") }} row:
   °C or °F.
6. Touch the tip of the probe to the place you want to measure, and read the number. Then lift the tip away from it.

These are the thermocouple rows of the Measurement panel. The first picture is page four, and the others are page five.

{{ shot("dmm-tc-menu", "The Measurement panel, page four: Reset statistics, CSV logging off, Session log, and Thermocouple type B. More arrow at the foot.") }}

{{ shot("dmm-tc-manual", "Page five: Junction source is Manual, the Manual junction is -10.0 °C, and Temp units is °C. This picture shows -10.0 °C; a new instrument starts at 25.0 °C.") }}

With Junction source set to **MCU live**, the same row shows the processor's temperature instead of a value you typed:

{{ shot("dmm-tc-mcu", "Junction source set to MCU live: the row reads Live, with the processor's junction temperature, here -10.0 °C, and the range B 0..100.") }}

If the junction is outside the window of the type you chose, the panel shows a note at its foot:

{{ shot("dmm-tc-warning", "The note at the foot of the panel: Type B: junction 0..100 °C.") }}

The line under the word MEASUREMENT names the function in use. These pictures were made with a resistance reading, so that line reads Resistance; with a temperature reading it names the thermocouple function.

### What the number is

The meter reads the small voltage of the probe, adds the effect of the cold junction, and converts the sum with the
standard thermocouple tables for the type you chose. The reading is the temperature at the tip. The **MCU** sources
use the temperature inside the processor instead: **MCU live** updates about once a second, and **MCU at startup** keeps
the value the instrument had when it started. The processor's temperature can differ from the temperature at the
terminals while the instrument warms up.

The {{ ref("dmm-tools/statistics", "statistics") }} (the lowest, highest and average values), the trend, {{ key("HOLD") }} and {{ key("REL") }} work with temperature as they do with other readings.
Changing the unit, or the junction, starts a new period: the hold, the reference set with {{ key("REL") }}, and the statistics start again.

### The thermocouple types

Each type is a pair of metals with its own voltage curve. The panel limits the cold junction for each type. The
temperature at the instrument's own terminals must be inside the window for the type you chose, or the meter refuses to
convert it and shows a note with the window. The windows are:

- type B: 0 °C to 100 °C;
- types E, J, N, R, S and T: −40 °C to 100 °C;
- type K: the manual junction setting covers −50 °C to 100 °C.

The types are not interchangeable. A reading with the wrong type is wrong, and the meter cannot tell which probe is
connected.

### What can go wrong {.checks}

- **The reading is far from what you expect.** The type in the panel does not match the probe, or the junction value is
  not the temperature at the instrument's terminals. Check both.
- **A note about the junction window.** The cold junction temperature is outside the window for the type. Do not change the
  type to clear the note: the type must match the probe. Measure the temperature at the instrument's terminals with a thermometer
  you trust, and type it in as the manual junction. Or use a probe whose type has a window that includes that temperature.
- **A broken probe.** The meter does not detect an open thermocouple in this mode, so a broken probe may still give a
  reading. With the probe disconnected from any circuit, check its wires with a continuity test. A beep means the resistance
  between the two tips is below the meter's threshold, as in {{ ref("dmm-first/continuity#beep", "What the beep means") }}; it does not
  by itself show that the probe is sound.
- **The reading moves when you touch the probe.** The probe or its plug is warming in your hand. Measure with the probe
  held still.

::: {.callout .try}
With the thermocouple selected, as in step 5, touch the probe tip to your own skin, then to a cold drink can, and compare the
two readings. Then change the unit to
°F, and check that the reading converts to the same temperature in the other unit.
:::

For the millivolt reading that the probe produces before conversion, see {{ ref("dmm-functions/millivolts", "Millivolts") }}.
For a quick check of the probe's wires, see {{ ref("dmm-first/continuity", "Find a broken wire") }}.
