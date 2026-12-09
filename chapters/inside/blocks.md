{#! sources: board:inside; board:observed.storage_page; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; src:include/openosc/settings/run_mode.hpp; src:boards/zt706s.json; src:platformio.ini; src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:src/acquisition/capture.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/trigger_gate.cpp; src:src/measurement/dmm/uart_dma.cpp; src:include/openosc/measurement/dmm/packet.hpp; src:include/openosc/measurement/dmm/meter_commands.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/control_bits.hpp; src:docs/AWG.md; src:src/display/panel.cpp; src:src/platform/input.cpp; src:src/storage/spi_bus.cpp; src:src/storage/nor_probe.cpp; src:src/ui/settings/information.cpp; src:src/recovery/screens.cpp; src:src/platform/battery_monitor.cpp; src:src/usb/pcd_init.cpp; wiki:Mod-FPGA-and-Fast-ADC; wiki:Mod-Larger-NOR-Flash; wiki:Supported-Devices !#}
This section is about how the parts are joined. It has two kinds of answer, kept apart: what the firmware's source says
the processor is connected to (this section), and a few joints followed by eye on photographs of the board
({{ ref("inside/traced", "What can be followed on the photographs") }}). Neither is a schematic: a full schematic needs
measurements on the board, and it is not in this edition. Everything here about the board's wiring is about
{{ board.inside.seen }}, whose board is marked {{ board.inside.board.revision }}. Another unit, or another board revision,
may differ.

Nothing here is a reason to open the instrument, and none of it
tells you where to put a probe: no step in this manual powers an opened instrument or touches a pad with a probe.

### What the firmware says about the connections

The drawing below shows how the firmware's source connects the processor to each block of the instrument. It is our own
drawing, and nothing of the manufacturer's was used. Each box and line comes from a line of the source, and the table
under it names the files.

{{ blocks("Our own drawing of how the firmware connects the processor to the other blocks of a ZT-706S, from the firmware's source and its wiki (the table below names the files); not traced on the board, not measured.") }}

Read the drawing this way:

- A solid outline is a part that the source names by its type number: the meter's controller (DTM0660) and the ADC
  (MXT2088). A dashed outline is something the source names only by what it does; the drawing does not guess which part.
- An arrowhead shows which way the source moves data, and a line with one at each end moves data both ways. A dashed
  line is stated in the source, but what it does electrically is not.
- The source names links from the processor to blocks, not packages on the board. A box is a block of the firmware, not a
  part that someone found on the board.

### How the firmware connects the processor to each block

The table gives the processor pins that the source sets for each link, and the files that set them. The source gives no
direction for a pin, except that USART3 has a transmit pin and a receive pin, so the table gives none either.

{{ blocks_table() }}

### What the drawing shows

The processor. Its top is blank, so the drawing names it as the firmware is built: an STM32H7B0. The About page prints that
name from the build, not from the chip.

The signal path. The CH1 and CH2 inputs go through the front end to the ADC. The ADC is named in a comment in the firmware
and on the wiki, and its marking was not read on the board. The firmware speaks of "the ADCs" and the wiki
of one dual-channel ADC, so the drawing says neither one nor two: it shows two lanes of eight bits, CH1 and CH2, and two
clock lines.

The meter. The firmware calls the multimeter's controller DTM0660. It talks with the processor over UART5, in packets of 18
bytes, and one bit of the control word switches its supply.

The generator. The processor sends the generator module its waveform over USART3, in frames of 512 bytes, and the module
answers each with a checksum byte. No source says what the module is made of. The firmware keeps bit 10 of the control word
set for it, because without that bit the module's output disappeared while the multimeter was in use. Its note says the
bit's electrical role is not established, which is why the line is dashed.

The control word. It is a 16-bit register outside the processor, loaded on three pins, and the source calls its clock "the
external shift clock". Its bits set the range and the channels in the front end, switch the meter's supply, carry the
generator bit and hold the power on. The firmware sets bit 12 at start and clears "both power-enable bits" at power-off
without saying which the second is, so the power hold's box carries no bit number.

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
{{ (2 ** (nor.jedec[4:6] | int(base=16))) // 1048576 }} MiB, the size the page showed. The manual names no maker from the
first byte.

Charging and the cell. The firmware reads three lines: the cell's voltage, the charge status and the external-power status.
The charger is in {{ ref("opening/cell", "Replace the cell") }}.

### How far the firmware's statement goes

The file that holds the pin assignments, zt706s.hpp, says of itself: "Not yet run on hardware." The wiki says of the
ZT-706S: "Runs on users' units; many features untested on this model." The instrument that was photographed ran OpenOSC
{{ board.observed.on_firmware }}. So the table is what a firmware that starts on this board sets up. It does not say
that each line was tried.

Only one marking on the board comes close to a name in a source: the part marked
{% for part in board.inside.parts if part.id == "meter-chip" %}{{ part.marking }}{% endfor %}, where the firmware names the
meter's controller DTM0660. The source does not mention the last letter. The ADC's name, MXT2088, comes from the firmware
and the wiki, and nobody has seen it on the board. For every other marking,
{{ ref("inside/parts", "What is on the board") }} says "not established" unless a source says what the part is.
