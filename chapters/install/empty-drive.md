{#! sources: wiki:Troubleshooting; wiki:Recovery; issue:298; src:src/recovery/screens.cpp; src:src/recovery/fat_actions.cpp; src:src/recovery/format.cpp !#}
Some new units arrive with their storage only partly set up. If you meet it on your very first
install, your instrument is not broken.

::: {.callout .jargon}
The **file system** is the bookkeeping on a drive that says which files are where. **FAT** is the
kind this instrument uses.
:::

The cause lies in the way the factory bootloader formats the drive: the OpenOSC author reproduced it in a
simulation of the factory bootloader, and an owner found it on new ZT706S units before OpenOSC was
ever installed. Your factory calibration is not at risk. It is stored inside the processor, not on
this drive.

### How it looks

- The USB drive has no `/openosc/UPDATE` folder to copy the firmware into.
- Recovery's menu shows {{ says("UPDATE FOLDER ERROR. RUN CHECK / REPAIR FAT.") }}
- The computer shows the drive as empty, or with a garbage name, or cannot create folders on it.
- Making the folder by hand on the computer does not help.

The repair and the format on this page are menu items of Recovery, so you need
{{ ref("install/recovery", "Step 1: install Recovery") }} done first.

### Save your files first

A repair and a format both write to the drive. Before either one, copy every file you can still read to your
computer, even from a new instrument. If files that matter to you will not copy, stop here and ask in the
project's [Discussions](https://github.com/bve/OpenOSC/discussions) before anything changes the drive.

### First, try the repair

Eject the drive on the computer before you press any key on the instrument.

1. In Recovery, choose {{ says("CHECK / REPAIR FAT") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}.
2. Read {{ says("FAT CHECK REPORT") }}. So far nothing has been written: the check only reads. Look at the verdict
   at the top.
3. Steps 3 and 4 **write to the drive**. If it says {{ says("FAT COPY RESTORE AVAILABLE") }}, press {{ key("MENU") }}, then {{ key("F3") }}
   at {{ says("RESTORE FAT COPY?") }}. Keep the power on, then read the new report and carry on.
4. If it says {{ says("REPAIR AVAILABLE") }}, press {{ key("MENU") }}, then {{ key("F3") }} at
   {{ says("REPAIR FAT?") }}. The question warns that {{ says("UNLINKED DATA WILL BE FREED.") }} Keep
   the power on until it finishes.
5. When the report says {{ says("CLEAN") }}, press {{ key("MENU") }} to return to the menu. Recovery
   creates `/openosc/UPDATE/` and the drive comes back.
6. Carry on with {{ ref("install/firmware", "Step 2: install the firmware") }}.

This repair has been checked against a copy of an as-shipped drive, but not yet tried on a real
instrument.

### If it says REPAIR ON PC REQUIRED

The drive is too damaged for this repair. A format **erases the drive**, so use it only as a last resort.

1. Copy every file you can still read to your computer first.
2. Eject the drive. In Recovery, choose {{ says("FORMAT EXTERNAL DISK") }} and press
   {{ key("MENU") }}. If it asks {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }} first.
3. Read the warning, {{ says("ALL FILES AND USER ZERO WILL BE LOST") }}, and press {{ key("F3") }}.
4. Wait for {{ says("FORMAT COMPLETE") }} and press {{ key("MENU") }}. The drive now has the
   `/openosc/UPDATE/` folder. It is a little smaller than the storage chip:
   {{ ref("settings/device/storage", "Storage") }} says why.

::: {.callout .safety}
Formatting erases **every file on the drive**, including your settings, your own calibration corrections and
the fonts of a language other than English. It does not touch the factory calibration, the factory
bootloader, Recovery or the installed firmware.
:::

The author of OpenOSC advised this, and it worked for the person who first reported the problem.

If you use another language, install your localised `.OSC` again afterwards, as in
{{ ref("install/updating", "Updating later") }}.

### Other times you may meet it

The same repair applies when Recovery says {{ says("FAT ERROR") }},
{{ says("FAT REPAIR REQUIRED") }} or {{ says("FAT MOUNT FAILED") }}, for example while updating or
backing up the factory block. Repair, then do the action again. See
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.
