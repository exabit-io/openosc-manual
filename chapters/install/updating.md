{#! sources: wiki:Updating; wiki:Releases-and-Versioning; wiki:FAQ; README.md (Step 2); src:src/recovery/screens.cpp !#}
{% set files = namespace() %}
{% for name in release_files %}
{% if "Localized" in name %}{% set files.localized = name %}{% endif %}
{% endfor %}
A new version of OpenOSC is installed through Recovery. You do not need to install every release. Update when one fixes something you use or adds something you want.

### Update the firmware

1. On the releases page, read the release notes. They say what is new, whether Recovery needs updating
   too, and the SHA-256 checksum of every file.
2. Download the `.OSC` file for **{{ board.name }}** and check its checksum, as in
   {{ ref("install/before", "Before you start") }}.
3. Start Recovery: hold {{ key("F2") }} while the instrument starts. Or, from OpenOSC, choose
   {{ menu("Settings", "Files & USB", "Recovery / USB files") }} and press {{ key("MENU") }}. At
   {{ says("OPEN RECOVERY?") }}, press {{ key("↓") }} to reach {{ says("Open Recovery") }} and press
   {{ key("MENU") }}.
4. Carry on with steps 2 to 9 of {{ ref("install/firmware", "Step 2: install the firmware") }}: connect
   the cable, copy the file into `/openosc/UPDATE/`, copy off the drive anything you cannot replace, eject it,
   and only then choose {{ says("UPDATE FIRMWARE") }}. Copy first as in
   {{ ref("install/empty-drive#save", "Save your files first") }}: if a file you cannot replace will not copy, stop
   there and update nothing.

Your settings, themes and calibration files are on the storage, and an update keeps them. A new
option starts at its default. A file the new version cannot read is renamed to `.bad` and replaced
with defaults. An update does not change the drive's layout either: see
{{ ref("settings/device/storage", "Storage") }}.

The prompts described are those of the Recovery of OpenOSC {{ version }}. An older Recovery shows some
of them differently.

### When Recovery needs updating too

Recovery and firmware have the same version numbers, but a new firmware usually works with the
previous Recovery. The release notes say when it does not. To update Recovery, install the new `.ZTK`
through the factory update mode, exactly as in
{{ ref("install/recovery", "Step 1: install Recovery") }}. Then install the `.OSC` as above.

### Other languages

For a language other than English, take the matching `.OSC` for your model and language from
`{{ files.localized }}`. Each of these holds English and one other language,
with the font pack that language needs, and Recovery installs the fonts with the firmware.
{{ ref("settings/language", "Language") }} names the languages.

- Install a Recovery of the **same release** first, if yours is older. Some older ones reject the file,
  with {{ says("INVALID OPENOSC IMAGE HEADER") }} or {{ says("FONT PACK IS INVALID") }}, and leaves the
  installed firmware as it is.
- The fonts need about 220 KiB of free space. If Recovery says
  {{ says("DISK TOO FRAGMENTED FOR FONTS") }}, copy files to your computer, delete them from the drive and try
  again.
- Formatting the drive removes the font pack. The instrument then starts in English and says so.
  Install your `.OSC` again to put the pack back.

### Going to an older version

Before you install a version earlier than 0.22.0 while the USB controller is set to **Auto**: choose
{{ menu("Settings", "Files & USB", "USB controller") }} and set it to **Enabled** or **Disabled**,
then {{ menu("Settings", "Device", "Performance", "Restart device") }} to save it.

::: {.callout .try}
Open {{ menu("Settings", "Device", "About") }} and write the version down. Compare it with the newest
release when you next think about updating.
:::
