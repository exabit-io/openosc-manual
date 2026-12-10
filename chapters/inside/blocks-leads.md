{#! sources: board:inside; board:observed.storage_page; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; src:include/openosc/settings/run_mode.hpp; src:boards/zt706s.json; src:platformio.ini; src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:src/platform/board.cpp; src:src/platform/clocks.cpp; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:include/openosc/acquisition/ranges.hpp; src:src/application/bode.cpp; src:src/instrument/poll.cpp; src:src/instrument/data_access.cpp; src:src/acquisition/capture.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/trigger_gate.cpp; src:src/measurement/dmm/uart_dma.cpp; src:include/openosc/measurement/dmm/packet.hpp; src:include/openosc/measurement/dmm/meter_commands.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/control_bits.hpp; src:include/openosc/generator/frame_codec.hpp; src:include/openosc/generator/module_link.hpp; src:docs/AWG.md; src:src/display/panel.cpp; src:include/openosc/display/display.hpp; src:src/platform/input.cpp; src:src/storage/spi_bus.cpp; src:src/storage/nor_probe.cpp; src:src/ui/settings/information.cpp; src:src/recovery/screens.cpp; src:src/platform/battery_monitor.cpp; src:include/openosc/power/battery.hpp; src:src/usb/pcd_init.cpp; wiki:Mod-FPGA-and-Fast-ADC; wiki:Mod-Larger-NOR-Flash; wiki:Supported-Devices !#}
The drawing in {{ ref("inside/blocks", "How the parts work together") }} names the processor's leads block by block. The table lists every lead it names once, under the block and the peripheral that use it.

{{ blocks_table() }}

Table: The processor's leads that the drawing names. The names are the firmware's. The numbers are ST's for the 100-lead package (data sheet DS13196 Rev 7, Table 7): we did not check any of them against our board, and no lead was tied to anything with a meter. The source column names the firmware's files.

### The control word, bit by bit

The processor loads the control word into a register through three of its leads, one bit after another, bit 15 first (control_latch.cpp:31 and :40-50). While a word is shifted in, the register's outputs, including the power-hold bits, ripple (control_latch.cpp:9-10); the source keeps a shift short for that reason, and because every shift disturbs the instrument's supply, a word that has not changed is never sent again. After the sixteenth bit the code sets lead PE3 and clears it. The firmware writes the words of the first table below.

{{ blocks_word("words") }}

Table: The words the firmware writes to the control word. The values are read from the firmware's source each time this manual is built, and the lines are in the last column.

The second table gives each bit as the code sets it. It names a bit where the source names it and quotes what the source says of it; it does not say what a bit does on the board. For bit 10 the source says its electrical role is not established, and for bit 9 it gives no name.

{{ blocks_word("bits") }}

Table: The control word, bit by bit, bit 15 first. Each row names the lines of the firmware's source that it rests on.

Bits 0 to 2 (CH1) and 3 to 5 (CH2) hold the channel's range code, three bits, one code for each range of the firmware's table. Bit 6 (CH1) or bit 7 (CH2) is set, while that channel is on, for the ranges marked 1 below.

{{ blocks_word("codes") }}

Table: The range codes of the control word, for each range of the firmware's table, in volts per division, as the source gives them. A bit set for a range is written as 1. In the interleave, with the range boost on, the range the firmware writes for CH1 is one step above the one set, up to the highest range (physicalRange in frontend.hpp); the boost exists only within the interleave.

### What else the drawing shows

The processor. Its top is blank, so the drawing names it as the firmware is built: an STM32H7B0. The About page prints that name from the build, not from the chip.

The ADC. The firmware speaks of "the ADCs" and the wiki of one dual-channel ADC, and we did not read its marking on the board, so the drawing says neither one nor two: it shows two lanes of eight bits, CH1 and CH2, and two clock lines. The sample clock is the core clock divided by two or four, depending on the performance setting.

The control word. Its bits are in the tables above, with what the source says of each: the front end's range and channel bits, bit 13 (MeterPower), the power hold and the generator's bit 10.

The external flash. The firmware reads the chip's identity when it starts, and you can read it:
{{ menu("Settings", "Device", "Storage") }}, on the {{ row_page("settings/device/storage") }} page of the Device list, shows it
as JEDEC followed by six hexadecimal digits, and the main menu of {{ ref("troubleshooting/recovery-screens", "Recovery") }}
shows it after NOR:. It names the chip on that bus. It does not say which package on the board that is.

{% set nor = board.observed.storage_page %}
On one ZT-706S the Storage page read {{ nor.external_nor }} of external NOR and the JEDEC code {{ nor.jedec }}; the firmware
version was not recorded. The six digits are three bytes: the manufacturer ({{ nor.jedec[0:2] }}), the type
({{ nor.jedec[2:4] }}) and a capacity code ({{ nor.jedec[4:6] }}). A chip with a table of its own gives its size by that
table. A chip without one gives it by the last byte, as a power of two: {{ nor.jedec[4:6] }} in hexadecimal is
{{ nor.jedec[4:6] | int(base=16) }}, and 2 to that power, counted in bytes, is
{{ (2 ** (nor.jedec[4:6] | int(base=16))) // 1048576 }} MiB, the size the page showed. We name no maker from the
first byte.

Charging and the cell. The firmware reads three lines: the cell's voltage, the charge status and the external-power status.
What we know of the charging part on our board is in {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}.

### How far the firmware's statement goes

The file that names the two pins of this board, the power key and the charge status (zt706s.hpp), says of itself: "Not yet run on hardware." The wiki says of the
ZT-706S: "Runs on users' units; many features untested on this model." One ZT-706S of ours ran OpenOSC
{{ board.observed.on_firmware }}. So the drawing is what a firmware that starts on this board sets up. It does not say
that each line was tried.

Two markings on the board come close to a name in a source. The part marked
{% for part in board.inside.parts if part.id == "meter-chip" %}{{ part.marking }}{% endfor %}, where the firmware names the
meter's controller DTM0660. The source does not mention the last letter. The part marked 4086B is where the project's page names ME4086B, and we have not confirmed it. The ADC's name, MXT2088, comes from the firmware
and the wiki, and we have not seen it on the board. For every other marking,
{{ ref("inside/parts", "What is on the board") }} says "not established" unless a source says what the part is.
