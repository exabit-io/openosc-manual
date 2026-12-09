{#! sources: README.md (Going back to the stock firmware, factory block backup); wiki:Recovery; wiki:Installation; src:src/recovery/backup.cpp; web:ZOYI UK, Official ZOYI UK Stores, https://zoyi.co.uk/content/9-official-stores; web:ZOYI, Product Downloads, https://zotektools.com/?support/ !#}
The OpenOSC documentation says you can return to the manufacturer's firmware at any time, because OpenOSC
replaces only the program part of the instrument. It never changes the factory bootloader, which runs
before OpenOSC every time you switch on and still takes the manufacturer's updates.
{% if board.id == "zt706s" %}
The people who wrote this manual found no report of anyone going back on a {{ board.label }}.
{% endif %}

### Go back

1. Get the manufacturer's firmware file (`.ZTK`) for your model, best before you install OpenOSC, so that
   you have it. It comes from the manufacturer's own website: its page *{{ board.factory.downloads_title }}*,
   <{{ board.factory.downloads }}>, in the row **{{ board.factory.row }}**. The site may change.
{% if board.factory.firmware_listed %}
   When it was checked, that row held a file ending in `.ZTK`.
{% else %}
   The people who wrote this manual saw that row but did not open it, so they cannot say whether the file is there.
{% endif %}
2. Switch the instrument off. Hold {{ key("F1") }} while switching it on, and release it when the
   screen shows {{ says("USB: Disk Driver") }}, as in
   {{ ref("install/recovery", "Step 1: install Recovery") }}.
3. Connect it to your computer. First copy off the drive anything you want to keep. If a file you cannot
   replace will not copy, stop and ask in the project's [Discussions](https://github.com/bve/OpenOSC/discussions).
   Then copy the file into the `firmware` folder on the drive.
4. Wait. The factory bootloader replaces both OpenOSC Recovery and OpenOSC with the factory firmware.

Your calibration and the factory settings are stored in the factory block, which OpenOSC never writes,
so they are still there for the factory firmware.

::: {.callout .jargon}
The **factory block** is the first 128 KiB of the processor's own memory. It holds the factory
bootloader and this unit's calibration and settings.
:::

OpenOSC's files in the `openosc` folder on the drive are not needed by the factory firmware. You may
delete them, once you have copied what you want to keep, such as screenshots and saved waveforms.

### Optional: back up the factory block

You do not need this to go back. It is a safety copy for the unlikely case that the factory block is
ever damaged, for example by a hardware fault. OpenOSC cannot write to it.

1. Start Recovery (hold {{ key("F2") }} while the instrument starts) and connect the USB cable.
2. The backup writes to the drive. Copy off it anything you cannot replace, then eject it, as in
   {{ ref("install/empty-drive#save", "Save your files first") }}. The cable may stay plugged in.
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

- {{ says("FAT ERROR") }}, {{ says("FAT REPAIR REQUIRED") }} or {{ says("FAT MOUNT FAILED") }}:
  {{ ref("install/empty-drive#save", "Save your files first") }}, then run {{ says("CHECK / REPAIR FAT") }}, apply the
  repair it offers, and try again.
- {{ says("NOT ENOUGH SPACE FOR BACKUP") }}: the drive needs at least 136 KiB free. Copy files to your
  computer before you delete them from the drive.
- {{ says("REPLACE EXISTING FACTORY BACKUP?") }}: there is already a backup. Copy it to your computer
  before you replace it.
