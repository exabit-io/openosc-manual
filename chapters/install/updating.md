{#! sources: wiki:Updating; wiki:Releases-and-Versioning; wiki:FAQ; src:src/recovery/screens.cpp; src:vendor/usb/Class/MSC/Src/usbd_msc_bot.c; release:v0.23.20; release:v0.23.32; release:v0.24.0 !#}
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
4. Connect the cable. Before you put anything on the drive, copy to your computer every file on it that you can
   read and want to keep. If a file you cannot replace will not copy, stop: add nothing to the drive, update
   nothing and ask in the project's [Discussions](https://github.com/bve/OpenOSC/discussions), as in
   {{ ref("install/empty-drive#save", "Save your files first") }}. A drive that looks empty or damaged is not ready for an
   update: see {{ ref("install/empty-drive", "If the drive looks empty") }}.
5. Now copy the `.OSC` into `/openosc/UPDATE/`. Wait for the copy to finish, then eject the drive and wait until
   the computer says you can remove it.
6. Carry on with steps 6 to 10 of {{ ref("install/firmware", "Step 2: install the firmware") }}: choose
   {{ says("UPDATE FIRMWARE") }}, pick your file and confirm.

The first start after an update can take noticeably longer than you are used to: the instrument checks its whole drive, and on a
drive that Recovery's {{ says("FORMAT EXTERNAL DISK") }} made it also saves copies of the most important files. Leave the power on
until the screen you know is there. {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} says what
the copies are for.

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
{{ ref("install/recovery", "Step 1: install Recovery") }}. Copying the `.ZTK` writes to the drive too, so copy off
what you want to keep before you put the file on it. Then install the `.OSC` as above.

The Recovery of OpenOSC {{ version }} ends a copy to the drive cleanly when the storage reports an error partway
through it, and tells the computer that the copy failed. It also checks the drive's file system before it writes to it, and
asks you to disconnect only when the computer still has the drive or a copy is not finished. Updating the firmware alone
leaves your Recovery as it was: you get this Recovery only by installing the matching `.ZTK`. If yours is older, do that
once with this update.

### Other languages

For a language other than English, take the matching `.OSC` for your model and language from
`{{ files.localized }}`. Each of these holds English and one other language,
with the font pack that language needs, and Recovery installs the fonts with the firmware.
To switch between the two, open Settings and press {{ key("F3") }} on its first page.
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
{{ menu("Settings", "Files & USB", "USB", "USB controller") }} and set it to **Enabled** or **Disabled**,
then {{ menu("Settings", "Device", "Performance", "Restart device") }} to save it.

::: {.callout .try}
Open {{ menu("Settings", "Device", "About") }} and write the version down. Compare it with the newest
release when you next think about updating.
:::
