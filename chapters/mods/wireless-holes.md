{#! sources: board:inside (board.revision; measured.ground_hole, holes_v_on, holes_v_off, spring_to_usb_shell, spring_to_shield, spring_to_com_tab; cell.negative_end; pads); our photograph 4167 (the manual prints the two cuts wireless-holes-place and wireless-holes); wiki:Mod-ESP32-C3-Wireless-Module (the names of the four connections); src:src/esp32/README.md (the wiring table); src:src/application/companion/uart.cpp (the state the two leads are left in when the link closes, lines 136 to 140) !#}
{#! open: The four holes: the ground hole and the continuity readings from the cell holder's spring are in the board file and print from it. The voltages on the holes with the instrument on and off (holes_v_on, holes_v_off) are not measured and print "not measured" until they are. Which hole is TMS, TCK and VIN is still the print's order: no hole was traced to the processor on any photograph. !#}
{% set m = board.inside.measured %}
The module's four wires go to four holes on the board. This section finds them on yours and says what we know of each. What we say rests on {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}. Another unit or revision may print or place them otherwise.

### Where they are

Turn the board so that you look at the battery side, with the cell holder in view and the oscilloscope sockets at the top. At the right edge, beside the print **{{ board.inside.board.revision }}**, are two white outlined boxes, one above the other. The upper box has four lines of print: **TMS**, **TCK**, **VIN**, **GND**. The lower box holds four round holes in a column, level with the top end of the cell holder. Two parts with sixteen leads each lie beside the upper box.

{{ photo("wireless-holes-place", "The right edge of the battery side of one ZT-706S, board marked " ~ board.inside.board.revision ~ ". Mark 1 is to the left of the column of four holes.") }}

{{ photo("wireless-holes", "The same place, closer. Marks 1 to 4 are level with the four holes, from the top. The names are in the box above them." ~ (" On ours, the hole at mark " ~ m.ground_hole ~ " beeped to the cell's minus: ground." if m.ground_hole is not none else "")) }}

::: {.callout .jargon}
A **plated hole** is a hole through the board with a thin metal lining, joined to a **track**: a strip of copper on the board that works as a wire. A wire put through the hole and soldered is joined to the track.
:::

The names and the holes are in two boxes, and nothing on the board pairs them. By the order of the print, from the top, the holes would be TMS, TCK, VIN and GND. That is a presumption from the print. The wiki uses the same four names for the four connections. We traced none of the holes to the processor.

### Which hole is ground

**Ground** is the point that voltages on a board are measured from. On a board that runs from one cell it is usually the cell's minus; on ours, the readings below show what is joined to it.

{% if m.ground_hole is not none %}
On ours, hole {{ m.ground_hole }} from the top is joined to it{% if m.ground_hole == 4 %}, the hole that the order of the print gives to GND{% else %}, which is not the hole that the order of the print gives to GND{% endif %}.
{% else %}
We have not found out which of ours is ground, so the names above stand as print and not as checked.
{% endif +%}

To find it on yours, switch the instrument off, take the cell out ({{ ref("opening/cell", "Take the cell out") }}) and leave the back off. Set the second meter to continuity ({{ ref("dmm-first/continuity", "Find a broken wire") }}). First touch the two tips together: the meter must beep. Then put one tip on the cell holder's spring, which touches the cell's minus end, and the other on each hole in turn. A beep means a path of low resistance to the cell's minus. The voltage reading in {{ ref("mods/wireless-supply", "What the supply hole carries") }} is the second check: with the instrument on, the hole you took for VIN reads a supply voltage against ground. Whether it is the cell's voltage we have not measured.

{% if m.spring_to_usb_shell is none and m.spring_to_shield is none and m.spring_to_com_tab is none %}
We have not yet checked on ours whether the spring is joined to the soldered shield, to the metal shell of the USB socket or to the tab of the COM jack. Take the spring as the cell's minus and no more.
{% else %}
{% if m.spring_to_usb_shell is not none %}
On ours the spring {{ "beeped" if m.spring_to_usb_shell else "did not beep" }} to the metal shell of the USB socket.
{% endif %}
{% if m.spring_to_shield is not none %}
It {{ "beeped" if m.spring_to_shield else "did not beep" }} to the soldered shield on this side.
{% endif %}
{% if m.spring_to_com_tab is not none %}
It {{ "beeped" if m.spring_to_com_tab else "did not beep" }} to the tab of the COM jack.
{% endif %}
{% endif +%}

### Which hole is which

The print gives names, not a measurement. Two sets of readings tell the three holes that are not ground apart. Take both by the method of {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable. Before the cell goes in, clip the black lead on a metal that is joined to the cell's minus, as {{ ref("opening/live-ground", "Where the black lead goes") }} says, and leave it there. Then touch the one sleeved tip to each of the three other holes in turn. Two hand-held tips on neighbouring holes could meet across the supply. For the first, switch the instrument on, open {{ menu("Settings", "Wireless Module") }} and choose {{ says("Power") }}, the row of the panel and not the red key, with no module fitted. The link starts, gets no answer and gives up with {{ says("No reply") }}. When it closes, it sets the processor's lead PA13 to a pull-up and PA14 to a pull-down (the firmware's own settings, which we read in its source). Read the three holes then. For the second set, switch the instrument off, with the cell in, and read them again.

::: {.callout .jargon}
A **pull-up** is a weak connection from a lead to the supply, and a **pull-down** one to ground. Each holds a lead at a known level, high or low, while nothing else drives it.
:::

We expect from that: the hole for TCK reads near 0 V both times, and the hole for TMS reads high with the instrument on and near 0 V off. The supply hole reads the cell's voltage when the cell is in, with the instrument off, if it is wired straight to the cell. If it is switched with the instrument, it reads near 0 V off like the others, and you tell it from TMS by its figure: it follows the cell, and TMS stays at the processor's own supply.

{% if m.holes_v_on is none and m.holes_v_off is none %}
We have not measured ours, so we do not know that the print's order holds. Reading the supply hole is also the first step of {{ ref("mods/wireless-supply", "What the supply hole carries") }}.
{% else %}
{% if m.holes_v_on is not none %}
On ours, with the instrument on and {{ says("No reply") }} shown, the three holes that are not ground read {% if m.holes_v_on is string %}{{ m.holes_v_on }}{% elif m.holes_v_on is mapping %}{% for k, x in m.holes_v_on.items() %}hole {{ k }}: {{ x }}{{ "; " if not loop.last }}{% endfor %}{% else %}{{ m.holes_v_on | join("; ") }}{% endif %}.
{% endif %}
{% if m.holes_v_off is not none %}
With it off and the cell in, they read {% if m.holes_v_off is string %}{{ m.holes_v_off }}{% elif m.holes_v_off is mapping %}{% for k, x in m.holes_v_off.items() %}hole {{ k }}: {{ x }}{{ "; " if not loop.last }}{% endfor %}{% else %}{{ m.holes_v_off | join("; ") }}{% endif %}.
{% endif %}
{% endif +%}

The display side of the board prints a second set of four pads, **TCK**, **TMS**, **GND** and **3V**. We have not found out whether they join the four holes. If they do, they are the same wires, and a programmer on them would meet the module's wires all the same.
