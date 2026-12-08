{#! sources: LICENSE and README.md of the manual; tools/shots.py (how the screen pictures are made); openosc/LICENSE; openosc/README.md; openosc/CONTRIBUTING.md !#}
This manual and the OpenOSC firmware are both licensed under the GNU General Public License, version 3
(GPL-3.0). The licence text comes with the firmware source.

**The manual.** This manual is Copyright Exabit, Inc., licensed under GPL-3.0, the same licence as OpenOSC, so
that any part of it can be contributed to the project.

**The firmware.** OpenOSC is the open-source firmware by bve, its author and maintainer. It is licensed under
GPL-3.0. Anyone who gets a copy can get its source, under the same licence.

**Fonts.** The manual's own text is set in two typefaces, Atkinson Hyperlegible Next and Atkinson
Hyperlegible Mono, by the Braille Institute of America. They are under the SIL Open Font License 1.1. The
manual's files do not contain them; the build downloads them from their official source and keeps their
licence file beside them. The firmware uses IBM Plex Sans, Noto Sans Mono and Noto Sans SC, also under the
SIL Open Font License 1.1.

**Other components.** The firmware includes third-party code, each with its own licence file. The main ones
are STM32CubeH7 (ST), CMSIS-DSP (Arm, Apache-2.0), zlib (zlib licence), FatFs (ChaN), LVGL 9.6.0 (MIT) and
ArduinoJson 6.21.5 (MIT).

**This edition.** This edition describes OpenOSC {{ version }} on the {{ board.label }}. Every picture of a
screen in it was drawn by the screen code of that firmware, built for the {{ board.label }} and run on a computer.
None of them is a photograph of an instrument, and the readings in them are test values.

**Trademarks.** ZT-703S and ZT-706S are products of ZOYI. OpenOSC is not affiliated with or endorsed by ZOYI. Product names and trademarks belong to their owners.

**How to contribute.** Bug reports, test results from hardware, corrections to the documentation and code are
all welcome. The project's contribution guide, on its GitHub page, explains where to ask a question, how to
report a bug and how to open a pull request.
{% if board.id == "zt706s" %}
If you own a ZT-706S, your test reports are especially useful: the maintainer does not own one, and many features
are untested on that model.
{% endif %}

When you report a bug, do not attach your factory block backup. It contains your unit's own calibration, and
the report does not need it.
