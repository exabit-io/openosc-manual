{#! sources: wiki:Recovery; src:src/recovery/catalog.cpp; src:src/recovery/screens.cpp; src:src/recovery/controller.cpp; src:src/recovery/actions.cpp; src:src/recovery/volume.cpp; src:src/recovery/backup.cpp; src:src/recovery/fat_actions.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/format.cpp; src:src/recovery/disconnect.cpp; src:src/update/image.cpp; src:include/openosc/recovery/action.hpp; README.md (Storage journal); src:include/openosc/storage/block_journal.hpp; src:src/storage/block_journal.cpp; src:vendor/usb/Class/MSC/Src/usbd_msc_bot.c; release:v0.23.16; release:v0.23.20; release:v0.23.32; release:v0.24.0; src:src/usb/device.cpp; src:include/openosc/usb/host_probe.hpp; release:v0.24.4; src:src/storage/fat/directories.cpp !#}
Recovery installs firmware, shows you the drive and repairs the storage. It opens by itself when no firmware
is installed, or when you hold {{ key("F2") }} while the instrument starts. For how to install with it, see
{{ ref("install/recovery", "Step 1: install Recovery") }}.

::: {.callout .jargon}
**FAT.** The file system: the way the drive keeps its files, folders and free space. **CRC32** and **SHA-256** are
checksums: short numbers computed from a file, so a copy that differs from the original shows up.
:::

The **factory block** is the first 128 KiB of the processor's own memory. It holds the factory bootloader and this
unit's calibration and settings. Recovery never writes to it. See
{{ ref("install/back-to-stock", "Going back to the factory firmware") }}.

Keys: {{ key("↑") }} and {{ key("↓") }} move through the menu, {{ key("MENU") }} takes the highlighted choice,
{{ key("F4") }} goes back. In a question, {{ key("F2") }} takes the left answer and {{ key("F3") }} the right.
Some items write to the drive. Before you choose one, {{ ref("install/empty-drive#save", "Save your files first") }}: copy your files off it,
then eject it.

### The main menu

| Item | What it means | What to do |
| --- | --- | --- |
| {{ says("UPDATE FIRMWARE") }} | Lists the `.OSC` and `.BIN` files in `/openosc/UPDATE/` and installs the one you choose. Writes to the drive. | {{ ref("install/empty-drive#save", "Save your files first") }}, then see {{ ref("install/firmware", "Step 2: install the firmware") }}. |
| {{ says("VIEW CALIBRATION") }} | Shows the factory calibration record, read only. Left and right change the channel, {{ key("MENU") }} switches between decimal and hex. | Nothing to change. A line that reads {{ says("CRC FAILED") }} means the record does not check out; see {{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}. |
| {{ says("BACKUP FACTORY BOOT") }} | Copies the factory block to the drive, then reads the copy back. Writes to the drive. | {{ ref("install/empty-drive#save", "Save your files first") }}, then see {{ ref("install/back-to-stock", "Going back to the factory firmware") }}. |
| {{ says("CHECK / REPAIR FAT") }} | Reads the file system and reports what it finds. The check only reads. A repair is made only when you confirm it. | See {{ ref("troubleshooting/recovery-screens#check", "Checking and repairing the storage") }}. |
| {{ says("START APPLICATION") }} | Starts the installed firmware. The screen asks {{ says("START APPLICATION?") }} with {{ says("CANCEL") }} highlighted. | Press {{ key("F3") }} to start. If it shows {{ says("CANNOT START APPLICATION") }}, {{ ref("install/empty-drive#save", "Save your files first") }}, then install the firmware again. |
| {{ says("POWER OFF") }} | Switches the instrument off. | Nothing else. |
| {{ says("FORMAT EXTERNAL DISK") }} | Makes an empty file system. Every file on the drive is lost. It stands apart at the bottom, in red. | Last resort; see {{ ref("troubleshooting/recovery-screens#format", "Formatting") }}. |

The status line says {{ says("USB DISK AVAILABLE") }} when the drive is shown to the computer,
{{ says("USB READ ONLY. CHECK FAT") }} when it is shown but cannot be written
({{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}), and
{{ says("USB DISK START FAILED") }} when it is not shown. It says {{ says("STORAGE NOT AVAILABLE") }}, or the storage's
own message, when the storage cannot be read. The red line {{ says("UPDATE FOLDER ERROR. RUN CHECK / REPAIR FAT.") }}
means `/openosc/UPDATE/` is not ready.
{{ ref("install/empty-drive#save", "Save your files first") }} before you let it repair anything.

Above the status line the menu shows {{ says("NOR:") }} with the storage chip's ID in hex, and its size in {{ says("MIB") }}. They are the two figures that {{ menu("Settings", "Device", "Storage") }} shows.

### Firmware messages

| Message | What it means | What to do |
|----------------|--------------------|------------|
| {{ says("NO .OSC/.BIN FILES. COPY FROM PC.") }} | No file Recovery can use is in `/openosc/UPDATE/`. | First {{ ref("install/empty-drive#save", "Save your files first") }}. Then copy the file there, eject the drive and choose {{ says("UPDATE FIRMWARE") }} again. |
| {{ says("IMAGE REJECTED") }}, with a reason | Refused before anything was erased. The reason names the fault, for example {{ says("INVALID OPENOSC IMAGE HEADER") }} (not an OpenOSC file), {{ says("IMAGE IS FOR A DIFFERENT BOARD") }}, {{ says("FULL FILE CRC FAILED") }} or {{ says("IMAGE FILE IS INCOMPLETE") }} (damaged or cut short), or {{ says("PACKAGE NEEDS A NEWER RECOVERY") }}. | Check the model in the file name and the checksum on the release page. For a newer Recovery, see {{ ref("install/updating", "Updating later") }}. Otherwise {{ ref("install/empty-drive#save", "Save your files first") }}, then copy the file again. |
| {{ says("UPDATE FAILED") }}, with a reason | An install step failed. {{ says("IMAGE CHANGED. SELECT IT AGAIN.") }} means the file changed during the install. {{ says("USB HOST STILL OWNS THE DISK") }} means the computer still has the drive. | {{ ref("install/empty-drive#save", "Save your files first") }}. Copy the file again if it changed, eject the drive, and start the update again. |
| {{ says("DISK READ ONLY") }}, {{ says("RUN CHECK FAT") }} | The item would write to the drive, and the file system does not check out. | {{ ref("install/empty-drive#save", "Save your files first") }}. Then run {{ says("CHECK / REPAIR FAT") }}. {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} says more. |
| {{ says("STORAGE ERROR") }}, {{ says("CANNOT FINISH DISK OPERATIONS") }} | The drive could not be closed before the application was started. | Eject the drive on the computer and choose the item again. |
| {{ says("CANNOT START APPLICATION") }}, with a reason | The installed firmware cannot be started. | {{ ref("install/empty-drive#save", "Save your files first") }}, then install the firmware again, as in {{ ref("install/firmware", "Step 2: install the firmware") }}. |
| {{ says("CANNOT DELETE UPDATE FILE") }}, in red, on the {{ says("UPDATE COMPLETE. START APPLICATION?") }} screen | The firmware is installed, but the file is still on the drive. | Press {{ key("MENU") }} to start the application anyway, or {{ key("F2") }} for the menu. Delete the file on the computer later. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT READ /openosc/UPDATE") }} or {{ says("CANNOT READ IMAGE DIRECTORY") }} | Recovery cannot read the folder of firmware files. | {{ ref("install/empty-drive#save", "Save your files first") }}. Then run {{ says("CHECK / REPAIR FAT") }}, and try again. |

### Factory backup messages

| Message | What it means | What to do |
|--------------------|---------------|---------------|
| {{ says("CREATE FACTORY BACKUP?") }} or {{ says("REPLACE EXISTING FACTORY BACKUP?") }} | Asks before the backup is written. The files are `/openosc/BACKUP/FACTORY_BOOT_08000000.bin` and a `.txt` file beside it. | Confirm only if you want the backup. If your files, or the old backup, are not copied yet, press {{ key("F2") }} and {{ ref("install/empty-drive#save", "Save your files first") }}. |
| {{ says("BACKUP COMPLETE") }} | Shows the file's path, its size of 131072 bytes and its CRC32. | Press {{ key("MENU") }} to return to the drive, and copy both files from `openosc/BACKUP/`. |
| {{ says("BACKUP FAILED") }}, {{ says("NOT ENOUGH SPACE FOR BACKUP") }} | The backup needs 128 KiB plus 8 KiB of free space. | Copy files to your computer, delete them from the drive, eject it and try again. |
| {{ says("BACKUP FAILED") }}, {{ says("BACKUP WRITE FAILED") }}, {{ says("BACKUP READBACK FAILED") }} or {{ says("CANNOT VERIFY BACKUP FILE") }} | The copy could not be written, or read back the same. | {{ ref("install/empty-drive#save", "Save your files first") }}. Then run {{ says("CHECK / REPAIR FAT") }}, apply a repair it offers, and choose {{ says("BACKUP FACTORY BOOT") }} again. Format only as a last resort. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT CREATE /openosc/BACKUP") }} (FATFS number) | The backup folder cannot be made. | {{ ref("install/empty-drive#save", "Save your files first") }}. Then run {{ says("CHECK / REPAIR FAT") }}, and try again. |

### Checking and repairing the storage

{{ place("check") }}{{ says("CHECK / REPAIR FAT") }} reads the disk and writes nothing. Its report has one line for the state of the
file system: {{ says("CLEAN") }}, {{ says("REPAIR AVAILABLE") }}, {{ says("REPAIR ON PC REQUIRED") }} or
{{ says("FAT COPY RESTORE AVAILABLE") }}. Press {{ key("MENU") }} to see the repair options, when there are any,
or to return.

Confirming {{ says("REPAIR FAT?") }} changes the file system's records and frees unlinked data. After a power cut during
a write, the question can also show {{ says("FILES CUT TO RECORDED SIZE:") }}: those files are cut back to the size the drive
recorded for them ({{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}).
{{ says("RESTORE FAT COPY?") }} rewrites damaged sectors from the intact copy. **Both write to the drive.** Before
you confirm either, your files must be on the computer: {{ ref("install/empty-drive#save", "Save your files first") }}. If they are not, leave the report
with {{ key("F4") }}, copy them, eject the drive and run the check again. Both confirmations say
{{ says("KEEP POWER ON UNTIL COMPLETE.") }}

If the report says {{ says("REPAIR ON PC REQUIRED") }}, this Recovery cannot repair the drive. Copy what you can
still read to a computer. A Recovery older than {{ version }} also says it of a drive cut off during a write, which the new
one can repair: then update Recovery ({{ ref("install/updating", "When Recovery needs updating too") }}) and check
again. Format only as a last resort: see
{{ ref("troubleshooting/recovery-screens#format", "Formatting") }} and
{{ ref("install/empty-drive", "If the drive looks empty") }}.

| Message | What it means | What to do |
| --- | --- | --- |
| {{ says("FAT REPAIR REQUIRED") }}, or {{ says("FAT MOUNT FAILED") }} with {{ says("FATFS ERROR") }} and a number | The file system needs a check. | {{ ref("install/empty-drive#save", "Save your files first") }}. Then run {{ says("CHECK / REPAIR FAT") }}, apply the repair it offers, and repeat the action. |
| {{ says("FAT CHECK FAILED") }}, {{ says("FAT REPAIR FAILED") }} or {{ says("FAT COPY RESTORE FAILED") }} | The check or repair did not finish. The line below it gives the reason. | {{ ref("install/empty-drive#save", "Save your files first") }}, as far as the computer can still read them. Then run the check again. |
| {{ says("STORAGE ERROR") }} | The storage chip cannot be read. The line below gives its message, or {{ says("NOR NOT AVAILABLE") }}. | Note the message and report it: {{ ref("troubleshooting/symptoms#report", "Reporting a problem") }}. |
| {{ says("DISK FULL") }}, {{ says("NO SPACE FOR /openosc/") }} | The drive has no room for the folder. | Copy the files you want to keep to the computer, then delete files from the drive and eject it. |

### Formatting

{{ place("format") }}A format erases every file on the drive, with your settings, your calibration files and the fonts of
another language. It is the last thing to try.

1. Copy every file you can still read to your computer. If one you cannot replace will not copy, stop:
   {{ ref("install/empty-drive#save", "Save your files first") }}.
2. Close the files, eject the drive, and wait until the computer says you can remove it.
3. Choose {{ says("FORMAT EXTERNAL DISK") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}.
4. At {{ says("FORMAT EXTERNAL DISK?") }} the screen says {{ says("ALL FILES AND USER ZERO WILL BE LOST") }} and
   {{ says("FACTORY / RECOVERY / APPLICATION ARE KEPT.") }}. Press {{ key("F3") }} to format, or {{ key("F2") }} to
   cancel.
5. Wait for {{ says("FORMAT COMPLETE") }} and press {{ key("MENU") }}. The drive comes back with the
   `/openosc/UPDATE/` folder already made.

A {{ says("FORMAT FAILED") }} line gives the reason, and {{ says("CANNOT VERIFY NEW FAT") }} that the new file system did
not check out: format again. A cut-off format may leave
{{ says("FORMAT INTERRUPTED. FORMAT DISK AGAIN") }} in the menu's status line: format again. The new drive has a
journal, described under {{ ref("settings/device/storage", "Storage") }}: format it here, not on your computer.

### The USB drive

You **eject** on the computer; the instrument **disconnects**. Eject before you use Recovery to change files: a computer that
has put its USB port to sleep can look to the instrument like an unplugged cable.

| Message | What it means | What to do |
| --- | --- | --- |
| {{ says("DISCONNECT USB DISK?") }} | The computer still has the drive, or a copy is not finished, and Recovery must release it first. After you have ejected the drive it does not ask. | Copy what you want to keep, close the files, eject the drive and wait until the computer says you can remove it. Then press {{ key("F3") }}; {{ key("F2") }} cancels. The drive reconnects when you return to the menu. |
| {{ says("USB DISCONNECT FAILED") }}, {{ says("FINISH COPYING FILES AND RETRY.") }} | The drive could not be released. | Finish copying, eject the drive on the computer, then try again. |
| {{ says("USB ERROR") }}, {{ says("CANNOT RELEASE THE DISK") }} | As above. | Eject the drive on the computer, then try again. |

**The computer says that a copy to the drive failed.** Do not install or use the file you were copying. First
{{ ref("install/empty-drive#save", "Save your files first") }}, then run {{ says("CHECK / REPAIR FAT") }}, whose check
only reads. The Recovery of OpenOSC {{ version }} ends such a write cleanly and reports the failure when the storage
returns an error partway; an older Recovery does not, until you install the matching `.ZTK`: {{ ref("install/updating", "Updating later") }}.
