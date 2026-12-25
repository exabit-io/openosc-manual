{#! sources: tools/inventory.py (every tree on this page is printed from the firmware's own menus and panels, as built for the model; nothing is typed); src:include/openosc/ui/editors/property_list.hpp; src:src/ui/settings/catalog.cpp; wiki:Menu-Map !#}
The menus and panels of the {{ board.label }}, as trees. The build of this manual reads them out of the
firmware, so they show OpenOSC {{ version }} exactly: each row by the name on the screen, and what the row offers.

A few panels are not in the trees, because the firmware builds them where the build of this manual cannot
read their rows. A row that opens one of them is in its tree, and the panel behind it is described elsewhere:

{{ panels_elsewhere() }}

| In the tree | Means |
|---|---|
| `[A | B]` | The row is a choice between the values listed |
| `[Off | On]` | The row is a switch |
| a number | The row holds a number that you step up or down |
| action | The row does something when you press {{ key("MENU") }}; some ask a question first |
| `→` | The row opens another page, shown indented below it |
| `→ (the X tree)` | The row opens a page that is a tree of its own, named X |
| `→ (in the X tree)` | The row opens a page that is one of the pages of the tree X |
| shown, not set | The row only shows a value |
| with ...: | Rows the panel has only with that choice made in its first row |
| (not with ...) | The row is not on the panel when the first row has one of the choices named |

### Settings

Hold {{ key("MENU") }} for about a second, on the oscilloscope, the multimeter or the generator screen, to open
Settings. In USB Remote the first hold leaves Remote; hold it again for Settings. The {{ ref("settings", "Settings") }}
chapter follows this tree row by row.

{{ settings_tree() }}

For what each row does, see its own section in the {{ ref("settings", "Settings") }} chapter, and the
{{ ref("calibration/how", "Running the calibrations") }} section for the calibration procedures.

### Oscilloscope

{{ key("F4") }} opens the {{ says("ANALYZE") }} list. Its first rows open the other panels, and the rest are
actions. {{ ref("tour/panels", "How every menu works") }} shows how to move in a panel.

{{ panel("scope/analyze") }}

The Channel panel, for the channel whose card is selected. See
{{ ref("scope-controls/vertical", "Volts per division") }}.

{{ panel("scope/channel") }}

The Trigger panel. What it offers depends on the trigger type in its first row. See
{{ ref("scope-trigger/edge", "The edge trigger") }} and {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}.

{{ panel("scope/trigger") }}

{{ says("Display") }} is a list. Its first row, {{ says("View") }}, chooses the kind of view. The other rows are pages of their own, among them {{ says("Layout") }} and {{ says("Colors") }}:

{{ panel("scope/display") }}

{{ says("Measurements") }} and {{ says("Acquisition") }}:

{{ panel("scope/measurements") }}

{{ panel("scope/acquisition") }}

{{ says("Waveform clone") }}, a row of {{ says("ANALYZE") }}, opens this panel. See
{{ ref("scope-measure/waveform-clone", "Waveform clone: replay a captured signal") }}. Its first row says what waveform
was made, or why none was. The build reads the panel without a signal, so the tree shows that row as
{{ says("No record: capture a signal first") }}.

{{ panel("scope/waveform-clone") }}

{{ says("Colors") }} is the page of Display that sets the colours of the screen. It opens this panel:

{{ panel("scope/colors") }}

The Decoder panel. Its first rows choose the protocol. The rows of each protocol are on its Protocol settings page, and its thresholds are on Thresholds. See
{{ ref("scope-decode/what-decoding", "What a decoder does") }}.

{{ panel("scope/decoder") }}

### Multimeter

A short press of {{ key("MENU") }} on the multimeter screen opens {{ says("MEASUREMENT") }}; a hold opens Settings
instead. Its rows do not fit on one screen: press {{ key("↓") }} to go down, page by page, while {{ says("More ↓") }}
shows at the foot. The rows below are in the order you meet them. The chapters
{{ ref("dmm-tools", "Getting more from a reading") }} and
{{ ref("dmm-functions", "Every multimeter function") }} explain the rows.

{{ panel("meter/measurement") }}

Several of its rows open pages of their own: Logging, Statistics, Alerts, Temperature, Appearance and Function keys. {{ says("Hold") }} has the same rows for each mode:

{{ panel("meter/hold") }}

{{ says("Voltage warning") }} is one row of Alerts, and {{ says("Session log") }} is one row of Logging. Their panels:

{{ panel("meter/voltage-warning") }}

{{ panel("meter/session-log") }}

{{ says("Appearance") }} opens this panel:

{{ panel("meter/appearance") }}

{{ says("QC check") }} opens this panel. See {{ ref("dmm-tools/qc-check", "Sort parts with a pass/fail check") }}.

{{ panel("meter/qc") }}

The 4-20 mA loop is a row of the root. It is not shown when its F4 switch is off:

{{ panel("meter/current-loop") }}

### Signal generator

The generator has a Wave panel and a Params panel. What each offers depends on the wave shape. See
{{ ref("generator/waveforms", "Waveform and frequency") }}.

{{ panel("generator/wave") }}

{{ panel("generator/parameters") }}

{% if board.id == "zt703s" %}The ZT-703S has a Sweep / Burst page as well:

{{ panel("generator/program") }}

{% endif +%}

### Recovery

Recovery has its own screens. It opens when the instrument starts with {{ key("F2") }} held, or from
{{ menu("Settings", "Files & USB", "Recovery / USB files") }}. Its screens are described in
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.
