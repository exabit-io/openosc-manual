{#! sources: wiki:Mod-Larger-NOR-Flash (the whole page, last changed 22 November 2026); wiki:Hardware-Mods (the status table); wiki:Recovery (Hold F2; FORMAT EXTERNAL DISK); wiki:Files-on-the-Device; src:src/storage/nor_probe.cpp (the chip's ID, SFDP, sizes, refusals); src:src/storage/spi_bus.cpp (the bus the chip is on, and its select line); src:include/openosc/storage/layout.hpp (the folders on the chip); src:src/recovery/fat_screens.cpp (the format screen); src:src/main.cpp (F2 at switch-on); board:inside (pins, for the processor's leads) !#}
The project has a page for the job, and it says that the work is
in progress: its author is testing a 64 MB chip, and "this section will be updated with the results"
(`wiki:Mod-Larger-NOR-Flash`). The page was last changed on 22 November 2026, and it gives no result yet.

How the chip is changed is in {{ ref("mods/flash-change", "Change the storage chip") }}.

### What the chip holds

The instrument keeps its files on a **NOR flash** chip of 16 MiB. A MiB is $1024 \times 1024$ bytes. NOR flash is a memory
that keeps what is written in it when the power is off. It is written and erased in blocks, and the erase block here
is a **sector** of 4 KiB. The instrument reaches the chip over a **SPI** bus, a serial link of a few wires that the
firmware uses for this chip (`wiki:Mod-Larger-NOR-Flash`; `src/storage/nor_probe.cpp`).

Every OpenOSC file on that chip lives under one folder, `/openosc`. Twelve folders sit under it: the update files
(`UPDATE`), the backup of the factory boot (`BACKUP`), the settings (`SETTINGS`), the settings copy (`SETCOPY`), the
screen's theme (`UI`), the calibration files (`CALIBRATION`), the screenshots (`SCREENSHOTS`), the saved waveforms
(`CAPTURES`), the decoded events (`DECODE`), the frequency response runs (`FRA`), the arbitrary waveforms for the
ZT-703S generator (`AWG`) and the logs (`LOGS`) (`include/openosc/storage/layout.hpp`). The files are kept in a **file system**, which is the table that says
where each file is on the chip. The one the instrument uses is FAT.

What does not live on that chip is the firmware, Recovery and the built-in calibration. They stay in the processor's
own internal flash, so the device still starts with a blank chip (`wiki:Mod-Larger-NOR-Flash`, "Before you replace the
chip").

### Which chips the firmware accepts

At every start-up the firmware reads the chip's **JEDEC ID**, three bytes that the chip gives when it is asked. The
first byte is the maker's code. The second says the kind of memory, and the third gives the size as a power of two.
If the chip also has an **SFDP** table, which is a table of the chip's own parameters, the firmware takes the size from
that table (`src/storage/nor_probe.cpp`, lines 21 to 55 and 57 to 74).

The firmware accepts a chip in these cases:

- **With an SFDP table:** its size is from 4 MiB to 256 MiB, and it has the 4 KiB sector erase, command `0x20`.
- **Without one:** its maker's code is one of `EF`, `C8`, `C2`, `20`, `1C` or `85`, its memory type is `20`, `40` or
  `60`, and its size code is from `16` to `1C` in hexadecimal. That is 4 MiB to 256 MiB.
- **Above 16 MiB, in either case:** the firmware switches the chip to four-byte addresses, because three bytes cannot
  reach past 16 MiB. It does this only for a maker whose code is in the list above. Any other maker is refused with
  **UNVERIFIED NOR 4 BYTE MODE** (`src/storage/nor_probe.cpp`, lines 75 to 83).

A chip that fits none of these is refused. The firmware reports **UNSUPPORTED NOR ID OR GEOMETRY**, or
**UNSUPPORTED SFDP GEOMETRY** when the chip has an SFDP table that the firmware does not accept
(`src/storage/nor_probe.cpp`, lines 68 to 72).

### The state of the work

The project's status table gives this mod the state "Testing a 64 MB version" (`wiki:Hardware-Mods`). The mod's own page
says the same, and its last change is dated 22 November 2026. We have not tested a larger chip. The firmware's checks
above say which chips it accepts. They do not say that a chip works.
