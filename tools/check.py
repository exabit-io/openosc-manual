#!/usr/bin/env python3
"""Check section files against the rules of AUTHORING.md that a machine can check.

  python3 tools/check.py                              # every section file
  python3 tools/check.py chapters/dmm-first/*.md      # only these
  python3 tools/check.py --board zt703s               # names are checked against this board (default zt706s)
  python3 tools/check.py --errors                     # without the warnings

Errors (exit status 1): a top heading, a key that is not on the instrument, a path through Settings or through
one of the menus of the keys (inventory.MENU_ROOTS: Analyze, Channel, Trigger, Measurement, Wave, Params) that the
instrument does not have, a menu item that is not a text of the firmware, a cited source file the firmware does not
have, a derived section without its fingerprint line, a missing sources line, a word written twice in a
row, leftover template or to-do markers. Warnings: screen text that is not in the firmware's English
catalogue, a section far outside the length range, a menu path that starts inside a menu instead of at its
name and fits no menu or more than one. A warning is a prompt to look, not a verdict.

The build itself (tools/build.py) already fails on an unknown shot() or ref() and on template errors.
"""
import argparse
import json
from pathlib import Path
import re
import sys

import jinja2
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import circuits  # noqa: E402
import inventory  # noqa: E402
import openosc  # noqa: E402
import photos  # noqa: E402
import release  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
CALL = r'%s\(\s*((?:"[^"]*"\s*,?\s*)+)\)'
STRINGS = re.compile(r'"([^"]*)"')
MARKERS = re.compile(r"\b(TODO|TBD|FIXME|XXX|lorem ipsum)\b", re.I)
# The length of a section, in words: the method, its closing checks where the writer has marked them, and the whole.
METHOD_WORDS, CHECKS_WORDS, WHOLE_WORDS = 950, 350, 1300
CHECKS = re.compile(r"^### [^\n]*\{[^}\n]*\.checks\b[^}\n]*\}[ \t]*$", re.M)
# A formula is written as mathematics, between dollar signs, and the build sets it (tools/maths.py; the owner's order
# of 10 December 2026: "it should look like it was written with LaTeX"). A division sign in a section's text is a
# formula still written in plain characters. Code, the template's own lines and the sources line are left out.
DIVISION = re.compile(r"÷")
CODE = re.compile(r"```.*?```|`[^`\n]*`|\{#!.*?!#\}|\{%.*?%\}|\{\{.*?\}\}", re.S)
# A block tag at the end of a line of text takes that line's break with it (trim_blocks), so a list item or a step on
# the next line is glued to the sentence: "...on an overload.- Size." (found in print, December 2026). `+%}` keeps
# the break. The build's own guard (tools/build.py, mark_blocks) sees a block after a blank line, and so does this
# one; it also sees the list item, the step and the table row that follow with no blank line between, and two words
# that the lost break joins into one.
ENDS_IN_TAG = re.compile(r"\{%[^%]*%\}$")
STARTS_ITEM = re.compile(r"\s*(?:[-*+] |\d+\. |\|)")
# A box is opened by a line of colons with its classes and closed by a line of colons alone. Text after the closing
# colons makes the line no fence at all, and the whole box prints with its markup showing (found in print in
# dmm-functions/dc-voltage, December 2026, in every edition up to 0.23.20-4).
BAD_FENCE = re.compile(r"^[ \t]*:{3,}(?!:)(?![ \t]*$)(?![ \t]*\{[^}]*\}[ \t]*$)", re.M)
# A line that begins with a value and then ")" and a space can render as "5) and ...", which the converter reads as
# the start of a numbered list, even in the middle of a sentence inside a step ("(page 5. and 8.8 V ...", found in
# print in time/timer, December 2026). Keep the bracket's opening on the same line as the value.
VALUE_THEN_BRACKET = re.compile(r"^[ \t]*\{\{[^{}]*\}\}\)[ \t]", re.M)
# A glossary definition that begins with "(1) " or "1. " is read as a numbered list of one item, so its first sense
# prints as "1." while a "(2)" later in the line stays as typed (the entry Joint, December 2026). Escape the first
# bracket with a backslash, or word the senses without a number at the start.
DEFINITION_MARKER = re.compile(r"^:[ \t]+(?:\{%[^%\n]*%\})?\(?\d+[.)][ \t]", re.M)


def calls(text, name):
    """The string arguments of every {{ name("a", "b") }} in a section."""
    return [STRINGS.findall(match.group(1)) for match in re.finditer(CALL % name, text)]


# A word twice in a row is nearly always an editing accident ("Let Let Auto Setup do the work"). A helper
# call is read as the words it prints, because the accident is usually a link title inside a sentence.
PRINTS = re.compile(r'\{\{\s*(?:ref\(\s*"[^"]*"\s*,\s*"([^"]*)"\s*\)|(?:says|key)\(\s*"([^"]*)"\s*\))\s*\}\}')
TWICE = re.compile(r"\b([A-Za-z]{2,})[ \t]*\n?[ \t]*\b\1\b(?![-'’])")
TWICE_ALLOWED = {"that that", "had had", "is is"}


def doubled(text):
    """Words written twice in a row in the prose of a section."""
    text = re.sub(r"^```.*?^```", "\n\n", text, flags=re.S | re.M)
    text = re.sub(r"\{#!.*?!#\}|\{%.*?%\}", " ", text, flags=re.S)
    text = PRINTS.sub(lambda found: found.group(1) or found.group(2) or "", text)
    text = re.sub(r"\{\{.*?\}\}", " | ", text, flags=re.S)
    found = []
    for line in re.split(r"\n[ \t]*\n", text):  # paragraph by paragraph
        if line.lstrip().startswith("|"):
            continue  # a table: the same word in two cells is not an accident
        for match in TWICE.finditer(re.sub(r"[*_`]", "", line)):
            if match.group(0).lower() not in TWICE_ALLOWED and not match.group(1).isupper():
                found.append(" ".join(match.group(0).split()))
    return found


def words(text):
    text = re.sub(r"^```.*?^```", " ", text, flags=re.S | re.M)  # code is not prose
    text = re.sub(r"\{#!.*?!#\}|\{\{.*?\}\}|\{%.*?%\}", " ", text, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9'’-]+", text))


class Blank(jinja2.ChainableUndefined):
    """Stands for every helper and fact that the checker does not have when it reads a section as one board's edition."""
    def __call__(self, *_arguments, **_named):
        return self


class Checker:
    def __init__(self, board):
        self.board = yaml.safe_load((REPO / "boards" / f"{board}.yml").read_text())
        self.keys = set(map(str, self.board["keys"]))
        found = inventory.build(board)
        features = found["features"]
        self.settings_paths = {tuple(f["path"]) for f in features}
        # Every path through the menus: Settings, and the menus of the keys page by page (inventory.menu_paths()).
        self.menu_prefixes = {path[:n] for path in self.settings_paths | {tuple(entry["path"]) for entry in found["menu_paths"]}
                              for n in range(1, len(path) + 1)}
        self.roots = {path[0] for path in self.menu_prefixes}
        self.labels = {path[-1] for path in self.menu_prefixes}
        self.derived = {f["id"]: f for f in features}
        # The chapters and sections of manual.yml that this board's edition does not have.
        manifest = yaml.safe_load((REPO / "manual.yml").read_text())
        applies = lambda node: board in node.get("boards", [board])  # noqa: E731
        self.left_out, self.derives = set(), set()
        for part in manifest["parts"]:
            for chapter in part["chapters"]:
                if not (applies(part) and applies(chapter)):
                    self.left_out.add(chapter["id"])
                if "derive" in chapter:
                    self.derives.add(chapter["id"])
                self.left_out |= {f"{chapter['id']}/{section['id']}" for section in chapter.get("sections", [])
                                  if not applies(section)}
        self.templates = jinja2.Environment(undefined=Blank, comment_start_string="{#!", comment_end_string="!#}")
        catalogue = json.loads((openosc.root() / "locales/en.json").read_text())["strings"]
        self.texts = {variant for entry in inventory.texts(catalogue).values() for variant in entry["variants"]}
        # A narrow row shows a shorter wording of its name, and a section may quote that one.
        self.wordings = {}
        for entry in inventory.texts(catalogue).values():
            for variant in entry["variants"]:
                self.wordings.setdefault(variant, set()).add(entry["text"])
        self.firmware = set(release.tree(openosc.root(), "HEAD"))

        def leaves(node):  # the catalogue nests some groups of texts
            if isinstance(node, dict):
                for value in node.values():
                    yield from leaves(value)
            elif isinstance(node, list):
                for value in node:
                    yield from leaves(value)
            else:
                yield str(node)

        self.screen = set(leaves(catalogue)) | set(map(str, self.board.get("screen_words", [])))
        # A message of several lines ("No baud rate: too few clean edges\nCapture more characters ...") is
        # quoted a line at a time: each of its lines is a text of the screen.
        self.screen |= {line for text in list(self.screen) if "\n" in text for line in text.split("\n") if line.strip()}
        # Texts the firmware prints that are not in the catalogue (Recovery, status words, measurement tags)
        # are string literals in its source: a says() that matches one exactly is at least a text the
        # firmware has. Where and when it appears is still the reviewer's to check.
        literal = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
        for folder in ("src", "include"):
            for path in (openosc.root() / folder).rglob("*.[ch]pp"):
                for match in literal.finditer(path.read_text(errors="replace")):
                    self.screen.add(match.group(1).replace('\\"', '"').replace("\\\\", "\\"))
        # Practice circuits: section id -> the manual sections its circuits claim to exercise.
        self.exercises = {}
        for name, entry in circuits.load()[0].items():
            self.exercises.setdefault(entry.get("section", name), []).extend(entry.get("exercises", []))
        self.errors, self.warnings = [], []

    def feature_of(self, path):
        """The inventory feature a file under a derived chapter documents, if any."""
        parts = path.relative_to(REPO / "chapters").with_suffix("").parts
        ident = "/".join(parts[:-1] if parts[-1] == "index" else parts)
        return self.derived.get(ident)

    def edition_has(self, path):
        """Whether this board's edition prints a section file."""
        ident = path.relative_to(REPO / "chapters").with_suffix("").as_posix()
        chapter = ident.split("/")[0]
        if chapter in self.left_out or ident in self.left_out:
            return False
        if chapter not in self.derives or path == REPO / "chapters" / chapter / "index.md":
            return True
        feature = self.feature_of(path)     # a file about a row or a page of another board, or of no board any more
        return feature is not None and (feature["kind"] == "row") == (path.stem != "index")

    def menus_named(self, text):
        """The menu(...) calls that this board's edition prints: those inside {% if board.id == ... %} for the other
        board are not this board's to check. Every call of the file, when the section cannot be read that way."""
        named = []
        try:
            self.templates.from_string(text).render(board=self.board, menu=lambda *path: named.append(path) or "")
        except Exception:  # noqa: BLE001  a condition on something the checker does not have
            return [tuple(arguments) for arguments in calls(text, "menu") if arguments]
        return named

    def same(self, written, label):
        return written == label or label in self.wordings.get(written, ())

    def fits(self, written, path):
        return len(written) == len(path) and all(map(self.same, written, path))

    def nearest(self, written):
        """The paths of the menus that end in the last item of a wrong path, best first: those of the same menu,
        then those that have more of the written items. Or that no menu has such a row."""
        ends = [path for path in self.menu_prefixes if len(path) > 1 and self.same(written[-1], path[-1])]
        if not ends:
            return f"no menu has a row {written[-1]}"
        mine = [path for path in ends if path[0] == written[0]] or ends
        mine.sort(key=lambda path: (-sum(item in path for item in written), len(path), path))
        return "the nearest: " + "; ".join(" > ".join(path) for path in mine[:3])

    def menu_path(self, written, error, warn):
        """A menu(...) call against the menus of the instrument. One that starts at the name of a menu has to be a
        path of it. One that starts inside a menu ("Device", "Power", ... in the chapter about Settings) is only a
        warning, because nothing in the call says which menu is meant: when it fits none, or several."""
        shown = f"menu({', '.join(map(repr, written))})"
        if written[0] in self.roots:
            if not any(self.fits(written, path) for path in self.menu_prefixes):
                error(f"{shown} is not a path of the instrument's menus; {self.nearest(written)}")
            return
        size = len(written)
        inside = {path[:-size] for path in self.menu_prefixes if len(path) > size and self.fits(written, path[-size:])}
        if not inside:
            warn(f"{shown} does not start at the name of a menu, and it fits inside none; {self.nearest(written)}")
        elif len({path[0] for path in inside}) > 1:
            warn(f"{shown} does not start at the name of a menu, and it fits inside several: "
                 + "; ".join(" > ".join(path) for path in sorted(inside)) + ": start it at the menu's name")

    def check(self, path):
        text = path.read_text()
        name = str(path.relative_to(REPO))
        error = lambda message: self.errors.append(f"{name}: {message}")  # noqa: E731
        warn = lambda message: self.warnings.append(f"{name}: {message}")  # noqa: E731
        body = re.sub(r"\{#!.*?!#\}", "", text, flags=re.S).lstrip()
        if re.match(r"#{1,2} ", body):
            error("starts with a heading: the title comes from manual.yml or the inventory")
        if not re.search(r"\{#!\s*sources:\s*\S.*?!#\}", text, re.S):
            error("no sources line: {#! sources: wiki:Page; src:path !#}")
        if MARKERS.search(body):
            error(f"leftover marker: {MARKERS.search(body).group(0)}")
        feature = self.feature_of(path)
        # <id>.md documents a row. Where this board has a page of that id (its text would be <id>/index.md),
        # the file belongs to another board's row and is not this board's to check.
        if feature and path.stem != "index" and feature["kind"] == "row":
            recorded = re.search(r"\{#!\s*fingerprint:\s*([0-9a-f ]+?)\s*!#\}", text)
            if not recorded:
                error(f"no fingerprint line: {{#! fingerprint: {feature['fingerprint']} !#}}")
            elif feature["fingerprint"] not in recorded.group(1).split():
                error(f"fingerprint {recorded.group(1)} does not include this board's {feature['fingerprint']}: "
                      "the firmware changed or the boards differ; check the text, then update or add to the line")
        # A link into the middle of a section, ref("chapter/section#name", ...), needs {{ place("name") }} in that
        # section. The build stops on a missing one; so does this, without a build (five such links reached a
        # preview build on 10 December 2026).
        for target, place in dict.fromkeys(re.findall(r'ref\(\s*"([a-z0-9/-]+)#([a-z0-9-]+)"', text)):
            aimed = [REPO / "chapters" / f"{target}.md", REPO / "chapters" / target / "index.md"]
            aimed = [candidate for candidate in aimed if candidate.exists()]
            if aimed and not any(re.search(r'place\(\s*"' + re.escape(place) + r'"\s*\)', candidate.read_text())
                                 for candidate in aimed):
                error(f'ref("{target}#{place}", ...): {aimed[0].relative_to(REPO)} marks no place("{place}"): mark the '
                      "place there, or drop the name and link the section")
        for arguments in calls(text, "key"):
            for key in arguments:
                if key not in self.keys:
                    error(f'key("{key}") is not a key of the instrument: {", ".join(sorted(self.keys))}')
        for written in dict.fromkeys(self.menus_named(text)) if self.edition_has(path) else ():
            self.menu_path(written, error, warn)
        for arguments in calls(text, "menu"):
            for item in arguments:
                if item not in self.texts:
                    error(f'menu(... "{item}" ...): the firmware has no text "{item}" (locales/en.json): a menu path '
                          "names each item exactly as the screen shows it")
        for cited in sorted(release.citations(text)[0]):
            if cited not in self.firmware:
                error(f"the sources line cites {cited}, which is not a file of the firmware at {openosc.version()}")
        for twice in doubled(text):
            error(f'"{twice}": the same word twice in a row')
        for match in DEFINITION_MARKER.finditer(text):
            error(f"line {text.count(chr(10), 0, match.start()) + 1}: the definition begins with a number in brackets or "
                  "with a full stop, which the converter reads as a numbered list: escape the first bracket or reword")
        plain = CODE.sub(lambda found: re.sub(r"[^\n]", " ", found.group(0)), text)
        for match in DIVISION.finditer(plain):
            error(f"line {plain.count(chr(10), 0, match.start()) + 1}: a division sign in the text: write the formula as "
                  "mathematics, between dollar signs, with the division as a fraction")
        for match in VALUE_THEN_BRACKET.finditer(text):
            error(f"line {text.count(chr(10), 0, match.start()) + 1}: the line begins with a value and a closing bracket; if "
                  "the value is a number the converter starts a numbered list there: rewrap so the bracket opens on this line")
        for match in BAD_FENCE.finditer(text):
            error(f"line {text.count(chr(10), 0, match.start()) + 1}: a line of colons opens a box with its classes in "
                  "braces or closes one alone; with other text on the line the box prints with its markup showing")
        lines = text.split("\n")
        for number, line in enumerate(lines[:-1], 1):
            line = line.rstrip()
            if not (ENDS_IN_TAG.search(line) and not line.endswith("+%}") and re.sub(r"\{%.*?%\}", "", line).strip()):
                continue
            below = lines[number]
            if STARTS_ITEM.match(below):
                error(f"line {number}: the block tag at the end of the line takes the line break with it, and the item "
                      f"on line {number + 1} is glued to this sentence: close the tag with +%}}")
            elif not below.strip():
                # The build's guard finds this too, but only in a build; a commit made after the check alone did not
                # build (10 December 2026).
                if any(later.strip() for later in lines[number:]):
                    error(f"line {number}: the block tag at the end of the line takes the line break with it, so the "
                          "blank line below no longer parts two paragraphs and the text after it runs on: close the "
                          "tag with +%}")
            elif (not below[:1].isspace() and not below.startswith("{%")
                  and not re.sub(r"(\{%[^%]*%\})+$", "", line)[-1:].isspace()):
                error(f"line {number}: the block tag at the end of the line takes the line break with it, and the first "
                      f"word of line {number + 1} is glued to the last word here: put a space before the tag, or close "
                      "it with +%}")
        for arguments in calls(text, "says"):
            for said in arguments:
                if said not in self.screen:
                    warn(f'says("{said}") is not in the English catalogue or the firmware source: check the exact text')
        # A practice circuit must link every section its data says it exercises, or the coverage table lies.
        if path.parent.name == "practice":
            for target in dict.fromkeys(self.exercises.get(path.stem, [])):
                if not re.search(r'ref\(\s*"' + re.escape(target) + '(#[a-z0-9-]+)?"', text):
                    error(f'circuits.yml says this circuit exercises {target}, but the section never links it with '
                          f'ref("{target}", ...): add a step that uses it, or have it dropped from the data')
        count = words(body)
        if count < 120 and path.stem != "index":
            warn(f"{count} words: is everything a beginner needs here?")
        # A way of measuring ends with its check (M11), so a method is not split away from its checks to meet the
        # length. The writer marks the closing subsection, `### The checks {.checks}`; the method before it and the
        # checks are then counted apart, with a ceiling for the whole. The lead editor's proposal, December 2026.
        marks = list(CHECKS.finditer(body))
        if marks and not re.search(r"^### ", body[marks[-1].end():], re.M):
            method, checks = words(body[:marks[-1].start()]), words(body[marks[-1].start():])
            if method > METHOD_WORDS:
                warn(f"{method} words before its checks: split the section")
            if checks > CHECKS_WORDS:
                warn(f"its checks are {checks} words: shorten them, or move what is not a check out of them")
            if count > WHOLE_WORDS:
                warn(f"{count} words with its checks: split the section")
        elif marks:
            error("{.checks} marks a subsection that is not the last: a method ends with its check (M11)")
        elif count > METHOD_WORDS:
            warn(f"{count} words: split the section")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--board", default="zt706s")
    parser.add_argument("--errors", action="store_true", help="do not print the warnings")
    arguments = parser.parse_args()
    files = [path.resolve() for path in arguments.files] or sorted((REPO / "chapters").rglob("*.md"))
    checker = Checker(arguments.board)
    for path in files:
        checker.check(path)
    if not arguments.files:     # the whole manual: the picture files and their catalogue too (tools/photos.py)
        checker.errors += photos.check()
    for line in [] if arguments.errors else checker.warnings:
        print(f"warning: {line}")
    for line in checker.errors:
        print(f"error:   {line}")
    print(f"check: {len(files)} file(s), {len(checker.errors)} error(s), {len(checker.warnings)} warning(s)")
    return 1 if checker.errors else 0


if __name__ == "__main__":
    sys.exit(main())
