# OpenOSC user manuals

User manuals for the ZOYI ZT-703S and ZT-706S running [OpenOSC](https://github.com/bve/OpenOSC),
the open-source firmware by bve. One manual per instrument, as a web page and as A4 and Letter PDF.

The manuals assume no earlier knowledge: they start at the first key press, because we cannot know who will read
them, what that reader already knows, or what other help they will have. The one thing they take for granted is that
the reader reads English. They are written for a student, for a self-taught reader and for an engineer at the same
time. The ZT-706S manual goes on to the
inside of the instrument, as deep as we can take it, for people who repair or modify one and for people who want to
contribute to OpenOSC: knowing the hardware that it runs on is the first step. The manuals are about that hardware and
about using the instrument, not about the firmware's source code.

**To read a manual, you do not need anything in this repository.** Read the newest edition online at
[exabit-io.github.io/openosc-manual](https://exabit-io.github.io/openosc-manual/), or download the PDF for your
instrument from the newest edition on the [releases page](https://github.com/exabit-io/openosc-manual/releases): A4
or US Letter, with the practice sketches attached inside the PDF. Only the newest edition is kept up: the manuals
follow OpenOSC release by release. Found a mistake? Open an
[issue](https://github.com/exabit-io/openosc-manual/issues) and name the edition and the page.

The manuals are independent of ZOYI and of the OpenOSC project, and come without warranty: read the second
page of the PDF first.

The manuals are built, not maintained by hand:

- the **screenshots** are taken from the firmware's own screen code by its desktop emulator;
- the **sections** of derived chapters come from an inventory read out of the firmware's own tables,
  so a feature the firmware gains appears as a new, unwritten section;
- each build writes a **work list** of sections that are missing or out of date, which an AI agent
  works through under review. See [DESIGN.md](DESIGN.md).

Status: both manuals are written for the release named in `openosc.accepted.json`. While `openosc.lock`
names a newer one, `build/release/delta.md` lists what is still to do.

## Build

```sh
sudo apt-get install git gcc g++ libx11-dev pandoc      # pandoc 3.x
pip install jinja2 pyyaml weasyprint==70.0 schemdraw==0.19
python3 tools/build.py --board zt706s                   # web page, A4 PDF, Letter PDF
python3 tools/build.py --all --release                  # every board; a missing or stale section fails
```

Output: `build/<board>/OpenOSC-Manual-<NAME>-v<edition>.html`, `-A4.pdf`, `-Letter.pdf` (the edition is the OpenOSC
release and the manual's revision of it, `0.23.19-3`: `editions.yml`, and DESIGN.md "Publishing an edition") and
`worklist.json`.

The firmware is fetched for you: `tools/openosc.py` clones the OpenOSC release pinned in `openosc.lock`
into `./openosc` and applies `patches/`. Set `OPENOSC_ROOT` to build against your own checkout instead.
To move to a new firmware release: `python3 tools/openosc.py --pin v0.24.0`, rebuild, then
`python3 tools/release.py` lists what the release changes for the manual. The steps are in
[DESIGN.md](DESIGN.md), "When OpenOSC publishes a release".

## Layout

| Path | What it is |
| --- | --- |
| `manual.yml` | The book: parts and chapters in reading order. Hand-written chapters list their sections with a brief each; derived chapters name the inventory they come from |
| `chapters/<chapter>/<section>.md` | One section: Pandoc Markdown with Jinja2. Body only; the heading comes from `manual.yml` or the inventory |
| `boards/<board>.yml` | Facts about one instrument that the text reads |
| `shots.yml` | Every hand-declared screenshot: the emulator keys that reach the screen and its alternative text |
| `assets/manual.css` | One stylesheet for the web page and the PDF |
| `assets/footnotes.lua` | Print build: notes go to the foot of the page instead of the end of the book |
| `templates/` | The cover and the HTML page around Pandoc's output |
| `tools/build.py` | The build: firmware, fonts, screenshots, inventory, Jinja2, Pandoc, WeasyPrint |
| `tools/inventory.py`, `tools/inventory/*.cpp` | The feature inventory: host programs compiled against the firmware |
| `tools/shots.py`, `tools/fonts.py`, `tools/openosc.py` | Single steps of the build |
| `openosc.lock`, `patches/` | The firmware release the manual is built against, and changes it needs that OpenOSC has not merged yet |
| `openosc.accepted.json`, `reviews/<tag>.yml` | The release the text was last brought into line with, and the record of each move to a newer one |
| `tools/release.py` | What a new release changes for the manual, and what is still open |
| `tools/check.py`, `tools/pdf.py` | Checks on the text of a section, and on every page of the PDF |
| `circuits/`, `tools/circuits.py` | The practice circuits: data, drawings and computed numbers |
| `fonts.lock.json` | SHA-256 of the pinned font files |

Writing or changing a section: [AUTHORING.md](AUTHORING.md). How the automation works:
[DESIGN.md](DESIGN.md). Before a section is committed: `python3 tools/check.py <file>`.

## Licence

Copyright Exabit, Inc. Licensed under the GNU General Public License, version 3 only (GPL-3.0-only), the licence of OpenOSC,
so that any part can be contributed to it: see [LICENSE](LICENSE).

The fonts, Atkinson Hyperlegible Next and Atkinson Hyperlegible Mono (Braille Institute of America), are
under the SIL Open Font License 1.1. They are not stored here: the build downloads them from their
official repositories at a pinned commit and ships their licence file beside them.

This project is not affiliated with ZOYI. ZT-703S and ZT-706S are their products.
