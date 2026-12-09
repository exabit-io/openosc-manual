{#! sources: board:inside; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; src:include/openosc/settings/run_mode.hpp; src:boards/zt706s.json; src:platformio.ini; src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:src/acquisition/capture.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/trigger_gate.cpp; src:src/measurement/dmm/uart_dma.cpp; src:include/openosc/measurement/dmm/meter_commands.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/control_bits.hpp; src:docs/AWG.md; src:src/display/panel.cpp; src:src/platform/input.cpp; src:src/storage/spi_bus.cpp; src:src/storage/nor_probe.cpp; src:src/ui/settings/information.cpp; src:src/recovery/screens.cpp; src:src/platform/battery_monitor.cpp; src:src/usb/pcd_init.cpp; wiki:Mod-FPGA-and-Fast-ADC; wiki:Mod-Larger-NOR-Flash; wiki:Supported-Devices !#}
This section is about how the parts are joined. It has two kinds of answer, and it keeps them apart. One is what the
firmware's source says the processor is connected to. The other is a few joints that could be followed by eye on
photographs of the board. It is not a schematic. A full schematic needs measurements on the board, and it is not in
this edition. Everything here about the board's wiring is about {{ board.inside.seen }}, whose main board is marked
{{ board.inside.board.revision }}. Another unit, or another board revision, may differ.

Nothing in this part asks you to take measurements. Nothing here is a reason to open the instrument, and none of it
tells you where to put a probe: no step in this manual powers an opened instrument or touches a pad with a probe.

### What the firmware says about the connections

The firmware's source says how the processor reaches each block of the instrument: which serial port, which bus, which
pins. The drawing below shows that. It is our own drawing, and nothing of the manufacturer's was used. Each box and each
line in it comes from a line of the source that the table under it names.

{{ blocks("Our own drawing of how the firmware connects the processor to the other blocks of a ZT-706S, from the firmware's source and its wiki (the table below names the files); not traced on the board, not measured.") }}

Read the drawing this way:

- A solid outline is a part that the source names by its type number: the meter's controller (DTM0660) and the ADC (MXT2088).
  A dashed outline is something the source names only by what it does. The source does not say which part that is, and
  the drawing does not guess.
- An arrowhead shows which way the source moves data, and a line with one at each end moves data both ways. A dashed
  line is stated in the source, but what it does electrically is not.
- The source names links from the processor to blocks. It does not name packages on the board. A box in the drawing is a
  block of the firmware, not a part that someone found on the board.

### How the firmware connects the processor to each block

The table gives the processor pins that the source sets for each link, and the files of the source that set them. The
source gives no direction for a pin, except that USART3 has a transmit pin and a receive pin, so the table gives none
either.

{{ blocks_table() }}

### What the drawing shows

The processor. Its top is blank, so the drawing calls it what the firmware is built for: an STM32H7B0. The About page prints
that name from the build, not from the chip, so it does not identify the processor.

The signal path. The CH1 and CH2 inputs go through the front end to the ADC. The source puts the relays, the coupling and
the offsets in that path, and the trigger comparators and the trigger level in the same box. The ADC is named in a comment
in the firmware and on the wiki, and its marking was not read on the board. The firmware speaks of "the ADCs" and the wiki
of one dual-channel ADC, so the drawing says neither one nor two: it shows two lanes of eight bits, CH1 and CH2, and two
clock lines.

The meter. The firmware calls the multimeter's controller DTM0660. It talks with the processor over UART5, in packets of 18
bytes, and one bit of the control word switches its supply.

The generator. The processor sends the generator module its waveform over USART3, in frames of 512 bytes, and the module
answers each frame with a checksum byte. No source says what the module is made of. The firmware keeps bit 10 of the control
word set for it: without that bit the module's output disappeared while the multimeter was in use, and the firmware's note
says the bit's electrical role is not established. That is why its line is dashed.

The control word. It is a 16-bit register outside the processor, loaded on three pins, and the source calls its clock "the
external shift clock". Its bits set the range and the channels in the front end, switch the meter's supply, carry the
generator bit and hold the power on. The source does not say which bits it means by "both power-enable bits", so the power
hold has a line and no bit number.

The external flash. The firmware reads the chip's identity when it starts, and you can read it:
{{ menu("Settings", "Device", "Storage") }}, on the {{ row_page("settings/device/storage") }} page of the Device list, shows it
as JEDEC followed by six hexadecimal digits, and the first screen of {{ ref("troubleshooting/recovery-screens", "Recovery") }}
shows it after NOR:. It names the chip on that bus. It does not say which package on the board that is.

Charging and the cell. The firmware reads three lines: the cell's voltage, the charge status and the external-power status.
The charger is in {{ ref("opening/cell", "Replace the cell") }}, because no source says which charger a given board carries.

### How far the firmware's statement goes

The file that holds the pin assignments, zt706s.hpp, says of itself: "Not yet run on hardware." The wiki says of the
ZT-706S: "Runs on users' units; many features untested on this model." The instrument that was photographed ran OpenOSC
{{ board.observed.on_firmware }}. So the table is what a firmware that starts on this board sets up. It does not say
that each line was tried.

Only one marking on the board is named by a source:
{% for part in board.inside.parts if part.id == "meter-chip" %}{{ part.marking }}{% endfor %}, which the firmware calls
DTM0660. The ADC's name, MXT2088, comes from the firmware and the wiki, and nobody has seen it on the board. For every
other marking, {{ ref("inside/parts", "What is on the board") }} says "not established" unless a source says what the part
is.

### What can be followed on the photographs

These joints were {{ board.inside.traced.how }}. A copper area that looks joined may not be joined, and a joint that looks
sound may not carry current: no one checked any of them with a meter. Left and right are as seen with the battery side up
and the jacks at the bottom. Three joints could be followed:

- The 10A jack: {{ board.inside.traced.a_jack_to_fuse }}.
- The fuse along the bottom edge: {{ board.inside.traced.fuse_to_bare_wire }}.
- The mAuA jack: {{ board.inside.traced.ma_jack_to_fuse }}.

{{ photo("inside-jack-end-wire", "Traced on photographs of one board, not measured: the jack end of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", seen from the battery side. Numbers 1 to 5 are explained below the picture.") }}

In this picture, mark 1 is the printed word COM. Mark 2 is the bare wire. Mark 3 is the copper under the left-hand clip of
the fuse, where the wire is soldered. Mark 4 is the fuse that lies along the bottom edge. Mark 5 is the copper under its
right-hand clip.

{{ photo("inside-ma-strip", "Traced on photographs of one board, not measured: the same board near the mAuA and 10A jacks. Numbers 1 to 4 are explained below the picture.") }}

In this picture, mark 1 is the hooked tab of the jack marked mAuA. Mark 2 is the strip of bare copper in a row of slots.
Mark 3 is the lower clip of the fuse that stands at the right edge. Mark 4 is the metal lug that runs from the screw of
the 10A jack to the copper under the right-hand clip of the fuse that lies along the bottom edge.

Read from these photographs, the fuse that lies along the bottom edge is the one marked
{{ board.inside.fuses.a_jack.marking }}, and the one that stands at the right edge is marked
{{ board.inside.fuses.ma_jack.marking }}. The owner has not confirmed which fuse is which, and
{{ ref("opening/fuse", "Replace a fuse") }} does not depend on it.

What was not followed, and so is in neither the drawing nor the list above:

{% for item in board.inside.traced.not_followed +%}
- {{ item }}
{% endfor %}
