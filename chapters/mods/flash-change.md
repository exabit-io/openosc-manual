{#! sources: wiki:Mod-Larger-NOR-Flash (Before you replace the chip; After the replacement); wiki:Recovery (Hold F2; FORMAT EXTERNAL DISK); wiki:Files-on-the-Device; src:src/storage/nor_probe.cpp (the refusals and the size the firmware takes); src:src/storage/spi_bus.cpp (the bus and its select line); src:src/recovery/fat_screens.cpp (the format screen); src:src/main.cpp (F2 at switch-on); board:inside (pins) !#}
{#! open: Where the storage chip sits on our board: not identified on our photographs (PLACES question d). The firmware's bus to it is known, and its four processor leads are printed below; the chip itself is not. !#}
{% if board.inside is defined %}This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.{% else %}This is work on the board, for a change you have decided to make. Work on a board out of curiosity can upset the instrument's calibration, and a slip can add a fault that was not there.{% endif +%}

We have not changed the storage chip of an instrument. The steps below are the project's, from its page, and the firmware's own screens and checks.

### Finding the chip

{% if board.inside is defined %}
We have not identified the storage chip on our board. Our photographs do not show it, and we do not name a part that we
have not found. What the firmware does say is this. It drives the chip over its SPI4 bus (`src/storage/spi_bus.cpp`).
That bus uses four of the processor's leads, and their numbers in ST's table for the 100-lead package are these:

{% for pin in board.inside.pins if pin.name in ["PE2", "PE4", "PE5", "PE6"] +%}
- {{ pin.name }}, lead {{ pin.lead }}: {{ pin.used_for }}.
{% endfor +%}

The firmware names none of them, but the setting it chooses (alternate function 5) fixes which of PE2, PE5 and PE6 carries
the clock, which the data in and which the data out: ST's table gives them (DS13196 Rev 7, Table 12, page 57). PE4 is the chip select, which the firmware sets itself, by software: high at start, low during
a transfer, high after. Lead 1 and the rest of
the processor's leads are found by the marks in {{ ref("inside/lead1", "Find lead 1 of the processor") }}, and
{{ ref("inside/leads", "The processor's leads") }} gives the others.

{{ package("Our drawing of the processor's package. Leads 1, 3, 4 and 5, drawn in red, are the four the firmware uses for the SPI4 bus to the storage chip. The chip itself is not identified on our board.", [1, 3, 4, 5]) }}


A reader can find the chip by continuity, with the cell out and the instrument switched off. Set the second meter to
ohms, and check the continuity from each of those four leads to each lead of a part on the board. A part
whose leads join those four processor leads is the chip, or the candidate for it. That is the method. We have not done
it, and we have not measured any of these connections. Check the meter and its leads first on a pair you know is joined: the two clips of an intact fuse, as
{{ ref("faults/board-parts", "The fuses and a diode, on the open board") }} describes. A reading of next to nothing there shows that the meter, its
leads and your way of holding them work; no reading there means the fault is in the meter or the leads, not the board.
{% else %}
We have not opened a ZT-703S, so we do not say where its storage chip sits, nor how to find it on the board. The steps
below, from the project's page, do not depend on the board.
{% endif +%}

So a replacement is specified like this. It is a SPI NOR flash chip, larger than 16 MiB and no larger than 256 MiB. It
has the 4 KiB sector erase, and its maker's code is in the list. Its supply voltage must match the old chip's. The
sources do not give that voltage, so read it from the old chip's marking and from the maker's data sheet for that
marking. It must have the same package as the old chip, so that it fits the same place on the board (our reading: a
chip is replaced by one that fits the same pads).

If the firmware refuses the new chip, put the old one back. The old chip is the one you know works. Keep it until the
new chip has been formatted and has held a full set of your files with no error. If the new chip is still refused, the
project's page asks for a report: name the chip and its JEDEC ID (`wiki:Mod-Larger-NOR-Flash`, the last line).

### Before you change the chip

First, while the instrument still runs: copy the whole `/openosc` folder off the chip, with everything in it: your settings, your calibration files, and whatever
else the instrument has written there (`wiki:Mod-Larger-NOR-Flash`, "Before you replace the chip"). Copy it the way
{{ ref("files/screenshots", "Copying them to a computer") }} describes for the screenshots folder. Check the copy on the
computer before you change anything. The files are lost because the chip is changed, not because of the format: they stay
on the old chip, which goes out with them, and the new chip starts empty.

{% if board.inside is defined %}Only then open it. The chip is soldered to the board, and a soldering iron needs the instrument open. So the
cell comes out before the iron is on, as {{ ref("opening/cell", "Take the cell out") }} says, and the USB cable is out and the instrument
switched off.{% else %}Only then open it. The chip is soldered to the board, and a soldering iron needs the instrument open. So the cell
comes out before the iron is on, as {{ ref("safety/battery", "Replacing the battery") }} says, and the USB cable is out and the instrument
switched off.{% endif %} With the cell in, a bridge of solder across two pads can short the cell's supply, and a
shorted lithium cell can catch fire.

The replacement itself is soldering on the open board, and this section gives no steps for it: we have not
changed a storage chip. What follows starts with the new chip soldered in, the joints looked
at under a magnifier, the cell back in and the instrument closed.

### After the replacement

1. Hold **F2** while you switch the instrument on. That opens Recovery (`src/main.cpp`, line 24; `wiki:Recovery`).
2. Select **FORMAT EXTERNAL DISK** and confirm. The screen asks "FORMAT EXTERNAL DISK?", warns that all files will be
   lost, and says that the factory, Recovery and application are kept. It also says to keep the power on until the
   format is complete (`src/recovery/fat_screens.cpp`, lines 36 to 40). Keep the power on until the screen says it is
   done.
3. Copy your files back over USB, to the same folders.
4. Open {{ menu("Settings", "Device", "Storage") }}. It shows the new size (`wiki:Mod-Larger-NOR-Flash`, step 4). Check that figure
   against the chip's own data sheet, for its marking. The firmware takes the size from the chip's SFDP table or from its
   JEDEC ID (`src/storage/nor_probe.cpp`), so a figure that differs from the data sheet means the chip's ID says something
   other than the data sheet does. Do not take the instrument's figure as right until you know which is wrong.

The format creates a new file system that uses the whole chip (`wiki:Mod-Larger-NOR-Flash`).

### When the chip is no longer wanted

The old chip is electronic waste. Take it to the place where your area accepts electronic waste, and do not put it in
the household bin. Our sources name no collection point, so the place is yours to find.

