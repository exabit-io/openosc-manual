{#! sources: README.md; wiki:Installation; wiki:Supported-Devices; wiki:Releases-and-Versioning !#}
Collect everything before you touch the instrument. You do this once, and it saves you from stopping
halfway.

::: {.callout .jargon}
**Firmware** is the program stored inside an instrument that makes it work. The **factory firmware**
is the one it came with.
:::

### Know the risk

::: {.callout .safety}
OpenOSC is in active development. If you need the factory firmware's established behaviour, keep it.
The author takes no responsibility for bricked or damaged devices: you install OpenOSC entirely at
your own risk.
:::

**Test status of the {{ board.label }}.** {{ board.status }}

### Check which model you have

Look at the label on your instrument. This manual is for the **{{ board.name }}**. Each model has its
own files, and Recovery refuses a file made for the other one. A clone takes the files of the model
it is based on.

### What you need

1. **The instrument, charged.** See {{ ref("safety/battery", "Battery and charging") }}.
2. **A computer** with a USB port.
3. **A USB cable that carries data**, not a cable that only charges.
4. **Two files for OpenOSC {{ version }}**, from the releases page of OpenOSC,
   `https://github.com/bve/OpenOSC/releases`:

   - `OpenOSC-Recovery-{{ board.name }}-v{{ version }}.ZTK`, for step 1;
   - `OpenOSC-Firmware-{{ board.name }}-v{{ version }}.OSC`, for step 2.

5. **The manufacturer's firmware file** (`.ZTK`) for your model, downloaded from the manufacturer.
   You need it only to go back, but it is wise to have it before you change anything. See
   {{ ref("install/back-to-stock", "Going back to the factory firmware") }}.

This manual describes OpenOSC {{ version }}. A release that the releases page marks as
*Pre-release* is a test build, and the one it marks as *Latest* may be older than this manual.

For a language other than English, download `OpenOSC-Localized-Firmware-v{{ version }}.zip` as well,
and take the `.OSC` for your model and language out of it. The plain `.OSC` is English only.

::: {.callout}
All these files must be for **{{ board.name }}**. Check the name before you copy anything.
:::

### Check that the download is intact

A **checksum** is a long number worked out from every byte of a file. If a download is damaged, the
number changes. The release notes list the **SHA-256** checksum of every file.

1. Work out the checksum of each file you downloaded:
   - Windows: `certutil -hashfile FILE SHA256`
   - macOS: `shasum -a 256 FILE`
   - Linux: `sha256sum FILE`
2. Compare it with the one in the release notes. The two must be identical.
3. If they differ, delete the file and download it again.

Replace `FILE` with the name of the file.

::: {.callout .try}
Make a folder on your computer called after your instrument. Put the two OpenOSC files, the
manufacturer's file and a note of the checksums in it. You will be glad of it the day you want to
go back.
:::
