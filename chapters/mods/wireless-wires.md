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
| Power for the module | B+ | 3V3, or 5V | VIN (S3 table), VDD (C3 table) | none |
| Ground | GND | GND | GND | none |

::: {.callout .jargon}
A **pad** is a patch of bare metal on a circuit board where a wire or a part is soldered. A **lead** of the processor is one of the metal legs of its package; the firmware names each by a letter and a number, such as PA13.{% if board.inside is defined %} {{ ref("inside/leads", "The processor's leads") }} lists them all.{% endif +%}
:::

TMS and TCK are the names the wiki gives to the processor's two programming wires, and SWDIO and SWCLK are the processor maker's names for the same two. The supply is the connection on which the sources differ: the S3 table brings it to a pad called VIN, the C3 table to one called VDD, and the C3's own supply must stay between 3.0 V and 3.6 V. {% if board.inside is defined %}{{ ref("mods/wireless-holes", "The four holes for the module") }} sets out what the sources give for its voltage and how you measure it on yours.{% else %}The wiki's first rule is to measure that voltage against ground, with the module disconnected and the instrument on, before you connect anything. The sources give figures from 3.0 V to 3.874 V and they disagree.{% endif %} {% if board.inside is defined %}A fifth wire, from the module's GPIO1 to a buzzer driver, is for the ZT-703S only: the diode tones it sounds exist on that model alone.{% else %}The project also describes a fifth wire, from the module's GPIO1 through an optocoupler and two resistors to the ZT-703S's buzzer driver. It is a second modification, of a circuit we have not opened, and we do not give it.{% endif +%}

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

