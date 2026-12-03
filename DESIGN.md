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
   what the instrument offers on each board: id, label, menu path, kind and a fingerprint.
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

## What exists

| Piece | State |
| --- | --- |
| Own repository building against a pinned OpenOSC release (`openosc.lock`, `patches/`) | works |
| Build: fonts, screenshots, Jinja2, Pandoc, WeasyPrint, both boards, A4 and Letter | works |
| Page-foot footnotes, cross references with page numbers, numbered figures | works |
| Practice circuits: data in `circuits/`, drawings and computed numbers from `tools/circuits.py`, shopping list and feature coverage derived | works: 15 circuits, 2 sections written |
| Page check: every page of every PDF is searched for text or pictures beyond the page (`tools/pdf.py`); the build fails and names page and section | works |
| Screenshots from the emulator (`keys:`) and from the firmware's screen test (`tool: screens`), declared in `shots.yml` | works: meter and scope screens by keys; 23 fixture screens per board (trigger panel, FFT, decoder, generator, Bode, thermocouple, notice) |
| Inventory of the Settings menu, per board | works (81 features on the ZT706S) |
| Derived Settings chapter, work list, stale detection | works |
| `--board` for the emulator | pull request bve/OpenOSC#344; carried in `patches/` until merged |
| `--board` for the screen test; settled time base in the emulator and the screen test | carried in `patches/`, not yet proposed to OpenOSC |

## What is next, in order

1. **More dumpers.** The instrument panels (Channel, Acquisition, Measurements, DMM, Bode) through the
   tables behind the SCPI menu commands (`src/scpi/menu.cpp`), the settings paths (`SettingPaths`), and
   the function lists: meter functions, trigger types, decoders, generator shapes, measurements.
2. **Screenshots per feature.** Drive the firmware's views to each inventory item and capture it, so a
   derived section's picture needs no hand-written key sequence. Not reachable yet: the Settings pages,
   the other instrument panels (Channel, Acquisition, Measurements, Display), cursors, zoom, and
   anything that needs a key press inside the oscilloscope.
3. **The agent.** `agent/WRITER.md` and `agent/REVIEWER.md` (the two task descriptions), a command that
   hands the agent one work-list item with its context, and a workflow that runs it when the work list
   is not empty and opens the pull request. It runs in CI with an API key as a repository secret, and
   the same command runs in a local session.
4. **Checks on the text.** Every key, menu path and screen text a section names must exist in the
   inventory or the English catalogue (`locales/en.json`); every `ref()` and `shot()` resolves; section
   length stays in range.
5. **Recovery screens.** Recovery draws with its own text renderer; it needs its own small host harness.
6. **Releases.** Build on every new OpenOSC tag (`tools/openosc.py --pin`), attach the PDFs to a release
   here, and offer the finished ZT706S manual to OpenOSC.
