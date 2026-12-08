{#! sources: README.md (Going back to the stock firmware, factory block backup); wiki:Recovery; wiki:Installation; src:src/recovery/backup.cpp !#}
You can return to the manufacturer's firmware at any time. OpenOSC replaces only the program part of
the instrument. The factory bootloader is never changed, and it runs before OpenOSC every time you
switch on, so it can always put the factory firmware back.

### Go back

1. Get the official firmware update (`.ZTK`) for your model from the manufacturer. Download it before
   you install OpenOSC, so that you have it.
2. Switch the instrument off. Hold {{ key("F1") }} while switching it on, and release it when the
   screen shows {{ says("USB: Disk Driver") }}, as in
   {{ ref("install/recovery", "Step 1: install Recovery") }}.
3. Connect it to your computer and copy the file into the `firmware` folder on the drive.
4. Wait. The factory bootloader replaces both OpenOSC Recovery and OpenOSC with the factory firmware.

Your calibration and the factory settings are stored in the factory block, which OpenOSC never writes,
so the factory firmware uses them as before.

::: {.callout .jargon}
The **factory block** is the first 128 KiB of the processor's own memory. It holds the factory
bootloader and this unit's calibration and settings.
:::

OpenOSC's files in the `openosc` folder on the drive are not needed by the factory firmware. You may
delete them.

### Optional: back up the factory block

You do not need this to go back. It is a safety copy for the unlikely case that the factory block is
ever damaged, for example by a hardware fault. OpenOSC cannot write to it.

1. Start Recovery (hold {{ key("F2") }} while the instrument starts) and connect the USB cable.
2. Eject the drive on the computer. The cable may stay plugged in.
3. Choose {{ says("BACKUP FACTORY BOOT") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}.
4. At {{ says("CREATE FACTORY BACKUP?") }}, press {{ key("F3") }}.
5. Wait for {{ says("BACKUP COMPLETE") }}, then press {{ key("MENU") }}. The drive appears on the
   computer again.
6. Copy both files from `openosc/BACKUP/` to your computer:
   `FACTORY_BOOT_08000000.bin` and `FACTORY_BOOT_08000000.txt`.

::: {.callout .safety}
Keep one backup for each instrument. **Never write one unit's backup to another.** Writing a backup
back needs a special programming tool called an SWD programmer.
:::

If the backup fails:

- {{ says("FAT ERROR") }}, {{ says("FAT REPAIR REQUIRED") }} or {{ says("FAT MOUNT FAILED") }}: run {{ says("CHECK / REPAIR FAT") }}, apply the repair it offers, and try
  again. See {{ ref("install/empty-drive", "If the drive looks empty") }}.
- {{ says("NOT ENOUGH SPACE FOR BACKUP") }}: the drive needs at least 136 KiB free.
- {{ says("REPLACE EXISTING FACTORY BACKUP?") }}: there is already a backup. Copy it to your computer
  before you replace it.
