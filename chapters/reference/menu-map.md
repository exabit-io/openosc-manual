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
| `→` | The row opens another page, shown indented below it or as a tree of its own |
| shown, not set | The row only shows a value |
| with ...: | Rows the panel has only with that choice made in its first row |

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

{{ says("Display") }} is a list of six pages:

{{ panel("scope/display") }}

{{ says("Measurements") }}, {{ says("Acquisition") }} and {{ says("Colors") }}:

{{ panel("scope/measurements") }}

{{ panel("scope/acquisition") }}

{{ panel("scope/colors") }}

The Decoder panel. The rows after the first five depend on the protocol. See
{{ ref("scope-decode/what-decoding", "What a decoder does") }}.

{{ panel("scope/decoder") }}

### Multimeter

A short press of {{ key("MENU") }} on the multimeter screen opens {{ says("MEASUREMENT") }}; a hold opens Settings
instead. Its rows do not fit on one screen: press {{ key("↓") }} to go down, page by page, while {{ says("More ↓") }}
shows at the foot. The rows below are in the order you meet them. The chapters
{{ ref("dmm-tools", "Getting more from a reading") }} and
{{ ref("dmm-functions", "Every multimeter function") }} explain the rows.

{{ panel("meter/measurement") }}

Four of its rows open pages of their own. {{ says("Hold") }}, which has the same rows for each mode:

{{ panel("meter/hold") }}

{{ says("Voltage warning") }}, {{ says("Appearance") }} and {{ says("Session log") }}:

{{ panel("meter/voltage-warning") }}

{{ panel("meter/appearance") }}

{{ panel("meter/session-log") }}

### Signal generator

The generator has a Wave panel and a Params panel. What each offers depends on the wave shape. See
{{ ref("generator/waveforms", "Waveform and frequency") }}.

{{ panel("generator/wave") }}

{{ panel("generator/parameters") }}

### Recovery

Recovery has its own screens. It opens when the instrument starts with {{ key("F2") }} held, or from
{{ menu("Settings", "Files & USB", "Recovery / USB files") }}. Its screens are described in
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.
