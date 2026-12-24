# Writing the manual

Read this once before you write or change a section. It applies to people and to language models alike.

## The reader

Someone who has just unpacked the instrument. They have never used an oscilloscope, they may have used a
cheap multimeter, and they have no training in electronics beyond videos and curiosity. They are
intelligent and willing to read. They do not know the words yet.

So every section answers three questions, in this order:

1. **What is it for?** In everyday terms, before any key is named.
2. **When would I use it?** One concrete situation the reader can picture.
3. **How do I do it?** Numbered steps, one action each, with what the screen shows afterwards.

Then, where it applies: what can go wrong and how it looks, and a small exercise on something harmless.

## Rules for the text

- Write to "you". Use short sentences and the plain word. Say a thing once.
- Explain a term the first time it appears, in an "In plain words" box if it needs more than a clause.
- One step is one action. Start it with the verb. Say what the reader should see after it.
- Never assume a previous section was read: link to it with `ref()` instead.
- No specification, limit or key is ever guessed. If the sources do not say it, leave it out and add a
  line to the section's entry in `manual.yml` under `open:` saying what is missing.
- Name keys, menu rows and screen texts exactly as the instrument shows them. The English texts are in
  `openosc/locales/en.json`; the menu structure is in the feature inventory (`build/<board>/inventory.json`)
  and the wiki's Menu Map.
- Anything about voltage limits, mains or current comes only from the manufacturer's manual and the
  wiki's cautions, word for word in meaning. Do not soften a warning and do not add reassurance.
- Say so when a feature is untested on the board (`{{ board.status }}`).
- A section is 300 to 900 words. Longer means it is two sections: split it in `manual.yml`.

## Where the facts come from

Each section in `manual.yml` lists its `sources`:

| Source | Where |
| --- | --- |
| `wiki:<Page>` | `git clone https://github.com/bve/OpenOSC.wiki.git`, file `<Page>.md` |
| `src:<path>`, `docs/...`, `README.md` | the firmware checkout: `./openosc` after a build, or `OPENOSC_ROOT` |
| `zoyi:<topic>` | the manufacturer's manual for the instrument (not in this repository) |
| `issue:<n>` | the issue of that number on GitHub |
| `release:<tag>` | the notes of that release on GitHub (`build/release/delta.md` prints them) |
| `board:<key>` | a fact in `boards/<board>.yml`, whose comment names where it comes from |

When the wiki and the source code disagree, the source code of this checkout is right. A release note is
the maintainer's claim: where the source lets you check it, check it.

**The sources line is read by tools.** A firmware file is cited by its path from the top of the firmware
checkout (`src:include/openosc/measurement/dmm/terminals.hpp`; a line range may follow,
`src:src/generator/waveform.cpp:69-78`). `tools/check.py` refuses a path the firmware does not have. When
a later release changes a cited file or wiki page, `tools/release.py` names your section as one to read
again. So cite the file a fact really comes from, and only files you read.

**Lists the firmware knows are not typed.** `languages` holds the languages of the firmware in its own
order (`language.english`, `language.name`, `language.code`; `languages | length` for the number), and
`release_files` the names of the files attached to the pinned release.

**What a row offers is not typed either.** `tools/inventory.py` reads every panel of the firmware: the
Settings pages, the multimeter's menu and its pages, the oscilloscope's panels, the generator's two
panels. `build/<board>/inventory.json` has them under `panels` (as the firmware builds them), `pages` (the menus
as the keys show them, one page at a time) and `rows` (one entry per row, with an id). In a section:

| Write | To print |
| --- | --- |
| `{{ choices("settings/display/adjustment-popups") }}` | the row's choices as the screen names them: Off, DMM, Scope, Both |
| `{{ default("settings/device/power/generator-reference") }}` | what a Settings row is set to on an instrument nobody has changed |
| `{{ panel("scope/trigger") }}` | the whole menu as a tree, page inside page, as the keys show it (the menu map is made of these) |
| `{{ row_path("panel/scope/decoder/decoder-baud") }}` | the way to a row of a menu that a key opens: Analyze › Protocol decoder › Protocol settings › Baud. Use it instead of a typed `menu(...)` where the row is likely to move |
| `{{ settings_tree() }}` | the whole Settings menu as a tree |

When a release adds a choice to a row, the text that prints its choices follows by itself, and
`tools/release.py` lists the row so that someone reads the prose around it. Before you write where a row
is or what it offers, look it up there, not in another section.

**What a section could not establish** is an open note. For a section listed in `manual.yml`, it goes in
the section's `open:` list. For a generated section (a Settings row), write it in the file, one line per
note under the fingerprint line: `{#! open: nobody has seen this row on a ZT-706S !#}`. The build collects
all of them in `build/<board>/worklist.json` under `open`.

**What is printed on the instrument** (`board.markings`), the leaflet of the probe in the box
(`board.probe`) and the table on the box (`board.box`) are in the board file. Print a limit from there
with `{{ board.markings.ma_jack }}`, never by typing it: a limit typed in two places will one day differ.
`board.markings_seen` says how good the fact is. `instrument` means it was read off a real instrument.
`manual` means it is only what the manufacturer's manual draws, and the text must tell the reader to
check their own instrument. The manufacturer's manual for the ZT-706S draws the markings of the ZT-703S,
so a drawing is not proof of what a case says.

## Nothing may leave the page

The build looks at every page of every PDF (`tools/pdf.py`) and fails when text or a picture reaches
beyond the page: a PDF viewer cuts such content off without a word. `build/<board>/layout-<size>.json`
lists what was found, with the page and the section. The usual causes and their cures:

- **A table with a long piece that cannot wrap.** `says()` and `menu()` already let long texts wrap.
  For anything else, shorten the cell or move the long item out of the table.
- **A long line of a file, or a drawing made of text.** Put it in a code block with the class `wide`
  (` ```{.wide} `): the type is small enough for 100 characters on a line. Not inline code: a long
  inline code token breaks in the middle and still hangs over the edge a little.
- **Columns of a wide table.** Pandoc takes the relative widths from the numbers of dashes in the line
  under the heading: `|---|------|------|` gives the first column a fifth of the width.

The same check fails on a **heading left alone at the foot of a page** and on a **table row cut in two
by a page break**. The style sheet prevents both (a table breaks only between rows, and its head stays
with the first row), so a failure means something new: tell whoever looks after `assets/manual.css`.

## What a section file looks like

`chapters/<chapter id>/<section id>.md`, and `index.md` for the text under a chapter heading.
The file is Pandoc Markdown rendered by Jinja2 first. It has **no top heading**: the title and the id
come from `manual.yml`. Use `###` for headings inside a section.

Every file starts with a line naming the sources you actually used, so a reviewer can check the text
against them: `{#! sources: wiki:Multimeter; src:src/ui/settings/catalog.cpp; screenshot dmm-hold !#}`.
`tools/check.py` checks what a machine can check: run it on your file before you commit.

| Write | To get |
| --- | --- |
| `{{ key("MENU") }}` | a key as printed on the case |
| `{{ menu("Settings", "Display", "Brightness") }}` | a path through menus. Start it at the menu's name: Settings, or one of the menus the keys open (Analyze, Channel, Trigger, Measurement, Wave, Params). `tools/check.py` then follows it page by page on the board it checks, and names the nearest right path when it is wrong |
| `{{ says("HOLD") }}` | text exactly as the screen shows it |
| `{{ shot("dmm-vdc", "Caption.") }}` | a numbered screenshot from `shots.yml` |
| `{{ ref("dmm-first/battery", "Measure a battery") }}` | a link to a section (`chapter/section`) or chapter; the PDF adds the page. When the text is the title of a `###` or `####` heading inside that section, the link lands on that heading: write `ref("dmm-tools/ranges", "When the range is overloaded")` and the reader arrives at the subsection. To send the reader to the head of the section, give the section's own title as the text |
| `{{ constant("voltage_warning.min_volts") }}` | a limit of the firmware that no row shows, read from the firmware's own header (`tools/inventory/panels_dump.cpp`, at the end): today `voltage_warning.min_volts`, `.max_volts`, `.release_percent` and `roll.from_ms_per_div` (the time per division from which Roll exists). Ask for another one instead of typing a number from the source |
| `{{ edition }}`, `{{ revision }}`, `{{ downloads }}`, `{{ corrections }}` | the edition (`0.23.19-2`), the manual's revision of that OpenOSC release (`2`), the address where the newest edition, the sketches and the list of changes are published, and the address where a reader reports a mistake in this manual. The two addresses are empty while the repository is private: write `{% if downloads %}...{% else %}...{% endif %}` and never type an address |
| `{{ attached_sketches }}` | the names of the sketch files that every PDF carries inside it as attachments. Text about them is for the PDF only: put it in `[...]{.print-only}` |
| `{{ sketch_test }}` | what was done with the sketches on the Arduino tools and on a real board: `.date`, `.tool`, `.core`, `.library`, `.compiled_for`, `.run_on`, `.sketches.<name>.seen` (`circuits/sketches/tested.yml`). Say nothing about a sketch on a board that is not in it |
| `{{ row_number("panel/meter/measurement/meter-session-log") }}`, `{{ says(row_after("...")) }}`, `{{ row_page("settings/device/memory") }}` | where a row stands in its list, counted in the firmware's own list: "fifteenth", the name of the row just above it, and for a Settings row the page it is on ("second"). For a row of a menu the list is the page that shows the row, which another row may open: name that page as well, with `row_path()` or `menu()`. The first row of a page has no `row_after()`. Never type a position: a release moves rows. `row_page()` is for Settings rows only (a panel shows three, four or five rows a page, by the notice above them). The build stops for a row whose place depends on another row's choice: word that one by its neighbour in the case you describe. Row ids: `python3 tools/inventory.py --board zt706s --print` |
| `{{ panels_elsewhere() }}` | for the menu map: the panels that its trees do not show, each with the sections that describe it (`panels_elsewhere` in `manual.yml`, checked against the firmware) |
| `{% if board.front_panel is defined %}{{ front("The front of the instrument.") }}{% endif %}` | our own drawing of the front: screen, keys and jacks with the words on the case, from the board file. Only the ZT-706S has one: nobody on the manual has seen the front of a ZT-703S |
| `{{ place("save") }}` and `{{ ref("scope-bode/run#save", "Save the sweep") }}` | a link to a place inside a section: `place()` marks it at the start of a step or paragraph and prints nothing. Use it when the step is more than a page after the section's heading, so that the page the PDF prints is the right one |
| `{{ board.label }}`, `{{ board.dmm.counts_text }}` | a fact from `boards/<board>.yml` |
| `{% if board.id == "zt706s" %} ... {% endif %}` | text for one board only |
| `text^[A note.]` | a footnote: foot of the page in the PDF, end of the page on the web |
| `{#! not printed !#}` | a comment (plain `{#` belongs to Pandoc) |

Boxes are fenced divs: `::: {.callout .safety}` ... `:::`. The kinds are `safety` (can hurt you or the
instrument), `try` (an exercise), `jargon` (a term explained), `tip` (a shortcut), `why` (why it
matters) and plain `.callout` (a note). Two screenshots side by side go in `::: {.shots}`.

A whole section that exists on one board only gets `boards: [zt703s]` in `manual.yml`, not an `if`.

## Sections that come from the firmware

A chapter marked `derive:` in `manual.yml` has no section list. Its sections are generated from the
feature inventory (`tools/inventory.py`), which small host programs read out of the firmware's
own tables for each board. Today that is the Settings menu: one section per page, one subsection per
row, each in its own file named after the feature id, for example
`chapters/settings/display/brightness.md` for `settings/display/brightness`.

- The build writes `build/<board>/worklist.json`: every section that is `missing` (no file yet)
  or `stale` (the firmware changed the feature since the file was written), with the feature's label,
  menu path and fingerprint. That list is the job queue.
- The first line of a derived section records the fingerprint it was written for:
  `{#! fingerprint: 1c32cd66048fc387 !#}`. Copy it from the work list. When you update a stale section,
  check the text against the changed feature first, then update the line. A feature that differs
  between boards has a fingerprint per board: list them all on the line, separated by spaces. A
  page's own text (`index.md`) carries no fingerprint.
- Do not add, rename or delete these files to change the book. Change the firmware table, or the
  dumper in `tools/inventory/`, and the sections follow.

## Screenshots

Never describe a screen you have not looked at. To add one:

1. Add an entry to `shots.yml`: an id, the emulator `keys` that reach the screen (see the
   docstring of `openosc/scripts/emulator.py`) and `alt`, a sentence saying what the screen shows.
2. Run `python3 tools/shots.py --board zt706s --only <id>` and open
   `build/zt706s/shots/<id>.png`. Two ids with the same picture fail the run: that means the
   keys did nothing.
3. Use it with `shot()`. Check the other board too; the same keys can give a different screen.

The emulator reaches the multimeter and oscilloscope screens. A second source covers more: the
firmware's own screen test draws the trigger panel, FFT, decoder panel and table, the generator and its
Wave panel, the Bode plot, results and table, the thermocouple views and a notice, each from a fixed
example. `python3 tools/shots.py --board zt706s --screens` writes them all to
`build/zt706s/screens/` (open `index.html` there to see them at once) and lists their names. Declare one
in `shots.yml` as `{tool: screens, screen: scope-trigger, alt: "..."}` and use it with `shot()` like any
other. A screen neither source reaches has no picture: describe it in words and add the missing screen
to `open:` in `manual.yml`.

## Practice circuits

The chapter `practice` has one section per circuit of `circuits/circuits.yml`. The circuit's drawing,
its parts list, its numbers and its citation all come from the data: a section never types a part
value, a frequency or a page number.

| In the text | Gives |
| --- | --- |
| `{{ circuit("rc-lowpass", "Caption.") }}` | the drawing as a numbered figure (drawn by `tools/circuits.py`) |
| `{{ bom("rc-lowpass") }}` | the parts list as a table |
| `{% set c = circuits["rc-lowpass"].facts %}` then `{{ c.cutoff }}` | a number worked out from the part values, with its unit |
| `{{ book("rc-lowpass") }}` | where the book teaches the circuit: section, title, printed page |
| `{{ shopping() }}`, `{{ coverage() }}` | the shopping list; the table of which circuit exercises which section |
| `{{ sketch("serial_uart") }}` | the sketch `circuits/sketches/serial_uart/serial_uart.ino`, printed as code (lines of at most 100 characters) |

`python3 tools/circuits.py` draws every circuit to `build/circuits/` and prints every fact. A number you
need that is not among the facts is added to the circuit's function in `tools/circuits.py`, not typed.

A circuit section has this order (see `chapters/practice/rc-lowpass.md` and `timer-astable.md`): two or
three sentences on what the circuit is; **What it teaches**; the drawing; **What you need** with the
parts list; **Build it**, numbered, naming every part as the drawing does; one or more **Measure it**
parts, numbered, each ending in what the reader should see, with the numbers from the facts; **When it
goes wrong**; one thing to try; **Read more** with the citation.

- **Link, do not repeat.** How to start a Bode plot, set the trigger or read a readout is in its own
  section. Name the section with `ref()` and say only what is particular to this circuit.
- **Say how exact the number is.** Resistors of the packs are within a hundredth of their value.
  Ceramic and electrolytic capacitors can be a fifth away, and a battery is rarely exactly 9 V.
- **The book is cited, never copied.** *The Art of Electronics* is under copyright. No figure, no
  sentence, no table and no component value from one of its figures goes into this repository, and
  neither does the book file. The circuits here are standard ones with values of our own; the book is
  where the reader learns why they work. Cite the printed page (the page of the PDF minus 33).
- **Safe by construction.** Every circuit runs from a 9 V battery or from the instrument's generator.
  A circuit that needs anything else does not belong in this chapter.
- **Sketches** for the small computer board are files in `circuits/sketches/<name>/<name>.ino` and are
  printed in the section "The sketches" with `sketch()`. A circuit section links that section and names
  the sketch; it does not print the code itself. Numbers a section quotes from a sketch are read out of
  the file by `tools/circuits.py`, never typed.
- **A new circuit** needs an entry in `circuits/circuits.yml` (parts, `book`, `exercises`, `alt`), its
  parts in `circuits/parts.yml`, a drawing function and, for its numbers, a facts function in
  `tools/circuits.py`, and a section in `manual.yml`. Look at the drawing before you describe it.

## When the firmware moves to a new release

`python3 tools/release.py` (after a build of both boards) writes `build/release/delta.md`: everything
the new release changes that the manual could be touched by. Each item names the sections that cite or
show the thing, and for a changed source file the command that shows the diff. What closes an item:

- A **new Settings row**: write its section, with its fingerprint line.
- A **new text** of the firmware: quote it with `says()` or `menu()` where the manual explains the
  feature. If the manual deliberately says nothing about it, the record gets a line saying why.
- A **text the manual quotes that is gone**: correct the section. Nothing else closes it.
- A **changed picture**: put the old and the new one side by side, then read its `alt` in `shots.yml`
  and every sentence that describes it. Then one record line.
- A **changed source or wiki page**: read the diff with the citing sections beside it. One record line:
  which sections changed, or why none had to.
- A **release**: one record line saying what the manual did about each point of its notes.

The record is `reviews/<tag>.yml`. One person edits it; the others send their lines. Write a line so that
the person who merges the pull request can check it: "settings/display/adjustment-popups written;
scope-controls/scale names the pop-up" and not "done".

## Finishing a section

- `python3 tools/build.py --all --formats html` builds without an error or a new warning, and
  `python3 tools/check.py <your file>` reports no error.
- Open the page and read the section as the reader would. Every step can be followed with the
  instrument in hand and nothing else.
- Every fact is in one of the section's sources.
- The section reads correctly for every board it applies to.
