{#! fingerprint: 11070f442406109b !#}
{#! sources: src:include/openosc/settings/scope_keys.hpp; src:src/application/instruments/scope_keys.cpp; src:src/application/instruments/recorder.cpp; src:src/ui/settings/key_guide.cpp; src:src/ui/settings/properties.cpp; wiki:Settings-Menu; wiki:Controls !#}
F1 hold sets what holding the F1 key does on the oscilloscope's waveform screen.

**The choices.** The eleven choices are the same for all four hold keys. Each one does this:

- {{ says("Probe / MATH") }}: opens the probe list of the selected channel, or the MATH panel when MATH is selected.
- {{ says("AC/DC / MATH") }}: switches the selected channel between AC and DC coupling, or opens the MATH panel when MATH is selected.
- {{ says("Home view") }}: both zero lines are centred, and the pan and the zoom are reset.
- {{ says("Reset zoom & pan") }}: the zoom and the pan are reset, and the channels keep their zero positions.
- {{ says("Pretrigger + Level 50%") }}: the trigger level and the pretrigger go to 50 %.
- {{ says("Cursor settings") }}: the page of cursor settings.
- {{ says("Measurements") }}: the Measurements panel.
- {{ says("Acquisition") }}: the Acquisition panel, on its time per division row. The sample rate is shown there, but it cannot be set in that panel.
- {{ says("Record memory") }}: the Acquisition panel, on its record memory row.
- {{ says("Recorder") }}: opens the Recorder, as {{ key("HOLD") }} and {{ key("MODE") }} together do. {{ ref("recorder/record", "Make a recording") }} says how to use it.
- {{ says("Interleave CH1") }}: Settings, Device, Performance, on its interleave row.

The default is {{ says("Probe / MATH") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "Scope shortcuts", "F1 hold") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list) and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

To use it, hold {{ key("F1") }} on the oscilloscope.

To go back, choose {{ says("Probe / MATH") }}.
