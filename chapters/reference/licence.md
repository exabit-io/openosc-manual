{#! sources: LICENSE and README.md of the manual; tools/shots.py (how the screen pictures are made); openosc/LICENSE; openosc/README.md; openosc/CONTRIBUTING.md; templates/notice.html (the notice page) !#}
This manual and the OpenOSC firmware are both licensed under the GNU General Public License, version 3
(GPL-3.0). The licence text comes with the firmware source and with the manual's source. The notice at the front of this manual says what was
checked and whose risk the work is, and carries the disclaimer of warranty and the limitation of liability: they
apply to the whole manual.

**The manual.** This manual is Copyright Exabit, Inc., licensed under version 3 of that licence only (GPL-3.0-only),
the licence of OpenOSC, so that any part of it can be contributed to the project. The notice at the front adds a
permission to hand out printed and PDF copies, and says what to keep when you give the manual to others.

**The firmware.** OpenOSC is the open-source firmware by bve, its author and maintainer. It is licensed under
GPL-3.0. Anyone who gets a copy can get its source, under the same licence.

**Fonts.** The manual's own text is set in two typefaces, Atkinson Hyperlegible Next and Atkinson
Hyperlegible Mono, by the Braille Institute of America. They are under the SIL Open Font License 1.1. The
manual's source files do not contain them: building the manual from its source downloads them from their official
source and keeps their licence file beside them. A PDF of the manual carries inside it the parts of them it uses, so
it needs nothing downloaded to be read or printed. A few characters these typefaces do not have are taken from fonts
installed on the computer that built the PDF; its font properties list them. The firmware uses IBM Plex Sans, Noto Sans Mono and Noto Sans SC, also under the
SIL Open Font License 1.1.

**Other components.** The firmware includes third-party code, each with its own licence file. The main ones
are STM32CubeH7 (ST), CMSIS-DSP (Arm, Apache-2.0), zlib (zlib licence), FatFs (ChaN), LVGL 9.6.0 (MIT) and
ArduinoJson 6.21.5 (MIT).

**The pictures.** The pictures of a screen in this edition were drawn by the screen code of OpenOSC
{{ version }}, built for the {{ board.label }} and run on a computer, and the readings in them are test values or
calculated.{% if board.inside is defined %} The exceptions say so in their captions: four screenshots that an instrument saved itself, and the
photographs of the inside of one instrument, which we took. The photographs are Copyright Exabit, Inc., under the same
licence as the text.{% else %} None of them is a photograph of an instrument.{% endif +%}

**This edition.** This is edition {{ edition }} of the manual: it describes OpenOSC {{ version }}, and it is the
manual's revision {{ revision }} for that release.{% if downloads %} The manual follows OpenOSC release by release, and only
its newest edition is kept up: a newer edition replaces this one, and an edition for an earlier release of OpenOSC is no
longer corrected. The newest edition, the sketches and the list of
what changed in each edition are published at {{ downloads }}. Look there for corrections before you rely on a page.{% endif %}
{%- if corrections %} If you find a mistake in this manual, report it at {{ corrections }}, with the edition ({{ edition }}), the section number (the number before its heading) and, in the HTML, the link to the section, or the page in the PDF. Do not report it to the OpenOSC project: its author did not write this manual.{% endif +%}

**Trademarks.** ZT-703S and ZT-706S are products of ZOYI. OpenOSC is not affiliated with or endorsed by ZOYI.

**How to contribute.** Bug reports, test results from hardware, corrections to the project's own documentation and code
are all welcome. The project's contribution guide, on its GitHub page, explains where to ask a question, how to
report a bug and how to open a pull request.{% if corrections %} This manual has its own guide, for reports on the manual and
changes to it: {{ corrections | replace("/issues", "/blob/main/CONTRIBUTING.md") }}.{% endif +%}
{% if board.id == "zt706s" %}
If you own a ZT-706S, your test reports are especially useful: the maintainer does not own one, and many features
are untested on that model.
{% endif %}

When you report a bug, do not attach your factory block backup. It contains your unit's own calibration, and
the report does not need it.
