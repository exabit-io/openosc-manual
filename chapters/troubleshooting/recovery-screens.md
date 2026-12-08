{#! sources: wiki:Recovery; src:src/recovery/catalog.cpp; src:src/recovery/screens.cpp; src:src/recovery/controller.cpp; src:src/recovery/actions.cpp; src:src/recovery/volume.cpp; src:src/recovery/backup.cpp; src:src/recovery/fat_actions.cpp; src:src/recovery/fat_screens.cpp; src:src/recovery/format.cpp; src:src/recovery/disconnect.cpp; src:src/update/image.cpp; src:include/openosc/recovery/action.hpp; README.md (Recovery); src:include/openosc/storage/block_journal.hpp; src:src/storage/block_journal.cpp; release:v0.23.16 !#}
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
Eject the drive on your computer before you choose an item that writes to it.

### The main menu

| Item | What it means | What to do |
| --- | --- | --- |
| {{ says("UPDATE FIRMWARE") }} | Lists the `.OSC` and `.BIN` files in `/openosc/UPDATE/` and installs the one you choose. | See {{ ref("install/firmware", "Step 2: install the firmware") }}. |
| {{ says("VIEW CALIBRATION") }} | Shows the factory calibration record, read only. Left and right change the channel, {{ key("MENU") }} switches between decimal and hex. | Nothing to change. A line that reads {{ says("CRC FAILED") }} means the record does not check out; see {{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}. |
| {{ says("BACKUP FACTORY BOOT") }} | Copies the factory block to the drive, then reads the copy back. | See {{ ref("install/back-to-stock", "Going back to the factory firmware") }}. |
| {{ says("CHECK / REPAIR FAT") }} | Reads the file system and reports what it finds. It changes nothing until you confirm a repair. | See "Checking and repairing the storage" below. |
| {{ says("START APPLICATION") }} | Starts the installed firmware. The screen asks {{ says("START APPLICATION?") }} with {{ says("CANCEL") }} highlighted. | Press {{ key("F3") }} to start. If it shows {{ says("CANNOT START APPLICATION") }}, install the firmware again. |
| {{ says("POWER OFF") }} | Switches the instrument off. | Nothing else. |
| {{ says("FORMAT EXTERNAL DISK") }} | Makes an empty file system. Every file on the drive is lost. | Last resort; see "Formatting" below. |

The status line says {{ says("USB DISK AVAILABLE") }} when the drive is shown to the computer, and
{{ says("USB DISK START FAILED") }} when it is not. It says {{ says("STORAGE NOT AVAILABLE") }}, or the storage's
own message, when the storage cannot be read. The red line {{ says("UPDATE FOLDER ERROR. RUN CHECK / REPAIR FAT.") }}
means `/openosc/UPDATE/` is not ready.

### Firmware messages

| Message | What it means | What to do |
|----------------|--------------------|------------|
| {{ says("NO .OSC/.BIN FILES. COPY FROM PC.") }} | No file Recovery can use is in `/openosc/UPDATE/`. | Copy the file there, eject the drive, and choose {{ says("UPDATE FIRMWARE") }} again. |
| {{ says("IMAGE REJECTED") }}, with a reason | Refused before anything was erased. The reason names the fault, for example {{ says("INVALID OPENOSC IMAGE HEADER") }} (not an OpenOSC file), {{ says("IMAGE IS FOR A DIFFERENT BOARD") }}, {{ says("FULL FILE CRC FAILED") }} or {{ says("IMAGE FILE IS INCOMPLETE") }} (damaged or cut short), or {{ says("PACKAGE NEEDS A NEWER RECOVERY") }}. | Check the model in the file name and the checksum on the release page. For a newer Recovery, see {{ ref("install/updating", "Updating later") }}. Otherwise copy the file again. |
| {{ says("UPDATE FAILED") }}, with a reason | An install step failed. {{ says("IMAGE CHANGED. SELECT IT AGAIN.") }} means the file changed during the install. {{ says("USB HOST STILL OWNS THE DISK") }} means the computer still has the drive. | Eject the drive on the computer, or copy the file again, then start the update again. |
| {{ says("CANNOT START APPLICATION") }}, with a reason | The installed firmware cannot be started. | Install the firmware again, as in {{ ref("install/firmware", "Step 2: install the firmware") }}. |
| {{ says("CANNOT DELETE UPDATE FILE") }}, in red, on the {{ says("UPDATE COMPLETE. START APPLICATION?") }} screen | The firmware is installed, but the file is still on the drive. | Press {{ key("MENU") }} to start the application anyway, or {{ key("F2") }} for the menu. Delete the file on the computer later. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT READ /openosc/UPDATE") }} or {{ says("CANNOT READ IMAGE DIRECTORY") }} | Recovery cannot read the folder of firmware files. | Run {{ says("CHECK / REPAIR FAT") }}, then try again. |

### Factory backup messages

| Message | What it means | What to do |
|--------------------|---------------|---------------|
| {{ says("CREATE FACTORY BACKUP?") }} or {{ says("REPLACE EXISTING FACTORY BACKUP?") }} | Asks before the backup is written. The files are `/openosc/BACKUP/FACTORY_BOOT_08000000.bin` and a `.txt` file beside it. | Confirm only if you want the backup. |
| {{ says("BACKUP COMPLETE") }} | Shows the file's path, its size of 131072 bytes and its CRC32. | Press {{ key("MENU") }} to return to the drive, and copy both files from `openosc/BACKUP/`. |
| {{ says("BACKUP FAILED") }}, {{ says("NOT ENOUGH SPACE FOR BACKUP") }} | The backup needs 128 KiB plus 8 KiB of free space. | Free space on the drive and try again. |
| {{ says("BACKUP FAILED") }}, {{ says("BACKUP WRITE FAILED") }}, {{ says("BACKUP READBACK FAILED") }} or {{ says("CANNOT VERIFY BACKUP FILE") }} | The copy could not be written, or read back the same. | Run {{ says("CHECK / REPAIR FAT") }}, then {{ says("BACKUP FACTORY BOOT") }} again. If it repeats, save your files on the computer and format the drive. |
| {{ says("FAT ERROR") }}, {{ says("CANNOT CREATE /openosc/BACKUP") }} (FATFS number) | The backup folder cannot be made. | Run {{ says("CHECK / REPAIR FAT") }}, then try again. |

### Checking and repairing the storage

{{ says("CHECK / REPAIR FAT") }} reads the disk and writes nothing. Its report has one line for the state of the
file system: {{ says("CLEAN") }}, {{ says("REPAIR AVAILABLE") }}, {{ says("REPAIR ON PC REQUIRED") }} or
{{ says("FAT COPY RESTORE AVAILABLE") }}. Press {{ key("MENU") }} to see the repair options, when there are any,
or to return. Confirming {{ says("REPAIR FAT?") }} changes the file system's records and frees unlinked data.
{{ says("RESTORE FAT COPY?") }} rewrites damaged sectors from the intact copy. Both confirmations say
{{ says("KEEP POWER ON UNTIL COMPLETE.") }}

If the report says {{ says("REPAIR ON PC REQUIRED") }}, Recovery cannot repair the drive itself. See
{{ ref("install/empty-drive", "If the drive looks empty") }}: copy what you can still read to a computer first, and
on an instrument you have used, format only as a last resort, with {{ says("FORMAT EXTERNAL DISK") }}.

| Message | What it means | What to do |
| --- | --- | --- |
| {{ says("FAT REPAIR REQUIRED") }}, or {{ says("FAT MOUNT FAILED") }} with {{ says("FATFS ERROR") }} and a number | The file system needs a check. | Run {{ says("CHECK / REPAIR FAT") }}, then repeat the action. |
| {{ says("FAT CHECK FAILED") }}, {{ says("FAT REPAIR FAILED") }} or {{ says("FAT COPY RESTORE FAILED") }} | The check or repair did not finish. The line below it gives the reason. | Run {{ says("CHECK / REPAIR FAT") }} again. |
| {{ says("STORAGE ERROR") }} | The storage chip cannot be read. The line below gives its message, or {{ says("NOR NOT AVAILABLE") }}. | Note the message and report it; see {{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}. |
| {{ says("DISK FULL") }}, {{ says("NO SPACE FOR /openosc/") }} | The drive has no room for the folder. | Delete files on the computer. |

### Formatting

{{ says("FORMAT EXTERNAL DISK?") }} asks first. If it first asks {{ says("DISCONNECT USB DISK?") }}, press
{{ key("F3") }}. The format screen says {{ says("ALL FILES AND USER ZERO WILL BE LOST") }}, and
{{ says("FACTORY / RECOVERY / APPLICATION ARE KEPT.") }}. Press {{ key("F3") }} to confirm. Settings, calibration
files and the fonts of another language are lost too. After {{ says("FORMAT COMPLETE") }}, press {{ key("MENU") }} to return to the menu. The drive
comes back with the `/openosc/UPDATE/` folder already made. A {{ says("FORMAT FAILED") }} line gives the reason.
A cut-off format may leave {{ says("FORMAT INTERRUPTED. FORMAT DISK AGAIN") }} in the menu's status line: format
again. The new drive has a journal, described under {{ ref("settings/device/storage", "Storage") }}: format it here,
not on your computer.

### The USB drive

You **eject** on the computer; the instrument **disconnects**.

| Message | What it means | What to do |
| --- | --- | --- |
| {{ says("DISCONNECT USB DISK?") }} | The computer still has the drive, and Recovery must release it before it changes files. | Finish copying, eject the drive on the computer, then confirm with {{ key("F3") }}. The drive reconnects when you return to the menu. |
| {{ says("USB DISCONNECT FAILED") }}, {{ says("FINISH COPYING FILES AND RETRY.") }} | The drive could not be released. | Finish copying, then try again. |
| {{ says("USB ERROR") }}, {{ says("CANNOT RELEASE THE DISK") }} | As above. | Eject the drive on the computer, then try again. |
