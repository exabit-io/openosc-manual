#!/usr/bin/env python3
"""What a new OpenOSC release changes for the manual, and what is still to be done about it.

Two files name two releases:

  openosc.lock            the release the manual is built against (tools/openosc.py --pin TAG moves it)
  openosc.accepted.json   the release the manual's text was last brought into line with

While they name different releases, this tool compares the firmware, its wiki and the manual's pictures
at the two, and lists every difference a reader could meet:

  release   each release in between: its notes are the maintainer's own account of what changed
  section   a Settings row the firmware gained or changed (the build's work list)
  row       a row of a panel that is new, gone, or offers something else than it did (its choices,
            its default, the variants of the panel it appears in): the Settings pages and every
            instrument panel, read from the firmware by tools/inventory.py
  panel     a panel class of the firmware that the inventory does not open yet
  text      a text the firmware gained (locales/en.json): a new label is a new feature somewhere
  quote     a text the manual quotes with says() or menu() that the firmware no longer has
  picture   a screenshot that no longer shows what it did
  screen    a screen the firmware's own screen test gained: its authors drew a new feature there
  source    a firmware file some section cites as its source, when its content changed
  wiki      a wiki page some section cites, when it changed; and every new wiki page
  language  a language the firmware gained or lost
  file      a file of the release, by its name without the version, that was added or dropped

Some items close by themselves: the section exists and carries the row's fingerprint, the new text is
quoted somewhere in the manual, the manual no longer quotes the text that went away. Every other item is
closed by a person who looked: one line in reviews/<tag>.yml saying what the manual did about it, or why
nothing was needed. That file is the record the reviewer of the pull request reads.

  python3 tools/release.py             # write build/release/delta.md and delta.json, print the summary
  python3 tools/release.py --record    # add an empty line to reviews/<tag>.yml for every item that needs one
  python3 tools/release.py --strict    # exit status 1 while an item is open
  python3 tools/release.py --accept    # nothing open: make the pinned release the accepted one

Build every board first (tools/build.py --all): sections and pictures are read from build/<board>/.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory  # noqa: E402
import openosc  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "build" / "release"
# The kinds a person closes with a line in the record, and the record's heading for each.
RECORD = {"release": "releases", "row": "rows", "text": "texts", "picture": "pictures", "screen": "screens",
          "source": "sources", "wiki": "wiki", "language": "languages", "file": "files"}
ROW_FACTS = ("label", "title", "kind", "options", "variants", "default")  # what openosc.accepted.json keeps of a row
SOURCES = re.compile(r"\{#!\s*sources:(.*?)!#\}", re.S)
CALL = r'%s\(\s*((?:"[^"]*"\s*,?\s*)+)\)'
STRINGS = re.compile(r'"([^"]*)"')
# A firmware path written without `src:` in front: docs/SCOPE_TRIGGERS.md, locales/en.json, README.md.
BARE = re.compile(r"(?<![\w:/.-])(?:openosc/)?((?:docs|locales|src|include|scripts|test)/[^\s,;()]+|README\.md)")


def git(repo, *arguments, check=True):
    result = subprocess.run(["git", "-C", str(repo), *arguments], capture_output=True, text=True)
    if check and result.returncode != 0:
        raise SystemExit(f"release: git {' '.join(arguments)} failed in {repo}:\n{result.stderr.strip()}")
    return result.stdout


def boards():
    return sorted(path.stem for path in (REPO / "boards").glob("*.yml"))


def sections():
    """Every section file of the manual, as a path relative to the repository."""
    return sorted(path.relative_to(REPO) for path in (REPO / "chapters").rglob("*.md"))


def citations(text):
    """(firmware paths, wiki pages) a section names in its sources line. `src:path:12-30` cites `path`."""
    found = SOURCES.search(text)
    body = found.group(1) if found else ""
    paths = set(re.findall(r"\bsrc:([^\s,;()]+)", body)) | set(BARE.findall(body))
    paths = {re.sub(r"^openosc/", "", re.sub(r"[:#][\dL,–-]+$", "", path)).rstrip(".") for path in paths}
    # tools/ and circuits/ of this repository are not the firmware's.
    paths = {path for path in paths if not path.startswith(("tools/circuits", "tools/build", "build/", "circuits/"))}
    return paths, set(re.findall(r"\bwiki:([^\s,;()]+)", body))


def quotes():
    """What the manual quotes or shows, and where: ({screen text: [sections]}, {picture id: [sections]})."""
    said, shown = {}, {}
    for path in sections():
        text = (REPO / path).read_text()
        for name in ("says", "menu"):
            for match in re.finditer(CALL % name, text):
                for item in STRINGS.findall(match.group(1)):
                    said.setdefault(item, []).append(str(path))
        for match in re.finditer(r'shot\(\s*"([^"]+)"', text):
            shown.setdefault(match.group(1), []).append(str(path))
    cover = yaml.safe_load((REPO / "manual.yml").read_text()).get("cover_shot")
    if cover:
        shown.setdefault(cover, []).append("the cover")
    return said, shown


def tree(repo, commit):
    """{path: the hash of its content} for every file of a commit."""
    found = {}
    for entry in git(repo, "ls-tree", "-r", "-z", commit).split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            found[path] = meta.split()[2]
    return found


def literals(repo, commit, *folders):
    """Every string literal of the firmware's source at a commit: texts that are not in the catalogue
    (Recovery, status words, measurement tags) are among them."""
    listing = git(repo, "grep", "-h", "-o", "-E", r'"([^"\\]|\\.)*"', commit, "--", *(folders or ("src", "include")),
                  check=False)
    return {line[1:-1].replace('\\"', '"').replace("\\\\", "\\") for line in listing.splitlines()}


def notes(wanted):
    """{tag: the "What's new" part of its release notes}; cached, and empty where GitHub cannot be reached."""
    cache = OUT / "notes.json"
    found = json.loads(cache.read_text()) if cache.exists() else {}
    page = 1
    while set(wanted) - set(found) and page <= 5:
        releases = openosc.github(f"releases?per_page=100&page={page}")
        if not releases:
            break
        for release in releases:
            body = release.get("body") or ""
            part = re.search(r"## What's new(.*?)(?=\n## |\Z)", body, re.S)
            found[release["tag_name"]] = (part.group(1) if part else body).strip()
        page += 1
    OUT.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n")
    return {tag: found.get(tag, "") for tag in wanted}


def screens(board):
    """The names of the screens the firmware's screen test drew for a board (tools/shots.py)."""
    return {path.stem for path in (REPO / "build" / board / "screens").glob("*.png")}


def record_path(ref):
    return REPO / "reviews" / f"{ref}.yml"


def load_record(ref):
    path = record_path(ref)
    record = (yaml.safe_load(path.read_text()) or {}) if path.exists() else {}
    return {heading: dict(record.get(heading) or {}) for heading in RECORD.values()}


def verdict(record, kind, key):
    line = record[RECORD[kind]].get(key)
    return str(line).strip() if line and str(line).strip() else None


class Delta:
    """The differences between the accepted and the pinned release, as items."""

    def __init__(self):
        self.lock, self.accepted = openosc.lock(), openosc.accepted()
        self.items, self.information = [], []
        self.same = self.lock["commit"] == self.accepted["commit"] and self.lock.get("wiki") == self.accepted.get("wiki")
        if self.same:
            self.drift = self.drifted()
            return
        self.drift = []
        self.firmware = openosc.root()
        head = git(self.firmware, "rev-parse", "HEAD").strip()
        if head != self.lock["commit"]:
            raise SystemExit(f"release: the firmware checkout {self.firmware} is at {head[:7]}, openosc.lock names "
                             f"{self.lock['ref']} ({self.lock['commit'][:7]}): move the checkout or unset OPENOSC_ROOT")
        openosc.have(self.firmware, self.lock["repository"], self.accepted["commit"])
        self.old, self.new = self.accepted["commit"], self.lock["commit"]
        self.record = load_record(self.lock["ref"])
        self.said, self.shown = quotes()
        self.said_in = {}  # section -> every text it quotes, in lower case
        for text, where in self.said.items():
            for section in where:
                self.said_in.setdefault(section, set()).add(text.lower())
        self.cited, self.cited_pages = {}, {}
        for path in sections():
            paths, pages = citations((REPO / path).read_text())
            for name in paths:
                self.cited.setdefault(name, []).append(str(path))
            for page in pages:
                self.cited_pages.setdefault(page, []).append(str(path))
        self.releases()
        self.texts()
        self.sources()
        self.wiki()
        self.languages()
        self.files()
        for board in boards():
            self.board(board)

    def drifted(self):
        """The release is the accepted one, but a patch of patches/ or a tool can still change what the build
        draws: the pictures whose pixels are not the accepted ones, and the screens of the screen test the
        accepted file does not know. Someone looks at each (its alt text, its caption, the text around it);
        `--accept` then records them. Nothing here is closed by a record line: the record is the release's."""
        found = []
        for board in boards():
            out = REPO / "build" / board
            if not (out / "shots/shots.json").exists():
                continue  # not built here: nothing to compare
            accepted = self.accepted.get("pictures", {}).get(board, {})
            for name, entry in sorted(json.loads((out / "shots/shots.json").read_text()).items()):
                if name not in accepted:
                    found.append((board, name, "a new picture"))
                elif accepted[name] != entry.get("pixels"):
                    found.append((board, name, "the picture changed"))
            known = self.accepted.get("screens", {}).get(board)
            for name in sorted(screens(board) - set(known or screens(board))):
                found.append((board, f"screens/{name}", "a new screen of the screen test"))
        return found

    def add(self, kind, key, what, *, evidence=None, where=(), detail="", answer=None):
        """An item is closed by evidence or, for the kinds of RECORD, by a line of the record
        (`answer`: the key of that line when it is not the item's own)."""
        line = verdict(self.record, kind, answer or key) if kind in RECORD else None
        self.items.append({"kind": kind, "key": key, "what": what, "where": sorted(set(where)), "detail": detail,
                           "evidence": evidence, "verdict": line, "open": not (evidence or line),
                           "answer": answer or key})

    def releases(self):
        first, last = openosc.numbers(self.accepted["ref"]), openosc.numbers(self.lock["ref"])
        between = [tag for tag in openosc.tags() if first < openosc.numbers(tag) <= last]
        self.notes = notes(between)
        for tag in between:
            self.add("release", tag, f"release {tag}", detail=self.notes[tag])

    def texts(self):
        show = lambda commit, path: git(self.firmware, "show", f"{commit}:{path}")  # noqa: E731
        old = inventory.texts(json.loads(show(self.old, "locales/en.json"))["strings"])
        new = inventory.texts(json.loads(show(self.new, "locales/en.json"))["strings"])
        added = [key for key in new if key not in old]
        # Where the firmware uses each new text: TextId::<KeyInCamelCase> in its source.
        names = {"".join(part.capitalize() for part in key.replace(".", "_").split("_")): key for key in added}
        used = {}
        if names:
            listing = git(self.firmware, "grep", "-o", "-w", "-E", f"TextId::({'|'.join(names)})", self.new, "--",
                          "src", "include", ":!include/openosc/i18n", check=False)
            for line in listing.splitlines():
                _, path, name = line.split(":", 2)
                used.setdefault(names[name.split("::")[1]], set()).add(path)
        for key in added:
            # A short single word ("Good", "Both") is quoted somewhere for another reason: only a longer
            # text counts as dealt with because the manual quotes it.
            # A message of several lines is quoted a line at a time: a quoted line of it counts.
            distinct = [part for variant in new[key]["variants"] for part in {variant, *variant.split("\n")}
                        if " " in part.strip() or len(part) >= 10]
            quoted = sorted({section for variant in distinct for section in self.said.get(variant, [])})
            note = f" ({new[key]['note']})" if new[key]["note"] else ""
            self.add("text", key, f"new text “{new[key]['text']}”{note}", where=used.get(key, ()),
                     evidence=f"quoted in {', '.join(quoted)}" if quoted else None)
        # Recovery draws its own texts; they are literals of its source, not catalogue entries. A new
        # one that reads like a message on its screen (capitals, at least two words) is a new text too.
        recovery = ("src/recovery", "include/openosc/recovery")
        for text in sorted(literals(self.firmware, self.new, *recovery) - literals(self.firmware, self.old, *recovery)):
            if re.fullmatch(r"[A-Z0-9][A-Z0-9 .,/?!:'()&+%-]{5,}", text) and " " in text:
                where = self.said.get(text, ())
                self.add("text", f"recovery: {text}", f"new text of Recovery “{text}”",
                         evidence=f"quoted in {', '.join(sorted(set(where)))}" if where else None)
        # A text the manual quotes that the firmware had and no longer has, catalogue or source literal.
        had = {variant for entry in old.values() for variant in entry["variants"]} | literals(self.firmware, self.old)
        has = {variant for entry in new.values() for variant in entry["variants"]} | literals(self.firmware, self.new)
        # A text that gained a second line is still there: the manual's quote of its first line holds.
        has |= {line for text in list(has) if "\n" in text for line in text.split("\n") if line.strip()}
        for text, where in sorted(self.said.items()):
            if text in had and text not in has:
                self.add("quote", text, f"the manual quotes “{text}”, which the firmware no longer has", where=where)
        for key in old:
            if key not in new:
                self.information.append(f"text removed: {key} = “{old[key]['text']}”")
            elif old[key]["variants"] != new[key]["variants"]:
                self.information.append(f"text reworded: {key}: “{old[key]['text']}” is now “{new[key]['text']}”")

    def sources(self):
        before, after = tree(self.firmware, self.old), tree(self.firmware, self.new)
        changed = [path for path in sorted(self.cited)
                   if path != "locales/en.json" and path in before and before[path] != after.get(path)]
        lines = {}
        if changed:
            for line in git(self.firmware, "diff", "--numstat", self.old, self.new, "--", *changed).splitlines():
                plus, minus, path = line.split("\t")
                lines[path] = f"+{plus} −{minus} lines"
        for path in changed:
            what = f"cited source changed ({lines.get(path, 'changed')})" if path in after else "cited source is gone"
            self.add("source", path, what, where=self.cited[path],
                     detail=f"git -C {self.firmware} diff {self.accepted['ref']} {self.lock['ref']} -- {path}")
        # A citation that points at nothing is for tools/check.py to refuse; it is listed here as well.
        for path in sorted(self.cited):
            if path not in after and path not in before:
                self.information.append(f"cited path that is in neither release: {path} ({', '.join(self.cited[path])})")

    def wiki(self):
        old, new = self.accepted.get("wiki"), self.lock.get("wiki")
        if not old or not new or old == new:
            return
        repo = openosc.wiki()
        before, after = tree(repo, old), tree(repo, new)
        for page in sorted({path[:-3] for path in after if path.endswith(".md") and before.get(path) != after[path]}):
            where = self.cited_pages.get(page, ())
            detail = f"git -C {repo} diff {old[:7]} {new[:7]} -- {page}.md"
            if f"{page}.md" not in before:
                self.add("wiki", page, "new wiki page", where=where, detail=detail)
            elif where:
                self.add("wiki", page, "cited wiki page changed", where=where, detail=detail)
            else:
                self.information.append(f"wiki page changed that no section cites: {page}")

    def languages(self):
        show = lambda commit: lambda path: git(self.firmware, "show", f"{commit}:{path}")  # noqa: E731
        old = {entry["code"]: entry for entry in inventory.languages(show(self.old))}
        new = {entry["code"]: entry for entry in inventory.languages(show(self.new))}
        for code in new.keys() - old.keys():
            self.add("language", code, f"new language: {new[code]['english']} ({new[code]['name']})")
        for code in old.keys() - new.keys():
            self.add("language", code, f"language removed: {old[code]['english']} ({old[code]['name']})")

    def files(self):
        def names(entry):
            version = entry["ref"].lstrip("v")
            return {name.replace(f"v{version}", "{version}").replace(version, "{version}") for name in entry.get("files") or []}
        old, new = names(self.accepted), names(self.lock)
        if not old or not new:
            return
        for name in sorted(new - old):
            self.add("file", name, "new file in the release")
        for name in sorted(old - new):
            self.add("file", name, "file no longer in the release")

    def board(self, board):
        out = REPO / "build" / board
        version = openosc.version()
        try:
            worklist = json.loads((out / "worklist.json").read_text())
            pictures = json.loads((out / "shots/shots.json").read_text())
        except FileNotFoundError:
            worklist = {"version": None}
        inventory_file = out / "inventory.json"
        fresh = inventory_file.exists() and "rows" in json.loads(inventory_file.read_text())
        if worklist["version"] != version or not fresh or not all("pixels" in entry for entry in pictures.values()):
            self.items.append({"kind": "build", "key": board, "what": f"{board} is not built for {version}", "where": [],
                               "detail": f"python3 tools/build.py --board {board}", "evidence": None, "verdict": None,
                               "open": True})
            return
        self.rows(board, json.loads((out / "inventory.json").read_text()))
        for entry in worklist.get("broken", []):
            self.add("section", f"{board}: {entry['file']}", f"does not build: {entry['error']}")
        for entry in worklist["missing"]:
            if entry.get("feature"):
                self.add("section", f"{board}: {entry['file']}", f"no section for {' › '.join(entry['feature']['path'])}")
        for entry in worklist["stale"]:
            self.add("section", f"{board}: {entry['file']}",
                     f"the firmware changed {' › '.join(entry['feature']['path'])} since the section was written")
        # A screen the screen test did not have before is closed by a picture of shots.yml that shows it.
        catalog = yaml.safe_load((REPO / "shots.yml").read_text())["shots"]
        used = {shot["screen"]: name for name, shot in catalog.items() if shot.get("tool") == "screens"}
        known = self.accepted.get("screens", {}).get(board)
        for name in sorted(screens(board) - set(known or screens(board))):
            self.add("screen", f"{board}/{name}", "new screen in the firmware's screen test", answer=name,
                     evidence=f"shots.yml: {used[name]}" if name in used else None,
                     detail=f"build/{board}/screens/{name}.png")
        accepted = self.accepted.get("pictures", {}).get(board, {})
        for name, entry in sorted(pictures.items()):
            if name in accepted and accepted[name] != entry["pixels"]:
                # One line under the picture's id answers for every board; `board/id` answers for one.
                own = f"{board}/{name}"
                self.add("picture", own, "the picture changed", where=self.shown.get(name, ()),
                         detail=f"build/{board}/shots/{name}.png",
                         answer=own if verdict(self.record, "picture", own) else name)

    def rows(self, board, found):
        """Rows of the panels against the accepted release's. One record line under the row's id answers
        for every board. A new Settings row is not listed here: it is a `section` item already."""
        for name in found.get("unwalked", []):
            if not any(item["kind"] == "panel" and item["key"] == name for item in self.items):
                self.add("panel", name, "a panel class of the firmware that tools/inventory/panels_dump.cpp does not "
                         "open: add it there, or to NOT_PANELS in tools/inventory.py with the reason")
        before = self.accepted.get("rows", {}).get(board)
        if before is None:
            return
        after = found["rows"]
        place = lambda row: f"{row['title']} › {row['label']}"  # noqa: E731
        for ident, row in after.items():
            where = self.said.get(row["label"], ())
            # Dealt with when one section quotes the row's label and the title of its panel: "Enabled"
            # alone is on many panels.
            both = sorted(section for section in set(where) if row["title"].lower() in self.said_in.get(section, ()))
            quoted = f"{', '.join(both)} quotes “{row['label']}” and “{row['title']}”" if both else None
            if ident not in before:
                if not ident.startswith("settings/"):
                    listed = row["options"][:8] + ([f"and {len(row['options']) - 8} more"] if len(row["options"]) > 8 else [])
                    offers = f": {' | '.join(listed)}" if listed else ""
                    only = f" (with {', '.join(row['variants'])})" if row["variants"] else ""
                    self.add("row", f"{board}: {ident}", f"new row {place(row)}, a {row['kind']}{offers}{only}",
                             evidence=quoted, where=where, answer=ident)
                continue
            was, changes = before[ident], []
            for fact in ROW_FACTS:
                old, new = was.get(fact) or "", row.get(fact) or ""
                if old == new:
                    continue
                if isinstance(new, list) or isinstance(old, list):
                    gained = [item for item in new if item not in old]
                    lost = [item for item in old if item not in new]
                    changes += [f"{fact} gained {', '.join(gained)}"] if gained else []
                    changes += [f"{fact} lost {', '.join(lost)}"] if lost else []
                    changes += [f"{fact} in another order"] if not gained and not lost else []
                else:
                    changes.append(f"{fact} was “{old}”, is “{new}”")
            if changes:
                self.add("row", f"{board}: {ident}", f"{place(row)}: {'; '.join(changes)}", where=where, answer=ident)
        for ident, row in before.items():
            if ident not in after:
                self.add("row", f"{board}: {ident}", f"row removed: {place(row)}", answer=ident,
                         where=self.said.get(row["label"], ()))

    # ---- output ---------------------------------------------------------------------------------
    def open_items(self):
        return [item for item in self.items if item["open"]]

    def summary(self):
        if self.same and self.drift:
            return (f"release: the manual is accepted for {self.lock['ref']}, but {len(self.drift)} picture(s) or screen(s) "
                    "are not the accepted ones (a patch or a tool changed them): look at each, then --accept")
        if self.same:
            return f"release: the manual is accepted for {self.lock['ref']}"
        return (f"release: {self.accepted['ref']} to {self.lock['ref']}: {len(self.items)} item(s), "
                f"{len(self.open_items())} open (build/release/delta.md)")

    def write(self):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "delta.json").write_text(json.dumps(
            {"from": self.accepted["ref"], "to": self.lock["ref"], "items": self.items, "information": self.information},
            indent=1, ensure_ascii=False) + "\n")
        kinds = ["build", "release", "section", "row", "panel", "text", "quote", "picture", "screen", "source", "wiki",
                 "language", "file"]
        titles = {"build": "Boards to build first", "release": "Releases in between", "section": "Settings rows",
                  "row": "Rows of the panels", "panel": "Panels the inventory does not open",
                  "text": "Texts the firmware gained", "quote": "Texts the manual quotes that are gone",
                  "picture": "Pictures that changed", "screen": "New screens of the firmware's screen test",
                  "source": "Cited firmware files that changed",
                  "wiki": "Wiki pages", "language": "Languages", "file": "Files of the release"}
        lines = [f"# From OpenOSC {self.accepted['ref']} to {self.lock['ref']}: what changes for the manual", "",
                 "Written by tools/release.py. An item is closed by evidence the tool can see, or by a line in "
                 f"`reviews/{self.lock['ref']}.yml` from someone who looked.", "",
                 "| Kind | Items | Open |", "| --- | --- | --- |"]
        for kind in kinds:
            mine = [item for item in self.items if item["kind"] == kind]
            if mine:
                lines.append(f"| {titles[kind]} | {len(mine)} | {sum(item['open'] for item in mine)} |")
        for kind in kinds:
            mine = [item for item in self.items if item["kind"] == kind]
            if not mine:
                continue
            lines += ["", f"## {titles[kind]}", ""]
            for item in mine:
                state = "OPEN" if item["open"] else "closed"
                lines.append(f"- **{state}** `{item['key']}`: {item['what']}")
                if item["evidence"]:
                    lines.append(f"  - evidence: {item['evidence']}")
                if item["verdict"]:
                    lines.append(f"  - record: {item['verdict']}")
                if item["where"]:
                    label = "used by the firmware in" if kind == "text" else "sections"
                    lines.append(f"  - {label}: {', '.join(item['where'])}")
                if item["detail"] and kind != "release":
                    lines.append(f"  - `{item['detail']}`")
                if kind == "release" and item["detail"]:
                    lines += ["", *("  > " + line for line in item["detail"].splitlines()), ""]
        if self.information:
            lines += ["", "## For information", "", *(f"- {line}" for line in self.information)]
        (OUT / "delta.md").write_text("\n".join(lines) + "\n")
        # The same without the release notes and the details: short enough for the text of an issue.
        short = lines[:lines.index("## " + titles[next(kind for kind in kinds if any(i["kind"] == kind for i in self.items))]) - 1]
        for kind in kinds:
            mine = [item for item in self.items if item["kind"] == kind and item["open"]]
            if mine:
                short += ["", f"**{titles[kind]}, open:**", ""]
                short += [f"- `{item['key']}`: {item['what']}" for item in mine]
        (OUT / "summary.md").write_text("\n".join(short) + "\n")

    def write_record(self):
        """Add an empty line to the record for every open item a person has to close."""
        ref = self.lock["ref"]
        record = load_record(ref)
        added = 0
        for item in self.open_items():
            if item["kind"] in RECORD and item["answer"] not in record[RECORD[item["kind"]]]:
                record[RECORD[item["kind"]]][item["answer"]] = ""
                added += 1
        path = record_path(ref)
        path.parent.mkdir(exist_ok=True)
        head = (f"# The review record of moving the manual from OpenOSC {self.accepted['ref']} to {ref}.\n"
                "# One line per item from someone who looked: what the manual did about it, or why nothing was\n"
                "# needed. An empty line is an open item. tools/release.py lists the items (build/release/delta.md);\n"
                "# a picture may be answered once for every board (its id alone) or per board (board/id).\n")
        body = yaml.safe_dump({"from": self.accepted["ref"], "to": ref, **record}, sort_keys=False, allow_unicode=True,
                              width=110, default_flow_style=False)
        path.write_text(head + body)
        return added

    def accept(self):
        pictures, rows = {}, {}
        for board in boards():
            shots = json.loads((REPO / "build" / board / "shots/shots.json").read_text())
            pictures[board] = {name: entry["pixels"] for name, entry in sorted(shots.items())}
            found = json.loads((REPO / "build" / board / "inventory.json").read_text())["rows"]
            rows[board] = {ident: {fact: row[fact] for fact in ROW_FACTS if row.get(fact)} for ident, row in found.items()}
        entry = {"ref": self.lock["ref"], "commit": self.lock["commit"], "wiki": self.lock.get("wiki"),
                 "files": self.lock.get("files"), "pictures": pictures,
                 "screens": {board: sorted(screens(board)) for board in boards()}, "rows": rows}
        openosc.ACCEPTED.write_text(json.dumps(entry, indent=1) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--record", action="store_true", help="add the open items to reviews/<tag>.yml")
    parser.add_argument("--strict", action="store_true", help="exit status 1 while an item is open")
    parser.add_argument("--accept", action="store_true", help="make the pinned release the accepted one")
    arguments = parser.parse_args()
    delta = Delta()
    if delta.same:
        print(delta.summary())
        for board, name, what in delta.drift:
            print(f"  {board}: {name}: {what}")
        if arguments.accept and delta.drift:
            delta.accept()
            print("release: the pictures and screens as built are now the accepted ones (openosc.accepted.json)")
            return 0
        return 1 if arguments.strict and delta.drift else 0
    if arguments.record:
        print(f"release: {delta.write_record()} line(s) added to {record_path(delta.lock['ref']).relative_to(REPO)}")
        delta = Delta()
    delta.write()
    print(delta.summary())
    kinds = {}
    for item in delta.open_items():
        kinds[item["kind"]] = kinds.get(item["kind"], 0) + 1
    if kinds:
        print("  open: " + ", ".join(f"{count} {kind}" for kind, count in kinds.items()))
    if arguments.accept:
        if delta.open_items():
            raise SystemExit("release: not accepted: close the open items first")
        delta.accept()
        print(f"release: {delta.lock['ref']} is now the accepted release (openosc.accepted.json)")
        return 0
    return 1 if arguments.strict and delta.open_items() else 0


if __name__ == "__main__":
    sys.exit(main())
