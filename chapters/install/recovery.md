{#! sources: README.md (Step 1); wiki:Installation; wiki:Recovery; issue:298; zoyi:panel keys (ZT-703S and ZT-706S manuals, PDF p11), formatting (ZT-703S manual, PDF p20) !#}
{% set files = namespace() %}
{% for name in release_files %}
{% if board.name in name and name.endswith(".ZTK") %}{% set files.recovery = name %}{% endif %}
{% endfor %}
**Recovery** is a small program of OpenOSC's own. It installs the firmware from a USB drive, gives you
your files and can repair the storage. It is separate from the firmware, so it keeps working even
when the firmware is missing or damaged.

::: {.callout .jargon}
A **bootloader** is a small program that runs first when you switch something on, and decides what runs
next. Your instrument has a factory bootloader. Recovery is a second one that OpenOSC adds.
:::

Recovery goes on through the factory update mode, the same way an official update would. You need the
`.ZTK` file from {{ ref("install/before", "Before you start") }}.

### Install Recovery

1. Switch the instrument off. On the factory firmware, hold the power key for 2 seconds
   (manufacturer's manual, page 7).
2. Hold {{ key("F1") }} and switch the instrument on.
3. Let go of {{ key("F1") }} when the screen shows {{ says("USB: Disk Driver") }}.
{% if board.id == "zt706s" %}
   The OpenOSC wiki says these keys were checked on the ZT703S. An owner of a ZT706S reports in
   issue 298 that holding {{ key("F1") }} opens the update mode there too.
{% endif %}
4. Connect the instrument to your computer. A USB drive appears.
{% if board.id == "zt703s" %}
   It is named `FLASH`.
{% endif %}
5. First copy to your computer anything on that drive that you want to keep. If a file you cannot replace will
   not copy, stop and ask in the project's [Discussions](https://github.com/bve/OpenOSC/discussions). Then copy
   `{{ files.recovery }}` into the `firmware` folder on the drive. You may rename the file, but keep `.ZTK` in
   capitals.
6. Wait. The instrument installs the file and then deletes it from the drive.
7. The instrument restarts into **OpenOSC Recovery** and shows its menu. If it does not restart by
   itself, restart it.

The factory firmware is gone now, so Recovery opens by itself whenever there is no firmware to start.

{% if board.id == "zt703s" %}
::: {.callout}
**If Recovery does not install** (the file disappears, but the factory firmware still starts), rename
the file to `ZOYI-703S-FW-V143.ZTK` and copy it again. Some ZT703S units, with boot version 1.0.15,
install only files with this kind of name. Newer boot versions accept it too.
:::
{% endif %}

### If something goes wrong

- **The drive does not show up.** Check that your cable carries data, and plug it straight into the
  computer.
- **Recovery is installed, but the drive is empty or odd, or Recovery complains about the storage.** New units
  can ship with an unfinished file system. See {{ ref("install/empty-drive", "If the drive looks empty") }}.
  While the factory firmware still starts, you do not have Recovery's repair yet.
- **The file does not fit** (*not enough free space*). First copy what you want to keep to your computer, as in
  {{ ref("install/empty-drive#save", "Save your files first") }}, then delete files from the drive. Only if that is not enough, format it from the factory firmware: eject the
  drive, and on the oscilloscope screen press {{ key("MENU") }}, choose Apps, then Image
  Viewer, press {{ key("F1") }}, then Format with {{ key("F3") }}. Formatting erases the files on it.
{% if board.id == "zt703s" %}
  The manufacturer's manual gives another way: press {{ key("MENU") }}, go to the fifth page of the
  menu and press {{ key("F3") }} to format. It clears the saved pictures (page 16): copy them first.
{% endif %}

Next: {{ ref("install/firmware", "Step 2: install the firmware") }}. If you want a backup of the
factory block first (optional), see
{{ ref("install/back-to-stock", "Going back to the factory firmware") }}.
