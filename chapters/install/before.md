{#! sources: README.md; wiki:Installation; wiki:Supported-Devices; wiki:Releases-and-Versioning; src:locales/languages.json; release:v0.23.8; release:v0.23.10; release:v0.24.3; web:ZOYI UK, Official ZOYI UK Stores, https://zoyi.co.uk/content/9-official-stores; web:ZOYI, Product Downloads, https://zotektools.com/?support/ !#}
{% set files = namespace() %}
{% for name in release_files %}
{% if board.name in name and name.endswith(".ZTK") %}{% set files.recovery = name %}{% endif %}
{% if board.name in name and name.endswith(".OSC") %}{% set files.firmware = name %}{% endif %}
{% if "Localized" in name %}{% set files.localized = name %}{% endif %}
{% endfor %}
{% set others = languages | rejectattr("code", "equalto", "en") | list %}
Collect everything before you touch the instrument. You do this once, and it saves you from stopping
halfway.

::: {.callout .jargon}
**Firmware** is the program stored inside an instrument that makes it work. The **factory firmware**
is the one it came with.
:::

### Know the risk

::: {.callout .safety}
OpenOSC is in active development. If you need the factory firmware's established behaviour, keep it.
The project says it plainly: you install the firmware at your own risk.
:::

**Test status of the {{ board.label }}.** {{ board.status }}
For this release, {{ version }}, the author writes that the firmware was tried on a ZT-703S, and that the ZT-706S firmware and
both Recovery files were checked without an instrument.

### Check which model you have

Look at the label on your instrument. This manual is for the **{{ board.name }}**. Each model has its
own files, and Recovery refuses a file made for the other one. A case or a screen that looks alike does not show that a clone
has the same board inside: if you are not sure which model yours is, ask in the project's
[Discussions](https://github.com/bve/OpenOSC/discussions) before you install anything.

### What you need

1. **The instrument, charged.** See {{ ref("safety/battery", "Battery and charging") }}.
2. **A computer** with a USB port.
3. **A USB cable that carries data**, not a cable that only charges.
4. **Two files for OpenOSC {{ version }}**, from the page of that release,
   <https://github.com/bve/OpenOSC/releases/tag/v{{ version }}>:

   - `{{ files.recovery }}`, for step 1;
   - `{{ files.firmware }}`, for step 2.

5. **The manufacturer's firmware file** (`.ZTK`) for your model, from the manufacturer's own website: its
   page *{{ board.factory.downloads_title }}*, <{{ board.factory.downloads }}>, in the row
   **{{ board.factory.row }}**. The site may change.
{% if not board.factory.firmware_listed %}
   We saw that row but did not open it, so we cannot say whether the file is there.
{% endif %}
   You need the file only to go back, but it is wise to have it before you change anything. See
   {{ ref("install/back-to-stock", "Going back to the factory firmware") }}.

This manual describes OpenOSC {{ version }}.
{% if prerelease %}
The releases page marks that release as *Pre-release*: it is a test build, not a stable release.
{% else %}
A release that the releases page marks as *Pre-release* is a test build.
{% endif %}
The one it marks as *Latest* may be older than this manual.

For a language other than English, download `{{ files.localized }}` as well,
and take the `.OSC` for your model and language out of it. The plain `.OSC` is English only. The other
languages are {% for language in others %}{{ language.english }}{% if loop.revindex > 2 %}, {% elif loop.revindex == 2 %} and {% endif %}{% endfor %}.

The files on the releases page with `ESP32` in their names are for the optional
{{ ref("settings/wireless-module", "Wireless Module") }}. You do not need them to install OpenOSC.

::: {.callout}
All these files must be for **{{ board.name }}**. Check the name before you copy anything.
:::

### Check that the download is intact

A **checksum** is a long number worked out from every byte of a file. If a download is damaged, the
number changes. The release's page lists, under **SHA-256**, the checksum of every file of OpenOSC. The
manufacturer's file is not on that list.

1. Work out the checksum of each OpenOSC file you downloaded. If you took the localised ZIP, check the ZIP
   itself, before you take your `.OSC` out of it:
   - Windows: `certutil -hashfile FILE SHA256`
   - macOS: `shasum -a 256 FILE`
   - Linux: `sha256sum FILE`
2. Compare it with the one on the release's page. The two must be identical.
3. If they differ, delete the file and download it again.

Replace `FILE` with the name of the file.

::: {.callout .try}
Make a folder on your computer called after your instrument. Put the two OpenOSC files, the
manufacturer's file and a note of the checksums in it. You will be glad of it the day you want to
go back.
:::
