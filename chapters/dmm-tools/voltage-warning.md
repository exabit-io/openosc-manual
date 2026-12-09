{#! sources: board:manual.caution_dc; board:manual.caution_ac; src:include/openosc/measurement/dmm/voltage_warning.hpp; src:src/application/instruments/meter_voltage_warning.cpp; src:include/openosc/ui/editors/meter_voltage_warning_properties.hpp; src:src/ui/editors/meter_voltage_warning_properties.cpp; src:src/ui/screens/meter_screen.cpp; src:src/application/data_display.cpp;  src:include/openosc/ui/components/function_symbols.hpp; src:locales/en.json; docs/SCPI_DESKTOP.md (Multimeter voltage warning); release:v0.23.7 !#}
The meter can warn you when a voltage reaches a level you set. A warning sign, a yellow triangle with a black rim,
appears beside the function sign, and the reading can take a colour of your choice while the warning is on. The
warning helps you notice a high voltage. It does not show that a point is safe to touch.

**What you need.** The {{ board.label }} and its test leads.

**What it is for.** Telling you that a DC or AC voltage has reached a level you chose, while you are measuring
something you did not expect to be high.

### Set the warning

1. Press {{ key("MENU") }} briefly to open the Measurement panel. Go down to {{ menu("Measurement", "Voltage warning") }}, the
   {{ row_number("panel/meter/measurement/voltage-warning-row") }} row, after {{ says(row_after("panel/meter/measurement/voltage-warning-row")) }} (More ↓ at the foot of a page means more rows below), and press {{ key("MENU") }} briefly. The panel
   {{ says("VOLTAGE WARNING") }} opens. A long press of {{ key("MENU") }} opens Settings instead.
2. Choose a row, and set it:
   - {{ says("Enabled") }}: {{ says("On") }} or {{ says("Off") }}.
   - {{ says("DC threshold") }}: the level for V DC readings.
   - {{ says("AC threshold") }}: the level for V AC readings.
   - {{ says("Reading color") }}: {{ says("Default") }}, or one of the named colours. Default keeps the colours of the
     current appearance.
3. Left and right change a threshold in small steps, and up and down in larger ones. A threshold stays between
   {{ constant("voltage_warning.min_volts") }} V and {{ constant("voltage_warning.max_volts") }} V.

{{ shot("dmm-voltage-warning-row", "The Measurement panel, page three: Voltage warning is selected, and it is set to On.") }}

{{ shot("dmm-voltage-warning", "The Voltage warning panel with its thresholds and the reading colour. The thresholds on this picture are the defaults.") }}

By default the warning is {{ default("panel/meter/voltage-warning/enabled") }}, with a DC threshold of
{{ default("panel/meter/voltage-warning/voltage-warning-dc") }} and an AC threshold of
{{ default("panel/meter/voltage-warning/voltage-warning-ac") }}, and the reading colour is
{{ default("panel/meter/voltage-warning/voltage-warning-color") }}. The panel's keys are the ones of every
menu: see {{ ref("tour/panels", "How every menu works") }}.

### When the triangle appears

For a V DC or V AC reading, the triangle appears when the reading reaches its threshold. It stays on until the reading
falls below {{ constant("voltage_warning.release_percent") }} per cent of the threshold, so that it does not flicker at the limit. The comparison is of the size of the
reading, not its sign: a steady voltage of either sign is compared by its size.

A worked example, on paper. The figures are the default DC threshold, {{ default("panel/meter/voltage-warning/voltage-warning-dc") }},
and the manufacturer's DC caution, {{ board.manual.caution_dc }}. The caution is not a rating: it is the level above which the
manual says the voltage may cause serious harm. The threshold is higher than the caution. Take a steady voltage between the two,
reached from zero, of either sign: say 48 V, or minus 48 V. The meter compares its size, 48 V, with the threshold, which is
higher, so the triangle stays off. The triangle being off does not mean the voltage is below the caution, and nobody should
measure such a voltage to test the warning. The same holds for AC between {{ board.manual.caution_ac }} and
{{ default("panel/meter/voltage-warning/voltage-warning-ac") }}.


{{ shot("dmm-voltage-warning-reading", "A calculated screen, not a measurement: a reading of minus 12.345 V on DC volts, with the DC threshold at its lowest setting. The triangle shows, because the size of the reading reaches the threshold.") }}

The triangle also appears when the meter reports an overload (OL), in V and mV. It appears too when the meter's own
HOLD or REL is on. These are the HOLD and REL that the meter sets itself, not OpenOSC's: then the meter sends only the
frozen digits or the difference from a stored value, not the voltage on the probes, so the warning shows the triangle
without a reading to check against the threshold. The meter's own HOLD shows it in V and mV, and the meter's own REL
in V only, because the thresholds compare only V DC and V AC readings. So a mV reading shows the triangle in two
cases: OL and the meter's own HOLD.

OpenOSC HOLD and REL still use the live, absolute reading for the warning. The triangle follows the voltage on the
probes, not the digits you have held or the difference from a stored value.

When the meter shows no number, as during a range change, the warning keeps the state it had before.

### The reading colour

While the warning is on, the digits and their unit take the colour chosen in {{ says("Reading color") }}. The triangle keeps
its own colours in every theme.

### What the warning does not show

The triangle is an aid. It does not show that a point is free of voltage. The warning depends on the function you have
selected and on the data the meter reports, so use a suitable measurement procedure to verify the absence of voltage
before you touch a point.

The thresholds are settings of this meter's firmware. They are not the manufacturer's safety limits, which are in
{{ ref("safety/mains", "Mains electricity") }}. A reading below a threshold can still be above the manufacturer's caution
level, so the triangle being off does not show that a reading is within any limit.

Changing a threshold, or switching the warning off, changes only what the screen shows. It does not change any rating of
the instrument, which is in {{ ref("safety/limits", "What the inputs can take") }}.

### Over a computer

A computer can set the same values over SCPI, with the commands listed in the SCPI reference: see
{{ ref("computer/remote", "Remote control") }}.
