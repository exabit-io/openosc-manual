{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (First-time USB installation; Wiring; ESP32-S3 SuperMini on the ZT703S and ZT706S); src:src/esp32/README.md (the table of release files; Build and install; Use from the instrument); src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/main/portal_page.hpp (the Access point password form); src:src/application/companion/menu.cpp (the AP password row); src:include/openosc/companion/protocol.hpp (the default password); wiki:USB-and-Remote-Mode (the instrument's USB port is not isolated) !#}
{#! open: We have not loaded a Wireless Module. Both esptool forms below are the sources' own. They disagree on the esptool version and on the command's spelling, and we have run neither. !#}
{% if board.inside is defined %}**We have not loaded a module.**{% else %}**We have not opened a ZT-703S, and we have not loaded a module.** The project's status table says that its C3 module was hardware tested on a ZT-703S, and that the ZT-706S build was only checked (`wiki:Hardware-Mods`). Nothing in the steps below depends on which instrument the module goes to.{% endif %} What follows is the project's own procedure, from its wiki and its README, written
out here so that the job needs neither of them. One file serves both instruments: the same image works on the ZT-703S and the
ZT-706S for a given chip (`src/esp32/README.md`, line 3). The chip decides which file you take.

**The one rule that matters most: load the module alone.** Load it by its own USB socket, before any wire from it goes
to the instrument. Nothing is soldered yet, and the instrument is not connected to anything. Once a wire joins the
module to the instrument, the module's USB socket must stay unplugged. The reason is below.

### What you need

- A computer, and a USB data cable for the module (the wiki's words). A cable that carries power only does not show the
  module to the computer.
- Python 3.10 or newer, and the program **esptool**. It writes a file into the flash memory of the module's chip
  (`wiki:Mod-ESP32-C3-Wireless-Module`, "What you need").
- The release file for your module's chip. Each release has two ZIP files, one per chip:
  `OpenOSC-ESP32-S3-v{{ version }}.zip` for the ESP32-S3 SuperMini, and `OpenOSC-ESP32-C3-v{{ version }}.zip` for the
  ESP32-C3 SuperMini (`src/esp32/README.md`, lines 5 to 8). Take the ZIP from the project's release page for
  v{{ version }}.
- The file inside that ZIP that is named for the first installation. For the S3 it is `esp32s3-addon-v{{ version }}.bin`;
  for the C3 it is `esp32c3-addon-v{{ version }}.bin` (`src/esp32/README.md`, lines 53 to 55). It holds the chip's
  bootloader, the partition table, the module's program and its Recovery. The other two files in the ZIP are for later
  updates, and you do not use them now (lines 56 and 57).

A module accepts only the application and Recovery files built for its own chip (`src/esp32/README.md`, line 10).

### Keep the module alone while you load it

The sources give a rule for the module's USB socket and not the reason for it:

> Never plug a USB cable into the SuperMini while it is connected to the instrument.
> (`wiki:Mod-ESP32-C3-Wireless-Module`, Wiring)

Our reading of the wiring is this. The module's power pin (3V3 on the C3, B+ on the S3) and its GND pin are wired to
the instrument's own supply and ground, and the instrument's USB port is not isolated from its measurement inputs
(`wiki:USB-and-Remote-Mode`; {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). So a computer plugged
into the module's socket would tie its own supply and ground to the instrument through the module's wires. We have not
measured that. The socket is used only before the wiring, and then the instrument is switched off and disconnected. The
README also says to disconnect the module from the instrument before its USB cable goes in (`src/esp32/README.md`, line 61).

### Enter the bootloader and write the file

The module starts in its normal program. To write a new one, it must first start in its **bootloader**: a small
program that waits for a computer and writes the file. Put it there with the module's two buttons:

1. Connect the module, alone, to the computer by its USB socket.
2. Hold **BOOT**. The wiki names the pin: **GPIO0** on the S3, **GPIO9** on the C3. A pin is one of the chip's
   connections, and GPIO means a pin that the program can switch on or off.
3. While BOOT is held, press and release **RESET**, then release **BOOT**.
4. Find the module's serial port: the wiki gives `/dev/ttyACM0` on Linux and `COM3` on Windows as examples
   (`wiki:Mod-ESP32-C3-Wireless-Module`, First-time USB installation). Use the one your computer shows for the module.
5. Run esptool with the file, as below. It writes the file at address `0x0`, which is the start of the flash memory.

The sources give two forms of the command, and they do not agree. Use the one that matches the esptool you installed.

**Form 1, the wiki's (esptool 5).** The wiki's C3 block, which is written with a virtual environment so that the
program stays apart from the rest of the computer:

```
python3 -m venv .venv
.venv/bin/python -m pip install "esptool>=5,<6"
.venv/bin/python -m esptool --chip esp32c3 --port /dev/ttyACM0 --before no-reset write-flash 0x0 "esp32c3-addon-v{{ version }}.bin"
```

On Windows the wiki gives the same steps in PowerShell, with `py -3`, `.\.venv\Scripts\python.exe` and `COM3`
(`wiki:Mod-ESP32-C3-Wireless-Module`). For the S3 the wiki gives only the instruction to use `--chip esp32s3` and to
flash the USB image at `0x0`, and no block. So the S3 command is this form with `--chip esp32s3`, the S3 port and the
S3 file. That is our reading of the wiki's line, not a block the wiki prints.

**Form 2, the README's (esptool 4.x).** The README gives the command with the development output paths, which are the
build's own file names. Put the release file's name in their place:

```
esptool.py --chip esp32s3 --port <port> write_flash 0x0 esp32s3-addon-v{{ version }}.bin
```

For the C3 the README's command is the same with `--chip esp32c3` and `esp32c3-addon-v{{ version }}.bin`
(`src/esp32/README.md`, lines 63 to 66).

Both forms write the complete initial image. You do not set the flash mode yourself: the file already names it, DIO at
80 MHz with a 4 MiB flash size (`src/esp32/README.md`, line 68).

When esptool has finished and verified the file, release BOOT if it is still held, and press RESET briefly. The module
may now go to sleep and disappear from the computer until the instrument wakes it (`wiki:Mod-ESP32-C3-Wireless-Module`,
step 4).

What the computer shows after the load, the default password and the module's sleep are in
{{ ref("mods/wireless-first", "The module's first start, on its own") }}.

{{ ref("mods/wireless", "The Wireless Module: what it takes") }} says what the module is for and what it costs.
