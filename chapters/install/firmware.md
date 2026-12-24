{#! sources: wiki:Installation; wiki:Updating; wiki:Recovery; src:src/recovery/screens.cpp; src:src/recovery/actions.cpp; src:src/recovery/controller.cpp !#}
{% set files = namespace() %}
{% for name in release_files %}
{% if board.name in name and name.endswith(".OSC") %}{% set files.firmware = name %}{% endif %}
{% endfor %}
Recovery now installs the OpenOSC firmware for you. The same steps update the firmware later.

In Recovery, {{ key("↑") }} and {{ key("↓") }} move through the menu, {{ key("MENU") }} takes the
highlighted choice and {{ key("F4") }} goes back. In a question with two answers,
{{ key("F2") }} takes the left one and {{ key("F3") }} the right one.

1. Start Recovery. It opens by itself when no firmware is installed. Later, hold {{ key("F2") }}
   while the instrument starts.
2. Connect the instrument to your computer. Recovery shows its storage as a USB drive.
3. Before you put anything on that drive, copy to your computer every file on it that you can read and want to
   keep. If a file you cannot replace will not copy, stop: add nothing to the drive, update nothing and ask in
   the project's [Discussions](https://github.com/bve/OpenOSC/discussions), as in {{ ref("install/empty-drive#save", "Save your files first") }}. A drive
   that looks empty or damaged is not ready for an update: see {{ ref("install/empty-drive", "If the drive looks empty") }}.
4. Now copy `{{ files.firmware }}` into the folder `/openosc/UPDATE/` on that drive.
5. Wait for the copy to finish, then eject the drive and wait until the computer says you can remove it.
6. On the instrument, choose {{ says("UPDATE FIRMWARE") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }} to confirm. The cable may stay plugged
   in.
7. Choose your file in the list and press {{ key("MENU") }}. Recovery checks it and, under
   {{ says("INSTALL FIRMWARE?") }}, shows its version and the size and CRC32 of the program inside it
   ({{ says("APP BYTES:") }} and {{ says("APP CRC32:") }}). They are not the file's SHA-256.
8. Press {{ key("F3") }} to confirm. Recovery writes and checks the firmware.
9. At {{ says("DELETE UPDATE FILE?") }}, press {{ key("F2") }} to keep the file or {{ key("F3") }} to
   delete it. {{ key("MENU") }} keeps it, because {{ says("KEEP") }} is highlighted.
10. At {{ says("UPDATE COMPLETE. START APPLICATION?") }}, press {{ key("MENU") }}. OpenOSC starts.

::: {.callout .jargon}
A **CRC32** is another kind of checksum. Recovery uses it to see that the file is complete.
:::

### First start

OpenOSC shows its logo for about a second while it starts, then the screen you will work with. Check which
version is installed: hold {{ key("MENU") }} to open Settings and choose
{{ menu("Device", "About") }}.

### What Recovery checks

Before it erases anything, Recovery checks the model, the checksum and the structure of the file. A
file for the other model, or a damaged one, is refused with {{ says("IMAGE REJECTED") }}. If an
update is cut off, for instance by a flat battery, Recovery still starts and you can simply do it
again.

### If something goes wrong

- **No `/openosc/UPDATE/` folder**, or Recovery says
  {{ says("UPDATE FOLDER ERROR. RUN CHECK / REPAIR FAT.") }}: see
  {{ ref("install/empty-drive", "If the drive looks empty") }}.
- **{{ says("NO .OSC/.BIN FILES. COPY FROM PC.") }}** The file is not in `/openosc/UPDATE/`. Copy it
  there and eject the drive again, as in steps 4 and 5.
- **{{ says("IMAGE REJECTED") }}**: check the model in the file name and the checksum.
  {{ ref("troubleshooting/recovery-screens", "Recovery") }} lists the other messages.

::: {.callout .try}
After OpenOSC starts, switch it off and on again. It should come straight up without Recovery.
Then switch it off, hold {{ key("F2") }} while it starts and look at the Recovery menu: you now know
the way back there. To leave it, choose {{ says("START APPLICATION") }} and press {{ key("MENU") }}. If it asks
{{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}. Then press {{ key("F3") }} at
{{ says("START APPLICATION?") }}.
:::
