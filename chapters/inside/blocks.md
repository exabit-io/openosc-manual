{#! sources: board:inside; board:observed.storage_page; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; src:include/openosc/settings/run_mode.hpp; src:boards/zt706s.json; src:platformio.ini; src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:src/platform/board.cpp; src:src/platform/clocks.cpp; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:src/acquisition/capture.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/trigger_gate.cpp; src:src/measurement/dmm/uart_dma.cpp; src:include/openosc/measurement/dmm/packet.hpp; src:include/openosc/measurement/dmm/meter_commands.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/control_bits.hpp; src:include/openosc/generator/frame_codec.hpp; src:include/openosc/generator/module_link.hpp; src:docs/AWG.md; src:src/display/panel.cpp; src:include/openosc/display/display.hpp; src:src/platform/input.cpp; src:src/storage/spi_bus.cpp; src:src/storage/nor_probe.cpp; src:src/ui/settings/information.cpp; src:src/recovery/screens.cpp; src:src/platform/battery_monitor.cpp; src:include/openosc/power/battery.hpp; src:src/usb/pcd_init.cpp; wiki:Mod-FPGA-and-Fast-ADC; wiki:Mod-Larger-NOR-Flash; wiki:Supported-Devices !#}
This section is about how the parts are joined. Its drawing gives three kinds of answer and keeps them apart: what the firmware's source says the processor is joined to; the joints at the jack end of the board that we followed by eye on photographs ({{ ref("inside/traced", "What can be followed on the photographs") }}); and the joints that we measured with a second meter, which appear in the drawing as each reading is taken. Everything here about the board's wiring is about {{ board.inside.seen }}, whose board is marked {{ board.inside.board.revision }}. Another unit, or another board revision, may differ. It is a block diagram, not a schematic: it says which blocks are joined, and a schematic would say which lead of which part is joined to which.

### How to read the drawing

A block diagram shows what an instrument is made of and which parts talk to which, and leaves out how each part is built. Each box is a block: one part, or one job that several parts do together. A line is a connection that carries a signal, a voltage that changes in a pattern that the other end understands. The grey box is the processor, the chip that runs the firmware. It reaches the rest of the board through peripherals, circuits inside the chip that are each built for one kind of job, and each peripheral reaches the board through leads.

::: {.callout .jargon}
**Lead.** One of the metal legs of a chip, which English-language data sheets call a pin. The processor here has 100.
:::

::: {.callout .jargon}
**Peripheral.** A circuit inside the processor built for one job, such as a timer, a serial link or a converter. It is joined to the outside through one or more leads.
:::

A row in a box reads: the peripheral in bold, the leads it uses, then what it does there. A lead is named as the firmware names it, a letter for its group (its port) and a number, as in PB12, and then, in brackets, by the number that ST, the maker of the chip, gives it in the 100-lead package. The numbers run round the chip from lead 1 ({{ ref("inside/lead1", "Find lead 1 of the processor") }}). Words used in the rows are in the glossary.

::: {.callout .jargon}
**Pull-up.** A resistor inside the processor, joined between a lead and the supply, so that the lead reads high until something pulls it low. The keys use it: the firmware takes a key lead that reads low as a pressed key.
:::

::: {.callout .jargon}
**Serial link.** Two leads, one for each direction, along which bytes are sent one bit after another. Its speed is given in baud, which here is bits a second: at 9600 baud a byte, with its start and stop bits, takes about a millisecond.
:::

How we know each line is in its style. A solid line is stated by the firmware's source, and an arrowhead shows which way the source moves data or drives the lead. A dashed line was traced by eye on photographs of one board: we followed copper with our eyes and measured nothing. A double line was measured once with a second meter on continuity: it is drawn for a beep, and a no beep is printed under the drawing instead. A line that ends in an open circle stops where we stopped following it, and nothing is claimed beyond. A solid outline is a part that a source names by its type (the ADC, the meter chip) or that we saw on the board; a dashed outline is a block that the source names only by what it does. No solid line was followed with a meter: it is what the firmware does that the drawing shows.

{{ blocks("Our own drawing of how the firmware connects the processor to the other blocks of a ZT-706S, and of the joints we traced at the jack end of one board. A solid line is stated by the firmware's source, a dashed line was traced on photographs, and a double line was measured with a second meter. Not a schematic; the table below names the files.") }}

### The jack end

The dashed lines at the foot of the drawing are the three joints that {{ ref("inside/traced", "What can be followed on the photographs") }} describes. The readings below were taken with a second meter on continuity, with the cell out, each once. A beep draws a double line. A no beep draws none, and means that the resistance was above that meter's threshold, not that the two points are isolated; the foot of the drawing prints those.

{% set joints = [("a_tab_to_fuse_clip", "the 10A jack's tab and the clip of its fuse"), ("ma_tab_to_fuse_clip", "the mAuA jack's tab and the clip of its fuse"), ("wire_end_to_com_tab", "the bare wire's upper end and the COM jack's tab"), ("ma_fuse_to_com_ohms", "the standing fuse's upper clip and the COM jack's tab, in ohms"), ("spring_to_usb_shell", "the cell holder's spring and the USB socket's shell"), ("spring_to_shield", "the cell holder's spring and the shield"), ("spring_to_scope_ground", "the cell holder's spring and the ground of the oscilloscope's sockets"), ("spring_to_com_tab", "the cell holder's spring and the COM jack's tab"), ("spring_to_jack_tabs", "the cell holder's spring and the tab of each of the four meter jacks"), ("spring_to_wire_end", "the cell holder's spring and the bare wire's upper end"), ("spring_to_fuse_clips", "the cell holder's spring and each clip of both fuses"), ("usb_shell_to_shield", "the USB socket's shell and the shield"), ("usb_shell_to_scope_ground", "the USB socket's shell and the ground of the oscilloscope's sockets")] %}
{% for key, words in joints +%}
- {{ words }}: {{ "not measured" if board.inside.measured[key] is none else ("beep" if board.inside.measured[key] is sameas true else ("no beep" if board.inside.measured[key] is sameas false else board.inside.measured[key] ~ " Ω")) }}
{% endfor %}
