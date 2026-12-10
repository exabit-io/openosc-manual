{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the two wiring tables, as the page stood on 7 December 2026; "What you need"); wiki:Hardware-Mods; src:src/esp32/README.md (the wiring table); src:include/openosc/board/capabilities.hpp (diodeTones); board:inside (the print on the pads) !#}
{#! open: The four connections: the two tables are the project's. Nothing here was done on an instrument of ours. The supply pad is called VIN in the wiki's S3 table and VDD in its C3 table and in the README. !#}
{% if board.inside is defined %}
This section gives the wires as the project gives them. We have soldered none of them to the board we took apart. The holes they go to are in {{ ref("mods/wireless-holes", "The four holes for the module") }}.
{% else %}
This section gives the wires as the project gives them. We have not opened a ZT-703S, so we say nothing of where they go on its board.
{% endif +%}

### The four connections

Four wires join the module to the instrument. These are the project's two tables, which it gives for both instruments.

| What the wire carries | ESP32-S3 | ESP32-C3 | Pad the wiki names | Lead of the processor |
|:--------------|:-----|:-----|:-------------|:------|
| The instrument sends, and wakes the module | GPIO13 | GPIO4 | TCK (SWCLK) | PA14 |
| The module sends | GPIO12 | GPIO3 | TMS (SWDIO) | PA13 |
| Power for the module | B+, on the S3 board the wiki shows (the README gives 3V3) | 3V3, or 5V | VIN (S3 table), VDD (C3 table) | none |
| Ground | GND | GND | GND | none |

{{ wireless("wires", "The four wires as the project's two tables join them, drawn from the project's README and its wiki page. It shows the joins and says nothing of where the pads lie. We have wired none of them.") }}

::: {.callout .jargon}
A **pad** is a patch of bare metal on a circuit board where a wire or a part is soldered. A **lead** of the processor is one of the metal legs of its package; the firmware names each by a letter and a number, such as PA13.{% if board.inside is defined %} {{ ref("inside/leads", "The processor's leads") }} lists them all.{% endif +%}
:::

TMS and TCK are the names the wiki gives to the processor's two programming wires, and SWDIO and SWCLK are the processor maker's names for the same two. The supply is the connection on which the sources differ: the S3 table brings it to a pad called VIN, the C3 table to one called VDD, and the C3's own supply must stay between 3.0 V and 3.6 V. {% if board.inside is defined %}{{ ref("mods/wireless-supply", "What the supply hole carries") }} sets out what the sources give for its voltage and how you measure it on yours.{% else %}The wiki's first rule is to measure that voltage against ground, with the module disconnected and the instrument on, before you connect anything. The sources give figures from 3.0 V to 3.874 V and they disagree.{% endif %} {% if board.inside is defined %}The wiki wires a fifth lead, GPIO1, to the ZT-703S's own buzzer for its diode tones, which exist on that model alone. We do not give it.{% else %}The wiki wires a fifth lead, GPIO1, through an optocoupler and two resistors to the ZT-703S's own buzzer driver, for the diode tones that exist on that model alone. It is a second modification, of a circuit we have not opened, and we do not give it.{% endif +%}

### One power input only

The wiki's rule for both chips is to connect only one power input: wire one supply pad of the module and no other. For the S3 it says to use B+ as the module's only power input. The wiki's photograph of an ESP32-S3 on a ZT-706S shows the rule kept. {% if board.inside is defined %}In that photograph the module lies over the four holes, with its pads for GPIO12, GPIO13, 3V3 and GND on them in the order of the print. The pads for GPIO12, GPIO13 and GND are soldered. The 3V3 pad over the VIN hole has no solder, and a red wire runs from the VIN hole to B+. That is our reading of a photograph, and it names no test. {% else %}The photograph is of a ZT-706S, not of a ZT-703S: the module lies over the four pads, with the pads for GPIO12, GPIO13 and GND soldered, the 3V3 pad bare and a red wire to B+. {% endif %}A reader who solders all four pins would join the instrument's supply to the module's 3V3 pad as well as to B+. The wiki gives the rule without a reason. The reason we can see, which is ours, is that the 3V3 pad is a supply of the module's own, and two supplies joined together push against each other.

### What you need

- A Wireless Module with an ESP32-S3 or ESP32-C3 chip and at least 4 MB of flash, the memory that keeps its contents with the power off.
- A USB data cable, for loading the module before it is wired.
- A computer with Python 3.10 or newer, for loading it ({{ ref("mods/wireless-load", "Load the module before it is wired") }}).
- A soldering iron, solder, and short lengths of insulated wire.
- A second meter, with continuity, ohms and DC volts.
{% if board.inside is defined %}
- The tools of {{ ref("opening/before", "Before you open it") }}, to open the case.
{% endif +%}

::: {.callout .jargon}
**Soldering** joins two metal parts with solder, a metal that melts at a low temperature. The hot tip of the soldering iron heats the parts, the solder melts, runs between them and sets as a joint. **Flux** is a cleaning agent, usually inside the solder wire, that lets the solder spread over the metal.
:::

