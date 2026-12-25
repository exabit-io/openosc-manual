#!/usr/bin/env python3
"""Build the user manual of one board: screenshots, Jinja2, Pandoc, WeasyPrint.

  python3 tools/build.py --board zt706s                  # web page + A4 and Letter PDF
  python3 tools/build.py --board zt703s --formats html   # only the web page
  python3 tools/build.py --all --release                 # every board; unwritten sections fail the build

Needs: git, gcc, g++ and libx11-dev (the emulator), pandoc 3.x, and
`pip install jinja2 pyyaml weasyprint==70.0 schemdraw==0.19 ziamath==0.12 latex2mathml==3.81.1`.
The firmware comes from tools/openosc.py: the release pinned in openosc.lock, or OPENOSC_ROOT.

What it does, in order:
 1. fonts      tools/fonts.py fetches the pinned font files
 2. shots      tools/shots.py takes every screenshot of shots.yml with the emulator
 3. render     each section of manual.yml is a Jinja2 template in chapters; the build writes
               the heading from manual.yml and renders the body with the board's facts (boards)
 4. pandoc     Markdown to one HTML page; the print variant runs assets/footnotes.lua
 5. weasyprint the print variant to PDF, once per page size

Output: build/<board>/OpenOSC-Manual-<NAME>-v<edition>.html, -A4.pdf and -Letter.pdf, where the edition is the
OpenOSC release and the manual's revision of it (editions.yml): 0.23.19-2.
"""
import argparse
import datetime
import html
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

import jinja2
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blocks  # noqa: E402
import package  # noqa: E402
import circuits  # noqa: E402
import collisions  # noqa: E402
import course  # noqa: E402
import edition as editions  # noqa: E402
import figures  # noqa: E402
import front  # noqa: E402
import maths  # noqa: E402
import photos  # noqa: E402
import fonts  # noqa: E402
import inventory  # noqa: E402
import openosc  # noqa: E402
import release as releases  # noqa: E402
import shots  # noqa: E402
import scpi  # noqa: E402
import sketches as sketch_check  # noqa: E402
import wireless  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MANUAL = REPO
WEASYPRINT = "70.0"
PAGES = {"a4": ("A4", "A4"), "letter": ("Letter", "letter")}
PAGE_HEIGHT_MM = {"a4": 297.0, "letter": 279.4}
PAGE_MARGINS_MM = 22 + 24     # above and below the text: @page in assets/manual.css
DRAWING_ROOM_MM = 26          # under a drawing as high as the page allows: the figure's margins and four caption lines
SKETCH_ARCHIVE = "OpenOSC-Manual-Sketches.zip"  # the practice part's sketches, as files
SKETCHES_CHECKED = False
LONG_SCREEN_TEXT = 20  # characters
# +autolink_bare_uris: a web address in the text is a link in the web page and in the PDF, whether a writer typed it
# or a template value such as {{ downloads }} printed it.
PANDOC_FROM = ("markdown+smart+bracketed_spans+fenced_divs+implicit_figures+inline_notes+pipe_tables+definition_lists"
               "+autolink_bare_uris")


def sketch_files():
    """The sketches of the practice part: [(the file, what its first line says it does)]."""
    found = []
    for path in sorted((MANUAL / "circuits/sketches").glob("*/*.ino")):
        first = path.read_text().split("\n", 1)[0]
        said = re.fullmatch(rf"// {re.escape(path.name)}: (.+)", first)
        if not said or "=" in said.group(1):
            fail(f"{path.relative_to(MANUAL)}: the first line has to be `// {path.name}: what the sketch does`, without "
                 "an equals sign: it becomes the description of the file attached to the PDF")
        found.append((path, f"Sketch for an Arduino Uno or Nano: {said.group(1)}"))
    return found


# A heading's own attributes stand after a space at its end: `### Title {.class}`. Braces straight after a
# bracket belong to a span inside the title, such as a key: `### What [REL]{.key} does`.
SUBHEADING = re.compile(r"^(#{3,4}) (.+?)(?:\s+\{([^{}]*)\})?\s*$")


def plain(title):
    """A heading's words without their markup, for comparing a reference's text with a subsection's title."""
    title = re.sub(r"`([^`]*)`\{=html\}", r"\1", title)      # raw HTML that a template function printed
    title = re.sub(r"<[^>]+>", "", title)
    title = re.sub(r"\[([^\]]*)\]\{[^}]*\}", r"\1", title)   # [text]{.class}
    title = re.sub(r"[*_`]", "", title)
    return " ".join(title.split()).strip(" .:").casefold()


def slug(title):
    return "-".join(re.findall(r"[a-z0-9]+", plain(title))) or "x"


def subheadings(text):
    """The ### and #### headings of a section's text that stand outside code blocks: (line number, marks, title,
    attributes)."""
    found, fence = [], None
    for number, line in enumerate(text.split("\n")):
        opening = re.match(r"^\s*(`{3,}|~{3,})", line)
        if opening:
            fence = None if fence and line.strip().startswith(fence) else (fence or opening.group(1))
            continue
        if fence:
            continue
        heading = SUBHEADING.match(line)
        if heading:
            found.append((number, heading.group(1), heading.group(2), heading.group(3)))
    return found


def described(drawing, text):
    """A drawing (SVG) with the words that stand for it, for a reader who cannot see it: as `aria-label`, which
    a screen reader takes from the web page, and as the drawing's <title>, which WeasyPrint writes into the
    tagged PDF as the figure's alternative text."""
    drawing = drawing[drawing.index("<svg"):]
    head, rest = drawing.split(">", 1)
    head = head.replace("<svg", f'<svg role="img" aria-label="{html.escape(text, quote=True)}"', 1)
    return f"{head}><title>{html.escape(text, quote=False)}</title>{rest}"


class BuildError(SystemExit):
    pass


def fail(message):
    raise BuildError(f"manual: {message}")


def run(command, **kwargs):
    try:
        return subprocess.run(command, check=True, **kwargs)
    except FileNotFoundError:
        fail(f"{command[0]} is not installed")
    except subprocess.CalledProcessError as error:
        fail(f"{command[0]} failed with status {error.returncode}")


def wiki_date():
    """The day of the wiki's pinned commit (openosc.lock, "wiki"), as "7 December 2026": a section that reports what the
    project's wiki says of a thing's state prints it as the date of that word, never typed."""
    commit = openosc.lock().get("wiki")
    day = subprocess.run(["git", "-C", str(openosc.wiki()), "log", "-1", "--format=%cs", commit],
                         check=True, capture_output=True, text=True).stdout.strip()
    day = datetime.date.fromisoformat(day)
    return f"{day.day} {day:%B %Y}"


def source_date():
    """The date printed in the manual: SOURCE_DATE_EPOCH, else the later of this repository's and the
    firmware's commit dates, so a rebuild of the same two commits is identical."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return int(epoch)
    dates = []
    for path in (REPO, openosc.root()):
        result = subprocess.run(["git", "log", "-1", "--format=%ct"], cwd=path, capture_output=True, text=True)
        dates.append(int(result.stdout.strip() or 0))
    return max(dates)


def boards():
    return sorted(path.stem for path in (MANUAL / "boards").glob("*.yml"))


# A block tag at the end of a line swallows that line's break (trim_blocks), and when a blank line follows,
# the next paragraph, heading or box is glued to the text above: a heading then prints as "### Heading".
# The build therefore marks every source line that starts a block, renders, and checks that each mark
# still follows a blank line. The method is the editing team's (senior editor B, December 2026).
_LONE_TAG = re.compile(r"^\s*\{%.*?%\}\s*$")
_LEAD_TAGS = re.compile(r"^((?:\s*\{%.*?%\})*)(.*)$", re.S)
_ALWAYS_A_BLOCK = re.compile(r"(#{1,6} |::: *\{|\*\*Read more)")
_MARK = re.compile("\u27e6(\\d+)\u27e7")


def mark_blocks(text):
    """The template text with \u27e6line\u27e7 put before every line that starts a block, and those line numbers."""
    lines, out, starts = text.split("\n"), [], []
    for index, line in enumerate(lines):
        above = index - 1
        while above >= 0 and _LONE_TAG.match(lines[above]):
            above -= 1
        tags, rest = _LEAD_TAGS.match(line).groups()
        content = rest.lstrip()
        begins = above >= 0 and (lines[above].strip() == "" or bool(_ALWAYS_A_BLOCK.match(content)))
        if begins and content and not content.startswith(("{#", "{%")):
            line = f"{tags}{rest[:len(rest) - len(content)]}\u27e6{index + 1}\u27e7{content}"
            starts.append(index + 1)
        out.append(line)
    return "\n".join(out), starts


def lost_blank_lines(rendered, starts):
    """(the rendered text without the marks, the source lines whose block no longer follows a blank line)."""
    glued = []
    for found in _MARK.finditer(rendered):
        before = rendered[:found.start()].rstrip(" \t")
        if before and not re.search(r"\n[ \t]*\n[ \t]*$", before) and not _MARK.fullmatch(before.strip() or "x"):
            glued.append(int(found.group(1)))
    return _MARK.sub("", rendered), glued


TREE_WIDTH, TREE_NAME = 100, 30  # a line of a `wide` code block; where the dots after a row's name end


def tree_offers(row):
    """What a row of a panel offers, in the notation of the menu map: [a | b] are choices."""
    if row.get("offers"):
        return row["offers"]  # put together from the variants of the panel (Book.page_lines)
    options = row.get("options") or []
    if row["kind"] == "choice" and len(options) > 8:
        return f"[{len(options)} choices: {options[0]} … {options[-1]}]"
    return {"choice": "[" + " | ".join(options) + "]", "toggle": "[Off | On]", "number": "a number", "action": "action",
            "page": "→", "information": "shown, not set"}[row["kind"]]


def tree_rows(rows, indent, closes, inner=None):
    """The rows of one panel or page as lines of a tree; `closes`: the last row ends the branch. `inner(row, indent)`
    gives the lines of the page that a row opens, to print under it."""
    out = []
    for index, row in enumerate(rows):
        prefix = indent + ("└── " if index == len(rows) - 1 and closes else "├── ")
        head = f"{prefix}{row['name']} "
        head += "." * max(3, TREE_NAME + len(indent) - len(head)) + " "
        current, below = head, indent + ("    " if prefix.endswith("└── ") else "│   ")
        for word in tree_offers(row).split(" "):
            if len(current) + len(word) > TREE_WIDTH and current != head:
                out.append(current.rstrip())
                current = below + " " * (len(head) - len(below))
            current += word + " "
        out.append(current.rstrip())
        if inner:
            out += inner(row, below)
    return out


class Book:
    """One board's manual: the context the templates see and the files the build writes."""

    def __init__(self, board, release):
        self.board = shots.load_board(board)
        self.release = release
        self.manifest = yaml.safe_load((MANUAL / "manual.yml").read_text())
        self.version = openosc.version()
        self.edition = editions.current()  # 0.23.19-1: the OpenOSC release and the manual's own revision of it
        self.epoch = source_date()
        self.out = REPO / "build" / board
        self.catalog = shots.load_catalog(board)
        self.used_shots, self.stubs, self.stale = set(), [], []
        self.broken = []  # sections that do not render against this firmware (a draft build goes on past them)
        self.used_photos = set()
        self.open_notes = []  # what a section could not establish: `open:` in manual.yml, {#! open: ... !#} in a file
        self.outside = []  # per page size: what tools/pdf.py found beyond the page
        self.glued = []  # source lines whose block lost the blank line before it in rendering
        self.circuits, self.parts, self.kits, self.books = circuits.load()
        self.book = self.books["aoe"]  # the book the practice chapter's introduction names
        self.examples = course.load(self.parts)  # worked examples of the electronics part (course/examples.yml)
        self.figures, self.unfinished_figures, self.current_node = figures.catalogue(), set(), None
        self.titles = {}  # chapter and section ids -> titles, filled by plan()
        self.found = None  # the board's inventory, built when a chapter or a helper first needs it
        # Places inside sections: place("name") marks one, ref("chapter/section#name") links to it.
        self.places, self.wanted_places, self.current_id, self.current_file = set(), [], None, None
        # Subsections: every ### and #### heading inside a section gets an anchor of its own, and a ref() whose
        # text is such a heading's title lands on it, not on the head of the section a page or more before.
        self.subsections, self.anchored, self.wanted_subsections = {}, set(), []
        # "{#" opens a Pandoc heading attribute ({#sec-id}), so Jinja2 comments use {#! ... !#} here.
        self.env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(str(MANUAL / "chapters")), undefined=jinja2.StrictUndefined,
            comment_start_string="{#!", comment_end_string="!#}", trim_blocks=True, lstrip_blocks=True,
            keep_trailing_newline=True, autoescape=False)
        # A value from the data inside a formula: {{ x.volts | tex }} (tools/maths.py).
        self.env.filters["tex"] = maths.tex
        others = [shots.load_board(name) for name in boards() if name != board]
        self.context = {
            "board": self.board, "other_boards": others, "version": self.version,
            "date": datetime.datetime.fromtimestamp(self.epoch, datetime.timezone.utc).strftime("%B %Y"),
            "wiki_date": wiki_date(),
            # For the notice page and for any section that has to say it: the release as its author published it.
            "prerelease": bool(openosc.lock().get("prerelease")),
            # The edition as the cover prints it and the files carry it (editions.yml), and where a reader can
            # get the newest one, the sketches and the list of changes: empty while the repository is private
            # (`publication` in manual.yml), because the address would not open for a reader.
            "edition": self.edition["version"], "revision": self.edition["revision"],
            "downloads": (f"https://github.com/{self.manifest['publication']['repository']}/releases"
                          if self.manifest["publication"]["public"] else ""),
            # Where a reader reports a mistake in this manual (not in OpenOSC): empty while the repository is
            # private, like `downloads`.
            "corrections": (f"https://github.com/{self.manifest['publication']['repository']}/issues"
                            if self.manifest["publication"]["public"] else ""),
            # The names of the sketch files that every PDF carries inside it as attachments (pdf()).
            "attached_sketches": [path.name for path, _ in sketch_files()],
            # What was done with the sketches on the Arduino tools and on a real board (circuits/sketches/tested.yml,
            # written by tools/sketches.py --board and checked against the files): .date, .tool, .core, .library,
            # .compiled_for, .run_on, .sketches[name].seen.
            "sketch_test": sketch_check.tested(),
            "year": datetime.datetime.fromtimestamp(self.epoch, datetime.timezone.utc).year,
            "shot": self.shot, "key": self.key, "menu": self.menu, "ref": self.ref, "says": self.says,
            "place": self.place, "front": self.front, "photo": self.photo,
            "blocks": self.blocks, "blocks_table": self.blocks_table, "blocks_word": self.blocks_word, "current_path": self.current_path, "package": self.package,
            "wireless": self.wireless, "scpi_table": self.scpi_table,
            "circuits": self.circuits, "circuit": self.circuit, "bom": self.bom, "book": self.cite, "the_book": self.book,
            # The electronics part (job 9): a part of the board by its id, a worked example, one of our drawings.
            "onboard": self.onboard, "ex": self.ex, "figure": self.figure,
            # How many circuits there are to build: one per section (the serial section has three drawings).
            "circuit_count": len({entry.get("section", name) for name, entry in self.circuits.items()
                                  if not entry.get("legend")}),
            "shopping": self.shopping, "coverage": self.coverage, "sketch": self.sketch,
            # Read from the firmware and from the pinned release, so that no list of them is typed:
            # the languages in the firmware's order (.code, .name in the language itself, .english),
            # and the names of the files attached to the release.
            "languages": inventory.languages(), "release_files": openosc.lock().get("files") or [],
            # The archive of the sketches the build writes beside the manual (sketches()).
            "sketch_archive": SKETCH_ARCHIVE,
            # Rows of the firmware's panels, read by tools/inventory.py: what a row offers is printed, not typed.
            "choices": self.choices, "default": self.default, "panel": self.panel, "settings_tree": self.settings_tree,
            "constant": self.constant, "panels_elsewhere": self.panels_elsewhere,
            # Where a row stands in its list, counted in the firmware's own list.
            "row_number": self.row_number, "row_after": self.row_after, "row_page": self.row_page,
            "row_path": self.row_path,
        }

    # ---- what a section can call ----------------------------------------------------------------
    def shot(self, name, caption):
        """A screenshot of shots.yml as a numbered figure."""
        if name not in self.catalog:
            fail(f"shot({name!r}) is not in shots.yml for {self.board['id']}")
        self.used_shots.add(name)
        alt = self.catalog[name]["alt"].replace('"', "'")
        return f'\n\n![{caption}](shots/{name}.png){{.screen alt="{alt}"}}\n\n'

    def photo(self, name, caption):
        """A photograph of an instrument, or a screenshot an instrument saved, as a numbered figure
        (photos/photos.yml, tools/photos.py). The caption says what it is: these are the only pictures in the
        manual that were not drawn or made on a computer."""
        found = photos.entry(name, self.board["id"])
        self.used_photos.add(found["file"])
        return photos.figure(name, found, caption)

    @staticmethod
    def key(*names):
        """Keys as printed on the instrument: key("MENU"), key("F1", "F2") for a sequence."""
        return " ".join(f"[{name}]{{.key}}" for name in names)

    @staticmethod
    def menu(*path):
        """A path through menus: menu("Settings", "Display", "Brightness")."""
        # No-break spaces inside an item and before each arrow, an ordinary space after it: a long path
        # may wrap, but only after an arrow.
        return "[" + " › ".join(item.replace(" ", " ") for item in path) + "]{.menu}"

    @staticmethod
    def says(text):
        """Text exactly as the screen shows it. Raw HTML, so Pandoc's typography leaves it alone: the screen's
        TRIG'D keeps its straight apostrophe and -- stays two hyphens."""
        # A long message may wrap at its spaces (class "long"): unbreakable, it pushes a table off the page.
        name = "screen-text long" if len(text) > LONG_SCREEN_TEXT else "screen-text"
        return f'`<span class="{name}">{html.escape(text, quote=False)}</span>`{{=html}}'

    def ref(self, target, text):
        """A link to another chapter or section by its id in manual.yml; the PDF adds the page number.
        "chapter/section#name" links to the place that section marks with place("name"): in a long section
        the step the reader is sent to can be pages after the heading."""
        section, _, name = target.partition("#")
        if section not in self.ids:
            fail(f"ref({target!r}) is not a chapter or section id of manual.yml for {self.board['id']}")
        if not name:
            # The text names a subsection of that section: land on the subsection (render() takes this back for
            # a heading that this board's edition does not have).
            found = self.subsections.get(self.ids[section], {}).get(plain(text))
            if found and plain(text) != plain(self.titles.get(section, "")):
                ident = f"{self.ids[section]}--s-{found}"
                self.wanted_subsections.append((ident, self.ids[section]))
                return f"[{text}](#{ident}){{.xref}}"
            return f"[{text}](#{self.ids[section]}){{.xref}}"
        self.wanted_places.append((f"{self.ids[section]}--{name}", target, self.current_file))
        return f"[{text}](#{self.ids[section]}--{name}){{.xref}}"

    def anchor_subsections(self, body):
        """Gives every ### and #### heading of the section being written the anchor <section id>--s-<its title>,
        unless it has an id of its own."""
        if not self.current_id:
            return body
        lines, seen = body.split("\n"), {}
        for number, marks, title, attributes in subheadings(body):
            if attributes and "#" in attributes:
                continue
            name = slug(title)
            seen[name] = seen.get(name, 0) + 1
            ident = f"{self.current_id}--s-{name}" + (f"-{seen[name]}" if seen[name] > 1 else "")
            self.anchored.add(ident)
            lines[number] = f"{marks} {title} {{#{ident}{' ' + attributes if attributes else ''}}}"
        return "\n".join(lines)

    def place(self, name):
        """Marks a place inside the section being written, for ref("chapter/section#name", ...) elsewhere:
        {{ place("save") }} at the start of the paragraph or step. It prints nothing."""
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            fail(f"{self.current_file}: place({name!r}): a name is lower-case letters, digits and hyphens")
        ident = f"{self.current_id}--{name}"
        if ident in self.places:
            fail(f"{self.current_file}: place({name!r}) is marked twice in this section")
        self.places.add(ident)
        return f"[]{{#{ident}}}"

    def front(self, caption):
        """Our own drawing of the front of the instrument, as a numbered figure (tools/front.py): the screen,
        the keys and the jacks with the words the case carries, from `front_panel` and `markings` in the board
        file. Only for a board whose front was read off an instrument: {% if board.front_panel is defined %}."""
        drawing = described(front.svg(self.board), front.alt(self.board))
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def blocks(self, caption):
        """Our own block diagram of how the firmware connects the processor to the other blocks (tools/blocks.py).
        Every box and line carries the line of the firmware's source that states it, and the build stops when
        that line no longer says so. A caption names the kind of source in words and never its files (the project
        lead's rule): "{files}" in a caption stops the build. Only for a board whose pins were read from the firmware:
        {% if board.inside is defined %}."""
        diagram = blocks.facts(self.board)
        blocks.check(diagram, openosc.root(), openosc.wiki())
        drawing = described(blocks.svg(self.board), blocks.alt(self.board))
        if "{files}" in caption:
            fail("blocks(): a caption names the kind of source in words, never its files; the files belong in the "
                 "section's sources line")
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def package(self, caption, leads=()):
        """Our own drawing of the processor's package, to find lead 1 and count the leads (tools/package.py), from
        the lead 1 marks of the part `processor` and the can `crystal-25` in the board file. Only for a board with
        those marks: {% if board.inside is defined %}. `leads`, a list of lead numbers, draws those leads in red
        and names them in the legend, for a section about them: package("caption", [1, 3, 4, 5])."""
        drawing = described(package.svg(self.board, leads), package.alt(self.board, leads))
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def scpi_table(self, group):
        """The table of one group of SCPI commands for this board (tools/scpi.py): "system", "scope", "meter-generator" or
        "decoder". Read from the pinned firmware's source on every build; the build stops when the source reads differently
        from openosc.scpi.json, which the project lead records."""
        if getattr(self, "_scpi", None) is None:
            reading = scpi.read(openosc.root(), openosc.wiki())
            scpi.verify(reading, openosc.root())
            self._scpi = reading
        return "\n\n" + scpi.table(self._scpi, group, self.board["id"]) + "\n\n"

    def wireless(self, name, caption):
        """One of our own drawings for the Wireless Module chapter (tools/wireless.py): "link", "tips" or "wires". Each
        fact of it carries the line of the firmware's source, the module's README or the wiki that states it, and the
        build stops when that line no longer says so. A caption names the kind of source in words and never its files
        (the project lead's rule): "{files}" in a caption stops the build. "tips" draws our own cell and is for a board whose `inside.cell` was read, so only a section for that board uses it."""
        wireless.check(name, openosc.root(), openosc.wiki())
        drawing = described(wireless.svg(name, self.board), wireless.alt(name, self.board))
        if "{files}" in caption:
            fail(f"wireless({name!r}): a caption names the kind of source in words, never its files; the files belong in "
                 "the section's sources line")
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def blocks_table(self):
        """The table under the block diagram: how the firmware connects the processor to each block, with the pins
        and the lines of source that set them."""
        return "\n\n" + blocks.table(self.board) + "\n\n"

    def current_path(self, caption):
        """Our own drawing of the meter's current path at the jack end of the board, alone (tools/blocks.py path_svg): the jacks, the
        two fuses, the pad at the bare wire's upper end and the COM jack, with what each joint read on ohms, from board.inside.measured
        and board.inside.traced. A joint nobody read is dashed where a photograph traced it and absent where nothing did. Only for the
        ZT-706S: {% if board.inside is defined %}."""
        drawing = described(blocks.path_svg(self.board), blocks.path_alt(self.board))
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def blocks_word(self, which):
        """One of the three tables of the control word, bit by bit (tools/blocks.py): "words" (what the firmware writes), "bits"
        (each bit, with the line of source) or "codes" (the range codes). Read from the firmware's source on every build, which
        stops when a cited line or a number no longer agrees with the rows. Only for the ZT-706S: {% if board.inside is defined %}."""
        tables = dict(zip(("words", "bits", "codes"), blocks.word_tables(self.board, openosc.root())))
        if which not in tables:
            fail(f"blocks_word({which!r}): one of words, bits, codes")
        return "\n\n" + tables[which] + "\n\n"

    # ---- practice circuits (circuits/*.yml, tools/circuits.py) ------------------------------------

    def _circuit(self, name):
        if name not in self.circuits:
            fail(f"{name!r} is not a circuit of circuits/circuits.yml")
        return self.circuits[name]

    def circuit(self, name, caption):
        """The drawing of a circuit as a numbered figure. The SVG goes into the page itself, so its
        text is set in the page's own typeface, on screen and in print."""
        entry = self._circuit(name)
        drawing = described(circuits.svg(entry, self.parts), entry["alt"])
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def bom(self, name):
        """The parts list of a circuit: every part by its name in the drawing, and the pack it comes in."""
        entry = self._circuit(name)
        rows = ["| In the drawing | Part | Comes in the pack |", "|---|--------|----|"]
        for reference, part in entry["parts"].items():
            rows.append(f"| **{reference}** | {self.parts[part]['name']} | {self.kits[self.parts[part]['buy']]['name']} |")
        for part, count in entry.get("also", {}).items():
            rows.append(f"| {count} more, for the variations | {self.parts[part]['name']} | {self.kits[self.parts[part]['buy']]['name']} |")
        if entry.get("generator"):
            # What connects the generator is known only for a model whose board file describes its terminals.
            if "generator_terminals" in self.board:
                leads = self.parts["hook-leads"]
                rows.append(f"| **GEN** | {leads['name']} | {self.kits[leads['buy']]['name']} |")
            else:
                rows.append("| **GEN** | The generator's lead: its signal wire and its ground wire | |")
        rows.append(f"| | {self.parts['breadboard']['name']}, {self.parts['wires']['name'].lower()} | {self.kits['breadboard']['name']} |")
        return "\n\n" + "\n".join(rows) + "\n\n"

    def cite(self, name=None):
        """Where a book teaches something: section, its title and the printed pages. Cited, never copied.
        book("rc-step") prints a practice circuit's citations (circuits.yml); book() with no name prints the
        citations of the section it stands in, its `read:` list in manual.yml (the electronics part). A citation
        names its book with `book:` (a key of `books:` in circuits.yml), the default being aoe."""
        items = self._circuit(name)["book"] if name else (self.current_node or {}).get("read", [])
        if not items:
            return "No book is cited here yet." if not self.release else fail(
                f"{self.current_file}: book() with no citation in its `read:` list")

        def place(item):
            pages = str(item["page"]).replace("-", "\u2013")
            word = "pages" if "\u2013" in pages else "page"
            # A numbered section prints as "section 1.2.3"; an appendix prints as itself ("Appendix B").
            section = str(item.get("section", ""))
            label = section if section.startswith("Appendix") else f"section {section}"
            where = f"{label}, \u201c{item['title']}\u201d, " if item.get("section") else (
                f"\u201c{item['title']}\u201d, " if item.get("title") else "")
            return f"{where}{word} {pages}"

        texts = []
        for key in dict.fromkeys(item.get("book", "aoe") for item in items):
            if key not in self.books:
                fail(f"{self.current_file}: cites the book {key!r}, which is not in books: of circuits/circuits.yml")
            book = self.books[key]
            mine = [item for item in items if item.get("book", "aoe") == key]
            main = "; ".join(place(item) for item in mine if not item.get("also"))
            more = "; ".join(place(item) for item in mine if item.get("also"))
            text = f"*{book['title']}*, {book['edition']}: {main}" if main else f"*{book['title']}*, {book['edition']}"
            texts.append(f"{text}. See also {more}" if more else text)
        return ". ".join(texts)

    def onboard(self, ident):
        """A part of the board's inside by its id (board.inside.parts), for a section of the electronics part:
        {% set p = onboard("relay") %} ... {{ p.marking }}. Only inside {% if board.inside is defined %}."""
        if "inside" not in self.board:
            fail(f"{self.current_file}: onboard({ident!r}) on {self.board['id']}, which has no inside: "
                 "put it inside {% if board.inside is defined %}")
        for part in self.board["inside"]["parts"]:
            if part.get("id") == ident:
                return part
        fail(f"{self.current_file}: onboard({ident!r}): no part of board.inside.parts has that id")

    def ex(self, ident):
        """A worked example of course/examples.yml, its numbers worked out by tools/course.py: {{ ex("ohm-loop").current }}."""
        if ident not in self.examples:
            fail(f"{self.current_file}: ex({ident!r}) is not in course/examples.yml")
        return self.examples[ident]

    def figure(self, ident, caption):
        """One of our drawings for the electronics part (tools/figures.py, course/figures.yml) as a numbered figure.
        A drawing still to be made prints a marked placeholder, and --release refuses it."""
        if ident not in self.figures:
            fail(f"{self.current_file}: figure({ident!r}) is not in course/figures.yml")
        drawing, done = figures.svg(ident, self.examples)
        if not done:
            self.unfinished_figures.add(ident)
        drawing = described(drawing, self.figures[ident]["alt"])
        return (f'\n\n```{{=html}}\n<figure class="circuit">\n{drawing}\n'
                f'<figcaption>{_caption(caption)}</figcaption>\n</figure>\n```\n\n')

    def sketch(self, name):
        """A sketch for the small computer board, printed from its file circuits/sketches/<name>/<name>.ino,
        so the code in the manual is the code in the repository."""
        path = MANUAL / "circuits/sketches" / name / f"{name}.ino"
        if not path.exists():
            fail(f"sketch({name!r}): {path.relative_to(MANUAL)} does not exist")
        code = path.read_text().rstrip("\n")
        for number, line in enumerate(code.split("\n"), 1):
            if len(line) > 100:  # what one line of a `wide` code block holds on an A4 page
                fail(f"{path.relative_to(MANUAL)}:{number} has {len(line)} characters: at most 100 fit a line of the page")
            if line.startswith("```"):
                fail(f"{path.relative_to(MANUAL)}:{number} starts with ```, which would end the code block")
        return f"\n\n```{{.wide}}\n{code}\n```\n\n"

    def inventory(self):
        if self.found is None:
            self.found = inventory.build(self.board["id"])
        return self.found

    def row(self, ident):
        rows = self.inventory()["rows"]
        if ident not in rows:
            fail(f"{ident!r} is not a row of the firmware on {self.board['id']}: the ids are in "
                 f"build/{self.board['id']}/inventory.json under \"rows\"" + self.row_moved(ident))
        return rows[ident]

    def row_moved(self, ident):
        """For an id that is no row: the rows of other panels with the same last part, where the row may be now."""
        name = ident.rsplit("/", 1)[-1]
        same = [other for other in self.inventory()["rows"] if other.rsplit("/", 1)[-1] == name]
        return f". Of that name there are: {', '.join(same)}" if same else ""

    def choices(self, ident):
        """What a row lets you choose, as the screen names it: choices("settings/display/adjustment-popups")
        prints Off, DMM, Scope, Both. A switch prints Off, On."""
        row = self.row(ident)
        options = row["options"] or (["Off", "On"] if row["kind"] == "toggle" else [])
        if not options:
            fail(f"choices({ident!r}): the row is a {row['kind']}, it has no list of choices")
        return ", ".join(self.says(option) for option in options)

    def default(self, ident):
        """What a Settings row is set to on an instrument whose settings were never changed."""
        row = self.row(ident)
        if not row.get("default"):
            fail(f"default({ident!r}): the inventory has a default only for a Settings row and for the rows of a panel "
                 "that tools/inventory/panels_dump.cpp builds from the firmware's default settings")
        return self.says(row["default"])

    def constant(self, name):
        """A limit of the firmware that no row of a panel shows, read from the firmware's own header by
        tools/inventory/panels_dump.cpp: constant("voltage_warning.min_volts") prints 10."""
        constants = self.inventory().get("constants", {})
        if name not in constants:
            fail(f"constant({name!r}): the inventory has " + (", ".join(sorted(constants)) or "none")
                 + "; add it to tools/inventory/panels_dump.cpp, read from the firmware's header")
        return constants[name]

    ORDINALS = ("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth "
                "fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth twenty-first twenty-second "
                "twenty-third twenty-fourth twenty-fifth twenty-sixth twenty-seventh twenty-eighth twenty-ninth "
                "thirtieth").split()

    def _row_places(self, ident, asked, what):
        """Where a row stands in its list: the one value of `what` ("index": how many rows are above it; "after":
        the name of the row just above) that holds in every variant of its panel. The build stops when there is
        more than one, as for a decoder row whose neighbours depend on the protocol."""
        rows, features = self.inventory()["rows"], self.inventory()["features"]
        if any(feature["id"] == ident for feature in features):
            # A row of Settings: its place is its place among the rows of its page in the Settings tree, which
            # is read as the instrument builds it. (The panels are read from a build for this computer, which
            # lacks a row that only the instrument has: Wireless Module, before Language.)
            page = [feature for feature in features if feature["id"].rsplit("/", 1)[0] == ident.rsplit("/", 1)[0]]
            index = [feature["id"] for feature in page].index(ident)
            values = {index if what == "index" else (page[index - 1]["label"] if index else None)}
        elif ident in rows and "shown" in rows[ident]:
            # A row of a menu: its place is its place on the page that shows it, not in the flat list behind the
            # menu. A page as some choice leaves it counts only for a row that no page starts with.
            shown = rows[ident]["shown"]
            if not shown:
                fail(f"{self.current_file}: {asked}({ident!r}): no page of the instrument's menus shows this row (the "
                     "firmware keeps it for its remote control)" + self.row_moved(ident))
            values = {place[what] for place in [place for place in shown if "when" not in place] or shown}
        elif ident in rows:
            values = {place[what] for place in rows[ident].get("places", [])}
        else:
            fail(f"{asked}({ident!r}): the inventory has no such row. Row ids: tools/inventory.py --board "
                 f"{self.board['id']} --print" + self.row_moved(ident))
        if len(values) != 1:
            fail(f"{self.current_file}: {asked}({ident!r}): the row has {len(values)} different answers, by the choice made "
                 f"in another row ({', '.join(sorted(map(str, values)))}). Say where it is in words that hold for the case "
                 "you describe")
        return next(iter(values))

    def row_number(self, ident):
        """Which row of its page a row is, as a word: {{ row_number("panel/meter/measurement/meter-statistics") }}
        prints "sixth". Counted on the page that shows it, so a release that moves the row moves the word. The page
        may be one that another row opens: say with row_path() how the reader gets there."""
        index = self._row_places(ident, "row_number", "index")
        if index >= len(self.ORDINALS):
            fail(f"row_number({ident!r}): row {index + 1} is further down than the build has words for")
        return self.ORDINALS[index]

    def row_after(self, ident):
        """The name of the row just above a row, as the screen shows it: "go down past {{ says(row_after(...)) }}"."""
        after = self._row_places(ident, "row_after", "after")
        if after is None:
            fail(f"{self.current_file}: row_after({ident!r}): it is the first row of its list")
        return after

    def row_path(self, ident):
        """The way to a row of a menu, as menu() prints it: {{ row_path("panel/scope/decoder/decoder-baud") }} prints
        Analyze › Protocol decoder › Protocol settings › Baud. The shortest way from the menu of a key; the build
        stops when two are equally short."""
        self.row(ident)
        paths = [entry["path"] for entry in self.inventory()["menu_paths"]
                 if entry["row"] == ident and entry["path"][0] in inventory.MENU_ROOTS]
        paths = [path for path in paths if len(path) == min(map(len, paths))]
        if len(paths) != 1:
            fail(f"{self.current_file}: row_path({ident!r}): " + ("no menu of the instrument shows this row" if not paths
                 else "several ways are equally short: " + "; ".join(" › ".join(path) for path in paths)
                 + ". Write the one you mean with menu()"))
        return self.menu(*paths[0])

    def row_page(self, ident):
        """Which page of a Settings list a row is on, as a word. Only for rows of Settings: a page there always
        shows the same number of rows (read from the firmware). A panel shows three, four or five rows by what
        stands above them, so for a panel's row use row_number() and row_after()."""
        if not any(feature["id"] == ident for feature in self.inventory()["features"]):
            if ident not in self.inventory()["rows"]:
                fail(f"{self.current_file}: row_page({ident!r}): the inventory has no such row" + self.row_moved(ident))
            fail(f"{self.current_file}: row_page({ident!r}): a panel's page has no fixed number of rows; use "
                 "row_number() and row_after()")
        index = self._row_places(ident, "row_page", "index")
        return self.ORDINALS[index // self.constant("settings.rows_per_page")]

    def panels_elsewhere(self):
        """The panels that the menu map's trees do not show, each with the sections that describe it, as a
        list. `panels_elsewhere` in manual.yml names them; the firmware is asked whether the list is whole: a
        list of rows that it defines inside one source file (tools/inventory.py, private_panels) has to be
        named there, and a named one has to exist."""
        listed = self.manifest.get("panels_elsewhere") or []
        root = openosc.root()
        for entry in listed:
            source = root / entry["source"]
            if not source.exists() or not re.search(rf"class\s+{entry['class']}\b", source.read_text()):
                fail(f"manual.yml, panels_elsewhere: {entry['source']} has no class {entry['class']} in OpenOSC "
                     f"{self.version}: the panel moved or is gone; read the firmware and correct the entry")
        named = {(entry["class"], entry["source"]) for entry in listed}
        for found in self.inventory().get("private_panels", []):
            if (found["class"], found["source"]) not in named:
                fail(f"the firmware has a panel that the build cannot read, {found['class']} in {found['source']}: "
                     "add it to panels_elsewhere in manual.yml with the section that describes its rows, so that "
                     "the menu map says it is missing from the trees")
        lines = []
        for entry in listed:
            sections = [section for section in entry.get("sections", []) if section in self.ids]
            if "in_tree" in entry or not sections:
                continue
            links = " and ".join(self.ref(section, self.titles[section]) for section in sections)
            lines.append(f"- {entry['what']}: see {links}.")
        return "\n".join(lines)

    def panel(self, ident):
        """A menu of the instrument as a tree, read from the firmware: every row with what it offers, as the keys
        show it, and under a row that opens a page of the same menu that page. Rows that only some variants of a
        page have (a trigger type, a protocol, a wave shape) follow under the variant, and rows that a choice brings
        under the choice. For the menu map, where a typed tree would go out of date with the next release."""
        pages = self.inventory()["pages"]
        if not any(page["id"] == ident for page in pages):
            fail(f"panel({ident!r}): the firmware has no such panel on {self.board['id']}; it has "
                 + ", ".join(sorted({page["panel"] for page in pages})))
        title = next(page["title"] for page in pages if page["id"] == ident)
        return "\n\n```{.wide}\n" + "\n".join([title, *self.page_lines(ident, "")]) + "\n```\n\n"

    def page_opens(self, ident, row):
        """What stands behind a row that opens something: (the note printed on its line, whether its page is printed
        under it). A page is printed in the tree of its own menu; one that no page of its own menu opens (the
        frequency counter), where it is opened."""
        if "elsewhere" in row:
            return f"→ ({row['elsewhere']})", False
        pages = {}
        for page in self.inventory()["pages"]:
            pages.setdefault(page["id"], page)
        opened, here = pages[row["opens"]], pages[ident]["panel"]
        if opened["id"] == opened["panel"]:
            return f"→ (the {opened['title']} tree)", False
        openers = {page["panel"] for page in self.inventory()["pages"] for other in page["rows"]
                   if other.get("opens") == opened["id"]}
        if opened["panel"] == here or opened["panel"] not in openers:
            return "→", True
        return f"→ (in the {pages[opened['panel']]['title']} tree)", False

    def page_lines(self, ident, indent, scope=()):
        """The rows of one page of a menu, and of the pages below it, as lines of a tree. `scope`: the variants of
        the page above that the tree has come to ("with Runt:"); a page with the same variants is shown for those."""
        shown = [page for page in self.inventory()["pages"] if page["id"] == ident]
        shown = [page for page in shown if page["variant"] in scope] or shown
        panels = [dict(page, rows=[dict(row) for row in page["rows"]]) for page in shown]
        for page in panels:
            for row in page["rows"]:
                if "opens" in row or "elsewhere" in row:
                    note, row["below"] = self.page_opens(ident, row)
                    row["offers"] = f"action {note}" if row["kind"] == "action" else note
        variants = [page for page in panels if "when" not in page]
        # A row that some choice takes away says so. A choice of many that do is told in short.
        for start in variants:
            for row in start["rows"]:
                lost = {}
                for page in panels:
                    if "when" in page and page["variant"] == start["variant"] \
                            and all(other["name"] != row["name"] for other in page["rows"]):
                        lost.setdefault(page["when"]["row"], []).extend(page["when"]["options"])
                if lost:
                    row["offers"] = tree_offers(row) + " (not with " + ", ".join(
                        f"{choice}: {' or '.join(options)}" if len(options) <= 4 else f"every {choice}"
                        for choice, options in lost.items()) + ")"

        def inside(having):
            return lambda row, below: self.page_lines(row["opens"], below, having) if row.get("below") else []

        def named(having):
            """The variants of a branch in words: all but the few that lack it, when those are fewer."""
            lacking = [panel["variant"] for panel in variants if panel["variant"] not in having]
            return f"all but {', '.join(lacking)}" if len(lacking) <= 2 and len(having) > 3 else ", ".join(having)

        names = [[row["name"] for row in panel["rows"]] for panel in variants]
        common = [row for row in variants[0]["rows"] if all(row["name"] in listed for listed in names)]
        shared = {row["name"] for row in common}
        # A row every variant has may still offer something else in one of them: the generator's Duty is
        # a number with Square and only shown with every other shape. The row then says which is which,
        # the smaller groups by name and the largest as "otherwise".
        for row in common:
            groups = {}
            for panel in variants:
                same = next(found for found in panel["rows"] if found["name"] == row["name"])
                groups.setdefault(tree_offers(same), []).append(panel["variant"])
            if len(groups) > 1:
                ordered = sorted(groups.items(), key=lambda item: len(item[1]))
                row["offers"] = "; ".join([f"with {', '.join(names)}: {offer}" for offer, names in ordered[:-1]]
                                          + [f"otherwise {ordered[-1][0]}"])
        # Branches with the same rows of their own share one: "with Sine, Square, Triangle:". What a choice
        # brings is told once for all the variants in which it brings the same.
        merged = {}
        for panel in variants:
            rows = [row for row in panel["rows"] if row["name"] not in shared]
            if rows:
                key = ("", tuple((row["name"], tree_offers(row)) for row in rows))
                merged.setdefault(key, ([], rows))[0].append(panel["variant"])
        gained = {}
        for panel in panels:
            if "when" not in panel:
                continue
            start = next(page for page in variants if page["variant"] == panel["variant"])
            had = {row["name"] for row in start["rows"]}
            rows = [row for row in panel["rows"] if row["name"] not in had]
            # The choices of one row that bring the same rows are one branch.
            key = (panel["variant"], panel["when"]["row"], tuple((row["name"], tree_offers(row)) for row in rows))
            if rows:
                gained.setdefault(key, ([], rows))[0].extend(panel["when"]["options"])
        for (variant, chosen, same), (options, rows) in gained.items():
            merged.setdefault((f"{chosen}: {' or '.join(options)}", same), ([], rows))[0].append(variant)
        branches = []
        for (choice, _), (having, rows) in merged.items():
            everywhere = len(having) == len(variants)
            words = [] if choice and everywhere else [named(having)]
            branches.append((" and ".join([*words, *([choice] if choice else [])]), rows, having))
        text = tree_rows(common, indent, not branches, inside([panel["variant"] for panel in variants]))
        for index, (words, rows, having) in enumerate(branches):
            final = index == len(branches) - 1
            text.append(f"{indent}{'└── ' if final else '├── '}with {words}:")
            text += tree_rows(rows, indent + ("    " if final else "│   "), True, inside(having))
        return text

    def settings_tree(self):
        """The whole Settings menu as a tree, page inside page, every row with what it offers."""
        found = self.inventory()

        def walk(parent, indent):
            out, children = [], [f for f in found["features"] if f["id"].rsplit("/", 1)[0] == parent]
            for index, feature in enumerate(children):
                last = index == len(children) - 1
                tee = "└── " if last else "├── "
                if feature["kind"] == "row":
                    row = found["rows"].get(feature["id"], {"kind": "action"})
                    out += tree_rows([{"name": feature["label"], "kind": row["kind"], "options": row.get("options", [])}],
                                     indent, last)
                else:
                    note = "  (a page that only shows information)" if feature["kind"] == "information" else ""
                    out.append(f"{indent}{tee}{feature['label']} →{note}")
                    out += walk(feature["id"], indent + ("    " if last else "│   "))
            return out
        return "\n\n```{.wide}\nSettings\n" + "\n".join(walk("settings", "")) + "\n```\n\n"

    def sketches(self):
        """Write the sketches as an archive beside the manual, one folder per sketch as the Arduino program
        wants them, so that nobody has to copy code out of a PDF across page breaks. The same bytes every
        time: sorted names and a fixed date."""
        global SKETCHES_CHECKED
        if not SKETCHES_CHECKED:  # once for all boards: the sketches are the same in every edition
            sketch_check.run()   # each compiles on this computer and passes its trials, or the build stops
            SKETCHES_CHECKED = True
        target = self.out / SKETCH_ARCHIVE
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted((MANUAL / "circuits/sketches").glob("*/*.ino")):
                entry = zipfile.ZipInfo(f"{path.parent.name}/{path.name}", date_time=(1980, 1, 1, 0, 0, 0))
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o644 << 16
                archive.writestr(entry, path.read_bytes())
        return target

    def shopping(self):
        """Every pack the circuits need, derived from their parts lists."""
        used = {}
        for name, entry in self.circuits.items():
            if entry.get("legend"):
                continue
            leads = ["hook-leads"] if entry.get("generator") and "generator_terminals" in self.board else []
            for part in list(entry["parts"].values()) + list(entry.get("also", {})) + leads + ["breadboard", "wires"]:
                used.setdefault(self.parts[part]["buy"], set()).add(name)
        rows = ["| Pack | Search for | Note |", "|----|-----|------|"]
        for kit, entry in self.kits.items():
            if kit in used or entry.get("always"):  # always: a pack the course itself needs, not only a circuit
                rows.append(f"| **{entry['name']}** | {entry['search']} | {entry['note']} |")
        return "\n\n" + "\n".join(rows) + "\n\n"

    def coverage(self):
        """Which circuits exercise which section of the manual, derived from `exercises` in circuits.yml.
        A section that only another model has is left out for this one."""
        everywhere = {chapter["id"] for part in self.manifest["parts"] for chapter in part["chapters"]}
        everywhere |= {f"{chapter['id']}/{section['id']}" for part in self.manifest["parts"]
                       for chapter in part["chapters"] for section in chapter.get("sections", [])}
        by_section = {}
        for name, entry in self.circuits.items():
            for target in entry.get("exercises", []):
                if target not in everywhere:
                    fail(f"circuits.yml: {name} exercises {target!r}, which is not a section of manual.yml")
                shown = f"practice/{entry.get('section', name)}"
                if target in self.ids and shown not in by_section.setdefault(target, []):
                    by_section[target].append(shown)
        rows = ["| Section of this manual | Circuits that exercise it |", "|-----|-------|"]
        for target in self.ids:  # reading order
            if target in by_section:
                links = ", ".join(self.ref(shown, self.titles[shown]) for shown in by_section[target])
                rows.append(f"| {self.ref(target, self.titles[target])} | {links} |")
        # A table of several pages: it may break between rows instead of jumping whole to a new page.
        return "\n\n::: {.long-table}\n\n" + "\n".join(rows) + "\n\n:::\n\n"

    # ---- the book -------------------------------------------------------------------------------
    def applies(self, node):
        return self.board["id"] in node.get("boards", [self.board["id"]])

    def plan(self):
        """(heading, template path or None, node) in reading order, for this board."""
        self.ids, items = {}, []
        for number, part in enumerate(self.manifest["parts"], 1):
            if not self.applies(part):
                continue
            items.append((f"# {part['title']} {{#part-{number} .part .unnumbered}}", None, part))
            for chapter in part["chapters"]:
                if not self.applies(chapter):
                    continue
                self.ids[chapter["id"]] = f"ch-{chapter['id']}"
                self.titles[chapter["id"]] = chapter["title"]
                items.append((f"# {chapter['title']} {{#ch-{chapter['id']}}}", f"{chapter['id']}/index.md", chapter))
                if "derive" in chapter:
                    items += self.derived(chapter)
                for section in chapter.get("sections", []):
                    if not self.applies(section):
                        continue
                    key = f"{chapter['id']}/{section['id']}"
                    self.ids[key] = f"sec-{chapter['id']}-{section['id']}"
                    self.titles[key] = section["title"]
                    # `page: own` in manual.yml: the section starts on a new page (a sheet meant to be printed alone).
                    own = " .own-page" if section.get("page") == "own" else ""
                    items.append((f"## {section['title']} {{#{self.ids[key]}{own}}}", f"{key}.md", section))
        return items

    def derived(self, chapter):
        """Sections generated from the firmware's own feature inventory (tools/inventory.py):
        one section per menu page, one subsection per row. `derive: settings` takes every feature whose
        id starts with settings/. Nobody lists these by hand: a row the firmware gains shows up here."""
        prefix = chapter["derive"] + "/"
        mine = [f for f in self.inventory()["features"] if f["id"].startswith(prefix)]
        items = []

        def anchor(feature):
            return "f-" + feature["id"].replace("/", "-")

        def node(feature):
            brief = f"Describe {' \u203a '.join(feature['path'])}: what it is for, when to change it, and how."
            return {"brief": brief, "feature": feature}

        def rows_of(parent_id):
            return [f for f in mine if f["id"].rsplit("/", 1)[0] == parent_id]

        def page(ident, path, feature):
            children = rows_of(ident)
            if feature is not None:
                self.ids[ident] = anchor(feature)
                self.titles[ident] = " \u203a ".join(path)
                relative = ident[len(prefix):]
                # A page's own text (index.md) is optional: its rows carry the content. An information page has
                # no rows: its index is all there is, so a new one is a missing section and a changed one is stale.
                items.append((f"## {' \u203a '.join(path)} {{#{anchor(feature)}}}",
                              f"{chapter['id']}/{relative}/index.md",
                              {"feature": feature, "optional": feature["kind"] != "information",
                               "brief": f"Describe the page {' \u203a '.join(path)}: what it shows and when to look at it."}))
            for child in children:
                if child["kind"] == "row":
                    self.ids[child["id"]] = anchor(child)
                    self.titles[child["id"]] = child["label"]
                    relative = child["id"][len(prefix):]
                    level = "##" if feature is None else "###"
                    items.append((f"{level} {child['label']} {{#{anchor(child)}}}",
                                  f"{chapter['id']}/{relative}.md", node(child)))
            for child in children:
                if child["kind"] != "row":
                    page(child["id"], child["path"], child)

        page(chapter["derive"], [], None)
        return items

    def render(self):
        """Write build/<board>/src/NNN-*.md and return the paths in order."""
        source = self.out / "src"
        shutil.rmtree(source, ignore_errors=True)
        source.mkdir(parents=True)
        paths = []
        plan = self.plan()
        # First the titles of every section's subsections, read from the files as they are written, so that a
        # ref() can land on one that comes later in the book. A title that a template builds is not listed.
        for heading, template, node in plan:
            anchor = re.search(r"\{#([^}\s]+)", heading)
            if anchor and template and (MANUAL / "chapters" / template).exists():
                titles = {}
                for _, _, title, attributes in subheadings((MANUAL / "chapters" / template).read_text()):
                    if "{%" in title or (attributes and "#" in attributes):
                        continue
                    if "{{" in title:  # a key or a screen text in the title: render the title by itself
                        try:
                            title = self.env.from_string(title).render(self.context)
                        except jinja2.TemplateError:
                            continue
                    titles.setdefault(plain(title), slug(title))
                self.subsections[anchor.group(1)] = titles
        for index, (heading, template, node) in enumerate(plan):
            heading = self.env.from_string(heading).render(self.context)
            anchor = re.search(r"\{#([^}\s]+)", heading)
            self.current_id, self.current_file = anchor.group(1) if anchor else None, f"chapters/{template}"
            self.current_node = node if isinstance(node, dict) else None
            body = ""
            notes = [str(note) for note in node.get("open", [])] if isinstance(node, dict) else []
            if template and (MANUAL / "chapters" / template).exists():
                notes += re.findall(r"\{#!\s*open:\s*(.*?)\s*!#\}", (MANUAL / "chapters" / template).read_text(), re.S)
            self.open_notes += [{"file": f"chapters/{template}" if template else "manual.yml", "note": " ".join(note.split())}
                                for note in notes]
            if template and (MANUAL / "chapters" / template).exists():
                try:
                    marked, starts = mark_blocks((MANUAL / "chapters" / template).read_text())
                    body = self.env.from_string(marked).render(self.context)
                except (jinja2.TemplateError, SystemExit) as error:
                    # After a firmware release a section can name a row, a text or a section that is no longer
                    # there, and a tool a section calls can find the source changed under it (each stops with a
                    # message). A release build stops at the first; a draft build lists them all in the work list
                    # and prints a marked stub in the section's place, so that one build shows the whole of the work.
                    message = f"manual: chapters/{template}: {error}" if isinstance(error, jinja2.TemplateError) else str(error)
                    if self.release or not message.strip() or message.strip().isdigit():
                        raise BuildError(message) from None
                    self.broken.append({"file": f"chapters/{template}", "error": message.removeprefix("manual: ")})
                    marked, starts = "", []
                    body = ("::: {.callout .stub}\nThis section does not build against OpenOSC "
                            f"{self.version} yet.\n:::\n")
                body, glued = lost_blank_lines(body, starts)
                self.glued += [f"chapters/{template}:{line}" for line in glued]
                body = self.anchor_subsections(body)
                if re.match(r"\s*#{1,2} ", body):
                    fail(f"chapters/{template}: starts with a heading; its title comes from manual.yml")
                # A derived section records the fingerprint of the feature it was written for:
                # {#! fingerprint: 0123456789abcdef !#}. When the firmware changes the feature, it is stale.
                # A feature that differs between boards has one fingerprint per board: the line lists
                # them all, separated by spaces. A page's own text (index.md) is not tied to one.
                if "feature" in node and not node.get("optional"):
                    written = (MANUAL / "chapters" / template).read_text()
                    recorded = re.search(r"\{#!\s*fingerprint:\s*([0-9a-f ]+?)\s*!#\}", written)
                    if not recorded or node["feature"]["fingerprint"] not in recorded.group(1).split():
                        self.stale.append({"file": f"chapters/{template}", "feature": node["feature"],
                                           "recorded": recorded.group(1) if recorded else None})
            elif template and "sections" not in node and "derive" not in node and not node.get("optional"):
                self.stubs.append({"file": f"chapters/{template}", "brief": node.get("brief", ""),
                                   "feature": node.get("feature"), "sources": node.get("sources", [])})
                brief = " ".join(str(node.get("brief", "")).split())
                body = f"::: {{.callout .stub}}\n{brief or 'This section is planned.'}\n:::\n"
            path = source / f"{index:03d}-{(template or 'part').replace('/', '-')}"
            path.write_text(f"{heading}\n\n{body}\n")
            paths.append(path)
        # The work list: what a writer (a person or the agent) has to do for this board.
        import json
        (self.out / "worklist.json").write_text(json.dumps(
            {"board": self.board["id"], "version": self.version, "missing": self.stubs, "stale": self.stale,
             "broken": self.broken, "open": self.open_notes}, indent=1, ensure_ascii=False) + "\n")
        if self.broken:
            print(f"manual: {self.board['id']}: {len(self.broken)} section(s) do not build against this firmware "
                  f"({self.out / 'worklist.json'}, \"broken\"):")
            for entry in self.broken:
                print(f"  {entry['error']}")
        if self.unfinished_figures:
            print(f"manual: {self.board['id']}: {len(self.unfinished_figures)} drawing(s) still to be made: "
                  + ", ".join(sorted(self.unfinished_figures)))
            if self.release:
                fail("--release: a drawing of course/figures.yml is still a placeholder (tools/figures.py --list)")
        if (self.stubs or self.stale) and self.release:
            first = (self.stubs or self.stale)[0]["file"]
            fail(f"--release: {len(self.stubs)} section(s) not written and {len(self.stale)} stale, first: {first}")
        if self.glued:
            fail(f"{self.board['id']}: a paragraph, heading or box lost the blank line before it when the template was "
                 "rendered, so it would run on into the text above. A block tag at the end of the line above "
                 "swallows the line break: write it as {% endif +%}.\n  " + "\n  ".join(self.glued))
        # A ref() that named a subsection this edition does not have (a heading inside {% if %}) lands on the
        # section after all.
        absent = {(ident, section) for ident, section in self.wanted_subsections if ident not in self.anchored}
        for path in paths if absent else ():
            text = path.read_text()
            for ident, section in absent:
                text = text.replace(f"](#{ident})", f"](#{section})")
            path.write_text(text)
        landed = len(self.wanted_subsections) - sum(1 for item in self.wanted_subsections if tuple(item) in absent)
        print(f"manual: {self.board['id']}: {landed} reference(s) land on the subsection they name")
        missing = [f"{where}: ref({target!r}): that section marks no such place with place()"
                   for ident, target, where in self.wanted_places if ident not in self.places]
        if missing:
            fail("\n  ".join(missing))
        unused = sorted(set(self.catalog) - self.used_shots - {self.manifest.get("cover_shot")})
        if unused:
            print(f"manual: {self.board['id']}: screenshots no section uses: {', '.join(unused)}")
        return paths

    def assemble(self, paths):
        """Copy assets beside the output and write the cover and the Pandoc metadata."""
        for name in ("assets", "fonts"):
            shutil.rmtree(self.out / name, ignore_errors=True)
        shutil.copytree(MANUAL / "assets", self.out / "assets", ignore=shutil.ignore_patterns("*.lua"))
        shutil.copytree(fonts.ensure(), self.out / "fonts")
        shutil.rmtree(self.out / "photos", ignore_errors=True)
        for name in sorted(self.used_photos):      # only the pictures this edition shows
            (self.out / "photos" / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(photos.PHOTOS / name, self.out / "photos" / name)
        title = self.env.from_string(self.manifest["title"]).render(self.context)
        templates = jinja2.Environment(loader=jinja2.FileSystemLoader(str(MANUAL / "templates")),
                                       undefined=jinja2.StrictUndefined, autoescape=True)
        (self.out / "cover.html").write_text(templates.get_template("cover.html").render(
            self.context, title=title, manifest=self.manifest,
            # The cover's picture is one of the screenshots: it carries that screenshot's own description.
            cover_alt=self.catalog[self.manifest["cover_shot"]]["alt"],
            tagline=self.env.from_string(self.manifest["tagline"]).render(self.context)))
        # The page after the cover: what the manual is, what was checked, and the publisher's disclaimer.
        (self.out / "notice.html").write_text(templates.get_template("notice.html").render(
            self.context, licence_title=self.titles.get("reference/licence", "Licence and credits"),
            safety_title=self.titles.get("safety", "Stay safe")))
        (self.out / "meta.yaml").write_text(yaml.safe_dump({
            "pagetitle": f"{title} · OpenOSC {self.version}, revision {self.edition['revision']}", "lang": "en",
            "toc-title": "Contents"}))
        self.name = f"OpenOSC-Manual-{self.board['name']}-v{self.edition['version']}"
        # The output of an earlier edition does not stay beside this one: a check that reads "the manual" in this
        # folder would read the old file and report on it (it happened on 10 December 2026, after a rebase onto a new
        # edition). Only this board's own manual files of other editions go; everything else in the folder stays.
        for stale in sorted(self.out.glob(f"OpenOSC-Manual-{self.board['name']}-v*")):
            if stale.is_file() and not stale.name.startswith(self.name + ".") and not stale.name.startswith(self.name + "-"):
                stale.unlink()
                print(f"manual: {self.board['id']}: removed the earlier edition's {stale.name}")

    def pandoc(self, paths, output, print_variant):
        command = ["pandoc", *[str(path) for path in paths], "--from", PANDOC_FROM, "--to", "html5", "--standalone",
                   "--toc", "--toc-depth=2", "--number-sections", "--section-divs", "--wrap=none",
                   "--metadata-file", "meta.yaml", "--css", "assets/manual.css",
                   "--template", str(MANUAL / "templates/page.html"),
                   "--include-before-body", "cover.html", "--include-before-body", "notice.html",
                   # A formula ($...$) leaves Pandoc as a span holding its notation; tools/maths.py sets it below.
                   # The template names no script, so none is loaded.
                   "--mathjax",
                   "--output", output]
        if print_variant:
            command += ["--lua-filter", str(MANUAL / "assets/footnotes.lua")]
        run(command, cwd=self.out)
        path = self.out / output
        page, formulas = maths.set_formulas(path.read_text())
        page = _TWO_MARKS.sub(r"\1", page)
        glossary_terms(page, self.board["id"])
        page_checks(page, self.board["id"], self.release)
        if print_variant:
            page = number_continued_lists(page)
        else:
            print(f"manual: {self.board['id']}: {formulas} formula(s) set")
        path.write_text(page)
        if self.release and not print_variant:
            # Lettering on lettering, or on a line, in any drawing (tools/collisions.py). The fonts are beside the
            # page by now, so the drawings are rendered as the page shows them.
            found = collisions.check(path, [weasyprint_python(), "-m", "weasyprint"])
            if found is None:
                print(f"manual: {self.board['id']}: the drawings were NOT checked for colliding lettering "
                      "(numpy, Pillow or pdftoppm is missing)")
            elif found:
                fail(f"{self.board['id']}: lettering collides in {len(found)} drawing(s) (python3 tools/collisions.py "
                     f"{path} --pictures <folder> marks them):\n  " + "\n  ".join(
                         f"drawing {number}: {caption[:100]}" for number, caption, _, _ in found[:20]))
            else:
                print(f"manual: {self.board['id']}: no lettering collides in the drawings")

    def pdf(self, page):
        label, size = PAGES[page]
        # A drawing set into the page is scaled to the width of the text. A tall one would then be higher than the
        # page, and a figure does not break: so a drawing is never higher than a page of this size holds, less
        # DRAWING_ROOM_MM for the figure's own margins and a caption of four lines. The page's margins are those
        # of @page in assets/manual.css. tools/pdf.py still fails the build if anything reaches beyond a page.
        tallest = PAGE_HEIGHT_MM[page] - PAGE_MARGINS_MM - DRAWING_ROOM_MM
        rules = f"@page {{ size: {size}; }}\nfigure.circuit svg {{ max-height: {tallest:.0f}mm; width: auto; }}\n"
        if page != "a4":  # The cover block is sized to the page.
            height = {"letter": "11in"}[page]
            rules += f".cover {{ height: {height}; }}\n"
        (self.out / f"page-{page}.css").write_text(rules)
        target = f"{self.name}-{label}.pdf"
        # tools/pdf.py renders with WeasyPrint as a library and then looks at every page for text or
        # pictures beyond the page's content area. Status 3: the PDF is written, but something sticks out.
        command = [weasyprint_python(), str(MANUAL / "tools/pdf.py"), "print.html", target,
                   "--stylesheet", f"page-{page}.css", "--report", f"layout-{page}.json", "--date", str(self.epoch)]
        # The sketches go into the PDF itself as attached files: a reader who has the PDF and nothing else can
        # save them from it and does not have to copy code off the pages.
        for path, description in sketch_files():
            command += ["--attach", f"{path}={path.name}={description}"]
        result = subprocess.run(command, cwd=self.out, env={**os.environ, "SOURCE_DATE_EPOCH": str(self.epoch)},
                                capture_output=True, text=True)
        if result.returncode == 3:
            self.outside.append(f"{label}:\n{result.stdout.rstrip()}")
        elif result.returncode != 0:
            fail(f"tools/pdf.py failed with status {result.returncode}\n{result.stderr.strip()}")
        elif result.stdout.strip():  # what it put right by itself: page numbers that WeasyPrint left a page behind
            print(f"manual: {self.board['id']}: {label}:\n{result.stdout.rstrip()}")
        return self.out / target


# A numbered list that goes on after a paragraph, a box or a heading carries start="N" in the HTML. A browser numbers
# it from N. WeasyPrint 70.0 does not read the attribute and prints the list from 1, so "repeat steps 9 and 10" pointed
# at steps the page did not have, and the questions of a chapter no longer matched their answers (found in print by
# the course team, December 2026; in every edition until 0.23.20-4). The list's counter is therefore set in a style,
# which WeasyPrint does read, in the print variant only.
_CONTINUED_LIST = re.compile(r'<ol\b([^>]*?)\bstart="(\d+)"([^>]*)>')


def number_continued_lists(text):
    def numbered(match):
        before, start, after = match.groups()
        if "style=" in before + after:
            fail(f'a numbered list with start="{start}" already carries a style: tools/build.py cannot set its counter')
        return f'<ol{before}start="{start}"{after} style="counter-reset: list-item {int(start) - 1}">'
    return _CONTINUED_LIST.sub(numbered, text)


def glossary_terms(page, board):
    """Stops the build when the glossary has a definition without a term of its own. A term line that follows a
    definition with no blank line between prints as the tail of that definition, and its own definition then stands
    under the term before it (52 terms of the ZT-706S edition did, until an outside review counted them). Also when
    the terms are not in alphabetical order, which the page promises, or when one stands twice."""
    start = page.find('id="sec-reference-glossary"')
    if start < 0:
        return
    end = page.find("<section", page.find("</dl>", start) if "</dl>" in page[start:] else start + 1)
    part = page[start:end if end > start else len(page)]
    last = part.rfind("</dl>")
    part = part[:last] if last > 0 else part
    terms, definitions = len(re.findall(r"<dt[ >]", part)), len(re.findall(r"<dd[ >]", part))
    if terms != definitions:
        fail(f"{board}: the glossary has {terms} terms for {definitions} definitions: a term line needs a blank line "
             "above it (chapters/reference/glossary.md), also where a tag line stands between")
    names = [_text(name) for name in re.findall(r"<dt[^>]*>(.*?)</dt>", part, flags=re.S)]
    for one, next_one in zip(names, names[1:]):
        if one.casefold() > next_one.casefold():
            fail(f"{board}: the glossary is not in alphabetical order: \"{one}\" stands before \"{next_one}\" "
                 "(chapters/reference/glossary.md; capitals and small letters count alike)")
        if one.casefold() == next_one.casefold():
            fail(f"{board}: the glossary has the term \"{one}\" twice")


_NOT_TEXT = re.compile(r"<(script|style|pre|code|svg)\b.*?</\1>", re.S)
_LEFTOVER = re.compile(r":::|\{\{|\}\}|\{%|%\}|\{#|#\}|\*\*\w|(?:^|(?<=>))\s*#{2,6} \w")
_UNSET = re.compile(r"\$[^$\s][^$]{0,80}\$")   # a formula between dollar signs that nothing set
# A sentence's full stop after words that end in their own mark: the screen's text ("RESTART DEVICE?", "... ARE
# KEPT.") or a section's title that is a question. The quoted words are exact, so the second mark is the one to go.
_TWO_MARKS = re.compile(r'(<span class="screen-text[^"]*">[^<]*[.?!]</span>|<a [^>]*class="xref"[^>]*>[^<]*[?!]</a>)\.(?![.\w])')


def _caption(text):
    """A caption as HTML. A caption does not pass through Pandoc, so a formula between dollar signs is handed on
    here in the form Pandoc gives one, and tools/maths.py sets it with the others."""
    return re.sub(r"\$([^$\s][^$]*)\$", lambda found: f'<span class="math inline">\\({found.group(1)}\\)</span>',
                  html.escape(text, quote=False))
_GLUED = re.compile(r"[a-z)]\.(?:\d{1,2}\. |[-*] )[A-Z]")


def _text(fragment):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment))).strip()


def page_checks(page, board, release):
    """What used to be found only by reading the print: markup that reached the page as text (a box whose fence did
    not close, a template tag, emphasis left open), a list item glued to the sentence before it, and a numbered list
    that the converter made out of running text (a line that begins "5) and"). The first two stop every build. The
    third is a judgement by rule of thumb: it is printed, and stops a release build."""
    prose = _NOT_TEXT.sub(" ", page)
    found = []
    for node in re.findall(r">([^<>]+)<", prose):
        node = html.unescape(node)
        for rule, what in ((_LEFTOVER, "markup printed as text"), (_GLUED, "a list item glued to a sentence"),
                           (_UNSET, "a formula printed as text")):
            hit = rule.search(node)
            if hit:
                found.append(f"{what}: ...{' '.join(node[max(0, hit.start() - 50):hit.end() + 40].split())}...")
    if found:
        fail(f"{board}: the page holds {len(found)} place(s) that print wrong:\n  " + "\n  ".join(found[:12]))
    suspects = []
    for match in re.finditer(r"<ol\b[^>]*>", page):
        item = re.search(r"<li[^>]*>(.*?)</li>", page[match.end():match.end() + 6000], flags=re.S)
        if not item:
            continue
        first = _text(item.group(1))
        before = _text(page[max(0, match.start() - 400):match.start()])
        closed = re.search(r"</(h\d|figcaption|div|p|table|section|figure|pre)>\s*$", page[max(0, match.start() - 40):match.start()])
        if (first and first[0].islower()) or (before and before[-1] not in ".:;!?\u201d\")" and not closed):
            suspects.append(f"after ...{before[-60:]} | first item: {first[:60]}")
    if suspects:
        text = (f"{board}: {len(suspects)} numbered list(s) look like running text that the converter took for a "
                "list:\n  " + "\n  ".join(suspects[:12]))
        if release:
            fail(text)
        print("manual: " + text)


def weasyprint_python():
    """The Python that WeasyPrint is installed for: the interpreter in the first line of its command.
    With `pip install` that is this Python; with `pipx install` it is the one of WeasyPrint's own venv."""
    command = shutil.which("weasyprint")
    if not command:
        fail("weasyprint is not installed")
    first = Path(command).read_bytes().split(b"\n", 1)[0].decode(errors="replace")
    if first.startswith("#!"):
        interpreter = first[2:].strip().split()[0]
        if Path(interpreter).exists():
            return interpreter
    return sys.executable


def check_weasyprint(strict):
    result = subprocess.run(["weasyprint", "--version"], capture_output=True, text=True)
    version = result.stdout.strip().split()[-1] if result.returncode == 0 and result.stdout.strip() else None
    if version != WEASYPRINT:
        message = f"WeasyPrint {WEASYPRINT} is expected, found {version or 'none'} (pip install weasyprint=={WEASYPRINT})"
        if strict or version is None:
            fail(message)
        print(f"manual: {message}")


def build(board, formats, release, any_weasyprint):
    problems = photos.check()   # a picture with metadata, or one nobody listed, stops every build
    if problems:
        fail("\n  ".join(problems))
    book = Book(board, release)
    book.out.mkdir(parents=True, exist_ok=True)
    shots.take(board)
    paths = book.render()
    book.assemble(paths)
    outputs = [book.sketches()]
    if "html" in formats:
        book.pandoc(paths, f"{book.name}.html", print_variant=False)
        outputs.append(book.out / f"{book.name}.html")
    pages = [page for page in PAGES if page in formats]
    if pages:
        check_weasyprint(strict=not any_weasyprint)
        book.pandoc(paths, "print.html", print_variant=True)
        outputs += [book.pdf(page) for page in pages]
    sections = sum(1 for _, template, node in book.plan()
                   if template and "sections" not in node and "derive" not in node and not node.get("optional"))
    print(f"manual: {board}: {sections - len(book.stubs)} of {sections} sections written, {len(book.stubs)} missing, "
          f"{len(book.stale)} stale, {len(book.open_notes)} open note(s) (build/{board}/worklist.json)")
    for path in outputs:
        print(f"  {path.relative_to(REPO)}  ({path.stat().st_size // 1024} KiB)")
    if book.outside:
        fail(f"{board}: text or pictures reach beyond the page (see build/{board}/layout-*.json):\n"
             + "\n".join(book.outside))
    # While openosc.lock is ahead of openosc.accepted.json, say what the new release still asks of the manual.
    delta = releases.Delta()
    if not delta.same:
        delta.write()
        print("manual: " + delta.summary())
        mine = [item for item in delta.open_items() if item["kind"] != "build" or item["key"] == board]
        if release and mine:
            fail(f"--release: {len(mine)} item(s) of the move to {delta.lock['ref']} are open, first: "
                 f"{mine[0]['kind']} {mine[0]['key']} (build/release/delta.md)")
    return outputs


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--board", choices=boards())
    group.add_argument("--all", action="store_true", help="every board of boards")
    parser.add_argument("--formats", default="html,a4,letter", help="comma-separated: html, a4, letter")
    parser.add_argument("--release", action="store_true", help="fail when a section is not written")
    parser.add_argument("--any-weasyprint", action="store_true", help="accept another WeasyPrint version")
    args = parser.parse_args(argv)
    formats = set(args.formats.split(","))
    if formats - {"html", *PAGES}:
        parser.error(f"unknown format in {args.formats}")
    for board in boards() if args.all else [args.board]:
        build(board, formats, args.release, args.any_weasyprint)


if __name__ == "__main__":
    main()
