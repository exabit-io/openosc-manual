# How the manual stays in step with the firmware

The aim: when the firmware gains, changes or loses a feature, the manual notices by itself, the
missing or outdated text is written by an AI agent under supervision, and a person only reviews a
pull request. No one maintains a list of sections by hand.

## The loop

```
firmware source ──► inventory ──► outline ──► work list ──► writer ──► reviewer ──► pull request
                       │                                       ▲
                       └──► screenshots ───────────────────────┘
                    (deterministic, CI)                    (AI agent)          (a person merges)
```

1. **Inventory** (`tools/inventory.py`). Host programs compiled against the firmware's own tables print
   what the instrument offers on each board: id, label, menu path, kind and a fingerprint. The menus of the
   keys are read twice: as the flat lists the firmware keeps (`panels`), and page by page as the keys show
   them (`pages`), where a row that opens a page names it. From the pages come the paths a reader can walk
   (`menu_paths`), against which `tools/check.py` holds every `menu(...)`, and the trees of the menu map. A row
   keeps its id when it moves to another page of its menu, and `shown` says on which page it is now.
2. **Outline** (`tools/build.py`, `derive:` in `manual.yml`). Derived chapters take their sections from
   the inventory. Hand-written chapters (safety, first steps, concepts) are few and listed in
   `manual.yml`.
3. **Work list** (`build/<board>/worklist.json`). Sections with no file are `missing`; sections
   whose recorded fingerprint differs from the inventory are `stale`.
4. **Writer.** For each item the agent reads `AUTHORING.md`, the item's feature record, its sources and
   its screenshots, and writes or updates one section file.
5. **Reviewer.** A second pass checks every statement of the changed files against the sources and the
   screenshots, and rejects what it cannot trace.
6. **Checks.** `build.py --all` must pass; `--release` fails while anything is missing or stale.
7. **Pull request.** The agent opens it with a summary of what changed and why. A person merges.

The same commands run in CI and in a local session, so the agent can work in either place.

## When OpenOSC publishes a release

The inventory only sees what has a row in a menu. A release also changes behaviour, wording, pictures
and documents, and none of that shows in the work list. So the repository names two releases, and a tool
lists everything that lies between them:

| File | Names |
| --- | --- |
| `openosc.lock` | the release the manual is built against: tag, commit, the wiki's commit, the release's file names |
| `openosc.accepted.json` | the release the text was last brought into line with, and a hash of every picture as it looked then |
| `reviews/<tag>.yml` | the record of the move to `<tag>`: one line per item from someone who looked |

```sh
python3 tools/openosc.py --latest        # is there a newer release than the lock?
python3 tools/openosc.py --pin v0.24.0   # move the lock (fix or drop any patch that no longer applies)
python3 tools/build.py --all             # both boards build; the work list names new Settings rows
python3 tools/cites.py v0.23.20 v0.24.0 boards/*.yml --apply   # the board files' source cites: new line numbers
python3 tools/release.py --record        # build/release/delta.md, and an empty record line per item
#   ... write, check, fill in the record ...
python3 tools/release.py --accept        # nothing open: the pinned release becomes the accepted one
```

`tools/release.py` compares the firmware, the wiki and the pictures at the two releases. Its items:

| Item | Found by | Closed by |
| --- | --- | --- |
| release | the tags between the two; their notes are fetched from GitHub | a record line: what the manual did about that release |
| section | the work list: a Settings row is new, or changed since its section was written | the section, with the row's fingerprint |
| text | a key of `locales/en.json` that the accepted release did not have | a section that quotes the text with `says()` or `menu()` (a text of two words or more; a single short word always needs a line), or a record line saying why none does |
| quote | a text the manual quotes that the firmware had and no longer has | the manual not quoting it any more |
| row | a row of a panel that is new, gone, or offers something else (choices, default, the variants it appears in) | a section that quotes the row's label and its panel's title, or a record line |
| panel | a panel class of the firmware that the inventory does not open | opening it in `panels_dump.cpp`, or naming it in `NOT_PANELS` with the reason |
| picture | a screenshot whose pixels differ from the accepted ones | a record line from someone who compared the two and checked `alt` and the text around it |
| screen | a screen the firmware's screen test gained | a picture in `shots.yml` that shows it, or a record line |
| source | a firmware file some section cites, when its content changed | a record line: what the diff means for the sections that cite it |
| wiki | a cited wiki page that changed, and every new page | a record line |
| language | `locales/languages.json` | a record line |
| file | the release's file names without the version | a record line |

A new feature nearly always leaves one of these traces: a release note, a new text, a new row, a changed
picture, a diff in a file that a section already cites. What leaves none is not user-visible. The record
is committed, so the person who merges the pull request reads every decision instead of trusting that
the release was read.

`build.py` prints the number of open items while the two files differ, and `--release` fails on any.

A patch of `patches/` or a change to a tool can change a picture while the release stays the same. Then
`tools/release.py` names every picture whose pixels are not the accepted ones (and `--strict` fails).
Someone looks at each, with its alt text and its caption, and `tools/release.py --accept` records them.

## Publishing an edition

An edition is numbered the way a Debian package is: the OpenOSC release it describes, a hyphen, and the
manual's own revision of that release, starting at 1 (`0.23.19-1`, `0.23.19-2`, `0.24.0-1`). `editions.yml`
lists them, newest first, each with what changed for a reader. The cover prints the revision, the second page
the whole number, and the files carry it: `OpenOSC-Manual-ZT706S-v0.23.19-3-Letter.pdf`.

A number names one document. A copy that left the house under a number, for a review for example, has used
that number up, even though it was never published: the next build that differs takes the next revision, and
the entry of the copy says that it was not published. That is why the first published edition for OpenOSC
0.23.19 is `0.23.19-3`: two copies went out for review before it.

```sh
python3 tools/edition.py                 # the edition this tree builds
#   ... the pull request is merged to main; in editions.yml the entry has its changes and today's date ...
git tag v0.23.19-3 && git push origin v0.23.19-3
```

The tag starts the workflow `Publish an edition`. It refuses a tag that is not the edition the tree builds,
or that is not on `main`; it runs the checks and the build with `--release` and `tools/release.py --strict`,
so nothing is missing, stale, open or unaccepted; then it makes a release on GitHub whose files are every
board's A4 and Letter PDF, the sketches of the practice part, and `SHA256SUMS`. The release carries GitHub's
"Latest" label: an edition is a finished publication of ours, also when the firmware it describes is a
pre-release (the release notes and the notice page say that it is one).

The manual follows OpenOSC release by release, and only its newest edition is kept up: the notice page says so.
The repository's website (GitHub Pages) shows that edition and nothing older. The workflow `Publish the web
edition` rebuilds it when `main` moves: `tools/site.py` puts each board's web page behind a small front page.
An edition without a date in `editions.yml` is not deployed.

- **The same OpenOSC release again** (corrections, new pictures): add the next revision on top of
  `editions.yml` with its changes, merge, tag `v0.23.19-4`. An entry that has been published is never edited.
- **A new OpenOSC release**: `0.24.0-1`, after the steps of "When OpenOSC publishes a release".
- **An older OpenOSC release** is not corrected any more. (The workflow would still accept a tag on a branch
  `edition/0.23.19` made from that edition's tag, should that ever be wanted.)

A tree pinned to a release with no entry yet builds an unpublished `<release>-1`, so the daily watch needs no
entry. While `publication.public` in `manual.yml` is false the manual prints no address (`downloads` is empty):
releases of a private repository open only for its members.

## What exists

| Piece | State |
| --- | --- |
| Own repository building against a pinned OpenOSC release (`openosc.lock`, `patches/`) | works |
| Build: fonts, screenshots, Jinja2, Pandoc, WeasyPrint, both boards, A4 and Letter | works |
| Page-foot footnotes, cross references with page numbers, numbered figures | works |
| Practice circuits: data in `circuits/`, drawings and computed numbers from `tools/circuits.py`, shopping list and feature coverage derived | works: 26 sections |
| Page check: every page of every PDF is searched for text or pictures beyond the page (`tools/pdf.py`); the build fails and names page and section | works |
| Screenshots from the emulator (`keys:`) and from the firmware's screen test (`tool: screens`), declared in `shots.yml` | works: meter and scope screens by keys; 31 fixture screens per board at v0.23.19 (trigger panel, FFT, decoder, generator, Bode, thermocouple, voltage warning, notice). The screen test draws views without the controller, so `patches/0007` sets F1 to F4 in each fixture the way the controller would, and adds a finished Bode sweep and the warning sign on a low voltage |
| Inventory of the Settings menu, per board | works (85 features on the ZT706S at v0.23.19) |
| Inventory of every panel: rows, kinds, choices, defaults (`panels_dump.cpp`); `choices()`, `default()`, `panel()`, `settings_tree()` for templates; the menu map is printed from it | works (92 panels, 398 rows on the ZT706S at v0.24.3) |
| Inventory of the menus as the keys show them, nested pages included, and the pages each choice changes; `row_path()` for templates; `menu(...)` paths checked in every menu | works (39 pages on the ZT706S, 40 on the ZT703S) |
| Inventory of every firmware text (`locales/en.json`) and of the languages; `languages` and `release_files` for templates | works |
| Derived Settings chapter, work list, stale detection | works |
| Release tracking: `tools/release.py`, `openosc.accepted.json`, `reviews/<tag>.yml` | works; first used for v0.23.3 to v0.23.19 (142 items) |
| Text checks (`tools/check.py`): keys, Settings paths, menu items against the firmware's texts, cited files against the firmware's tree, doubled words | works |
| Page breaks: a heading alone at the foot of a page or a table row cut in two fails the build | works |
| `--board` for the emulator | pull request bve/OpenOSC#344; carried in `patches/` until merged |
| `--board` for the screen test; settled time base in the emulator and the screen test | carried in `patches/`, not yet proposed to OpenOSC |
| Patches as one stack: `tools/openosc.py` remembers which stack a checkout carries and re-applies all of it when a patch changes | works |
| A notice page after the cover (`templates/notice.html`): what the manual is, what was checked, the disclaimer | works |
| Printed page numbers: `tools/pdf.py` compares every "(page N)" and every number of the contents with the page its target is on, sets the ones WeasyPrint left a page behind and lays the book out again; one that stays wrong fails the build | works (0.23.19-1 printed three that were one page low) |
| A section with `page: own` that runs onto a second page fails the build (`tools/pdf.py`) | works |
| Subsections: every `###` and `####` heading inside a section gets an anchor, and a `ref()` whose text is such a heading's title lands on it, not on the head of its section a page earlier | works (62 references on the ZT-706S at 0.23.19-4) |
| Web addresses in the text are links in the web page and the PDF (`+autolink_bare_uris`); the cover picture carries its screenshot's description | works |
| An information page of Settings (About, Storage, Memory) counts as a section: a new one is reported missing, a changed one stale | works |
| Tagged PDFs: headings, lists, tables and each picture's text are marked for screen readers; a drawing's text is its `<title>` (`described()` in `tools/build.py`) | works |
| The sketches inside every PDF as attached files (`tools/pdf.py --attach`), described by their first line | works |
| Sketches compiled on the host (`tools/sketches.py`, `tools/sketch_host/`): each sketch as C++ against stand-ins for the Arduino core and the Wire, SPI and OneWire libraries, warnings as errors, then run; the 1-Wire sketch against a sensor and four faults. The build runs it | works |
| Sketches on a real board (`tools/sketches.py --board PORT`, needs `arduino-cli`, the core arduino:avr, the library OneWire and an Uno): compiled for the Uno and the Nano, loaded onto the Uno and verified, the output of the printing sketches read back; versions and the SHA-256 of each file go to `circuits/sketches/tested.yml`, which the practice part prints. A sketch that changed since stops the build | done once, 2026-12-09, by hand on the lab machine; not in CI. The signals were not looked at with an oscilloscope |
| Every battery in the circuit drawings from one helper (`cell()` in `tools/circuits.py`) that reads the drawn plates back and fails the build when the long plate is not at the plus end | works |
| Panels the build cannot read (`panels_elsewhere` in `manual.yml`): the menu map names them, and the build fails when the firmware gains a list of rows inside a source file that is not named there | works: the Bode setup page, the Wireless Module panel, the Layout pages |

## What is next, in order

1. **More dumpers.** Done for the panels: `tools/inventory/panels_dump.cpp` opens every panel class of
   the firmware (`ui::PropertyList`) and prints its rows, kinds, choices and, for a setting, the default.
   A panel class the firmware adds is reported (`unwalked`, a `panel` item of `tools/release.py`) until
   it is opened in that file. Which page a row opens is not in the firmware's lists (its controller decides),
   so the dumper has a function per menu that says it, and stops at a row of the kind Page that has no answer.
   A page is tried with each choice of its own, one choice at a time: a row that needs two choices at once is
   not found. Not read yet: the Bode analyzer's setup rows, the Layout pages, the range
   of a number row, and the SCPI command tree. The derived Settings chapter could print each row's
   choices and default under its heading by itself; today a section calls `choices()` and `default()`.
2. **Screenshots per feature.** Drive the firmware's views to each inventory item and capture it, so a
   derived section's picture needs no hand-written key sequence. Not reachable yet: the Settings pages,
   the other instrument panels (Channel, Acquisition, Measurements, Display), cursors, zoom, and
   anything that needs a key press inside the oscilloscope.
3. **The agent.** `agent/WRITER.md` and `agent/REVIEWER.md` (the two task descriptions), a command that
   hands the agent one work-list item with its context, and a workflow that runs it when the work list
   is not empty and opens the pull request. It runs in CI with an API key as a repository secret, and
   the same command runs in a local session.
4. **Checks on the text.** Done for keys, Settings paths, menu items and cited files. Open: a `says()`
   text that is in neither the catalogue nor a source literal is only a warning, because readings and
   composed status words are not texts of the firmware; they need their own helper before the warning
   can become an error.
5. **Recovery screens.** Recovery draws with its own text renderer; it needs its own small host harness.
6. **Releases.** Done for the PDFs and the sketches, and for the web pages ("Publishing an edition": the
   repository's website shows the newest edition).
   The workflow `Watch for a new OpenOSC release` builds against a new tag by itself and files the list
   of what it changes as an issue; moving the lock is still a person's or the agent's commit.
