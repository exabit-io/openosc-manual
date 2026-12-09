{#! sources: board:inside (measured.holes_v_on, holes_v_off, gauge_v_for_cell; cell.rest_v_seen; parts[charger].wiki_charge_voltage); wiki:Mod-ESP32-C3-Wireless-Module (the supply rules; the C3 range of 3.0 V to 3.6 V; the series diode of about 0.6 V; B+ as a pad for a single cell; the report it cites, GitHub issue 326, and a comment on it); src:src/esp32/README.md (the wiring table: "about 3.0 V"; "Switching off the instrument cuts power to the SuperMini"); src:include/openosc/power/battery.hpp (LowMv 3400, FullMv 4200, "an estimate, not a calibrated reading") !#}
{#! open: What the supply hole carries: not measured on our board when this was written. No source gives the supply range of an ESP32-S3 SuperMini's B+ pad or of either board's 5V input, and none names the maker of the module. The arithmetic assumes that the hole follows the cell, which is what we would expect and have not shown. The firmware's low-battery and full levels and the trim's bound print through constant() from battery.hpp. !#}
{% set m = board.inside.measured %}
{% set charger = board.inside.parts | selectattr("id", "equalto", "charger") | first %}
{% set low = constant("battery.low_mv") / 1000 %}
{% set full = constant("battery.full_mv") / 1000 %}
The module takes its power from one hole, the one the board prints **VIN**. Whatever that hole carries goes to the module, so its voltage decides how you wire the supply. This section sets out what the sources say, how to measure it on yours and how to check the reading.

### What the sources say

They disagree, and each is about a ZT-703S or names no board:

| Source | Figure |
|:---------------------------|:---------------------------|
| The README of the module's firmware | VDD "about 3.0 V" |
| A ZT-703S owner, cited by the wiki | 3.874 V at VDD |
| A comment on that report | about 3.8 V with no charger, 4.2 V with a USB charger in |

They cannot all describe one hole. We found no published reading from a ZT-706S.

{% if m.holes_v_on is none and m.holes_v_off is none %}
We have not measured ours.
{% else %}
Our readings are in {{ ref("mods/wireless-holes", "The four holes for the module") }}, with the hole they belong to.
{% endif +%}

### Measure yours

The method and its conditions are in {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable, one sleeved tip, the cell in last. Set the second meter to DC volts, on a range that reaches 5 V. Put the black tip on the ground hole and the red tip on the hole you take for VIN. Read it with the instrument on, and again with it off and the cell in. The second reading tells you whether the hole is live while the instrument is off. The README says that switching off the instrument cuts power to the module, and the wiki says it for the ESP32-C3 on its VDD route. Neither says it of VIN.

### Check the reading a second way

If the hole follows the cell, it reads what the cell reads. You can take the cell's voltage in two other ways:

1. Read the cell itself with the same meter, out of the instrument. Lay it on a dry surface that is not metal, and touch the black tip to its flat minus end and the red tip to its plus button, with the tips pointing apart. A tip that slips across the sleeve to the other end shorts the cell, so hold the probes by their bodies. We read {{ board.inside.cell.rest_v_seen }} on ours that way, and we do not know how full the cell was.
2. Read the instrument's own figure: choose volts under {{ menu("Display", "Battery") }} and read the top bar.{% if m.gauge_v_for_cell is not none %} On ours it read {{ m.gauge_v_for_cell }}, with the cell that read {{ board.inside.cell.rest_v_seen }}.{% else %} We have not compared it with a reading of the hole on ours.{% endif +%}

The firmware calls its figure an estimate, and lets you trim it by up to {{ constant("battery.trim_offset_mv") }} mV ({{ ref("settings/device/power/battery-offset", "Battery offset") }}). So take the meter's reading of the cell as the standard. If the hole reads within your meter's own accuracy of it, the hole follows the cell. A hole lower by a few tenths of a volt says a diode between the cell and the hole: a part that lets current pass one way and costs some voltage. A hole that stays steady as the cell runs down says a regulator, a circuit that holds its output at a fixed voltage.

### What follows, with the arithmetic

The firmware calls the cell low below {{ low }} V and full at {{ full }} V. If the hole follows the cell, it carries between those while the instrument runs. With a charger in it can carry more. The wiki lists two versions of the charger part, one that stops at {{ charger.wiki_other_charge_voltage }} and one at {{ charger.wiki_charge_voltage }}; {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says how to find which yours is.

The wiki holds the ESP32-C3's supply to 3.0 V to 3.6 V. The span from {{ low }} V to {{ full }} V is {{ full }} − {{ low }} = {{ (full - low) | round(1) }} V. Only 3.6 − {{ low }} = {{ (3.6 - low) | round(1) }} V of it, {{ ((3.6 - low) / (full - low) * 100) | round | int }} per cent, lies below 3.6 V. So the C3, joined to that hole directly, is above its range over the rest of the span. Through the wiki's series diode, a drop of about 0.6 V, the supply runs from {{ low }} − 0.6 = {{ (low - 0.6) | round(1) }} V to {{ full }} − 0.6 = {{ (full - 0.6) | round(1) }} V. It is under 3.0 V at the low end. Neither route keeps the C3 inside its range all the way.

The wiki's other routes are the C3's 5V input and the ESP32-S3's B+, which it describes as a pad for a single-cell battery. It gives no range for either. We do not know the range of your module, and no source we found names its maker. That is the one number this book cannot give you.

Choose by what you have. If you hold a range for your module that covers everything you measured, from the lowest cell voltage you will run to the full one, and up to {{ charger.wiki_charge_voltage }} if your charger is the higher kind, use the route that range belongs to. If you do not hold one, you do not yet have what the supply connection needs, and the choice that remains is not to fit the module yet: nothing else in this manual depends on it.
