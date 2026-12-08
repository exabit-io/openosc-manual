#!/usr/bin/env python3
"""The edition of the manual that this tree builds, and what publishing it needs.

  python3 tools/edition.py                    # the edition: 0.23.19-1 (OpenOSC 0.23.19, the manual's revision 1)
  python3 tools/edition.py --check-tag v0.23.19-1   # is this the tag of the edition this tree builds?
  python3 tools/edition.py --collect dist     # copy the built PDFs and the sketches there, with SHA256SUMS and NOTES.md
  python3 tools/edition.py --title            # the title of the release
  python3 tools/edition.py --prerelease       # exit status 0 when the firmware release is a pre-release

editions.yml lists the editions, newest first, numbered like Debian packages: the OpenOSC release, a hyphen,
the manual's own revision. The edition a tree builds is the newest entry for the OpenOSC release in
openosc.lock. A tree pinned to a release that has no entry yet builds an unpublished <release>-1.
"""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openosc  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
EDITIONS = REPO / "editions.yml"
VERSION = re.compile(r"(\d+\.\d+\.\d+)-([1-9]\d*)")
SKETCHES = "OpenOSC-Manual-Sketches.zip"


def editions():
    entries = yaml.safe_load(EDITIONS.read_text()) or []
    seen = set()
    for entry in entries:
        if not VERSION.fullmatch(str(entry.get("version", ""))):
            raise SystemExit(f"edition: editions.yml: {entry.get('version')!r} is not <OpenOSC release>-<revision>, like 0.23.19-1")
        if entry["version"] in seen:
            raise SystemExit(f"edition: editions.yml lists {entry['version']} twice")
        seen.add(entry["version"])
    return entries


def current():
    """The edition this tree builds: {"version", "upstream", "revision", "date", "changes", "listed"}."""
    upstream = openosc.lock()["ref"].lstrip("v")
    for entry in editions():
        release, revision = VERSION.fullmatch(entry["version"]).groups()
        if release == upstream:  # the newest one for this OpenOSC release
            return {"version": entry["version"], "upstream": upstream, "revision": int(revision),
                    "date": entry.get("date"), "changes": [str(change) for change in entry.get("changes") or []], "listed": True}
    return {"version": f"{upstream}-1", "upstream": upstream, "revision": 1, "date": None, "changes": [], "listed": False}


def tag(edition):
    return f"v{edition['version']}"


def title(edition):
    return f"OpenOSC user manual {edition['version']}"


def check_tag(name):
    edition = current()
    if not edition["listed"]:
        raise SystemExit(f"edition: editions.yml has no entry for OpenOSC {edition['upstream']}: add {edition['version']} with its changes")
    if name != tag(edition):
        raise SystemExit(f"edition: the tag {name} is not the edition this tree builds ({tag(edition)}): editions.yml's "
                         f"newest entry for OpenOSC {edition['upstream']} is {edition['version']}")
    if not edition["date"]:
        raise SystemExit(f"edition: {edition['version']} has no date in editions.yml: set the day it is published, commit, then tag")
    if not edition["changes"]:
        raise SystemExit(f"edition: {edition['version']} has no changes in editions.yml: say what is new for a reader")


def collect(target):
    """The files of the edition in one folder: every board's PDFs, the sketches once, SHA256SUMS, and NOTES.md
    (the text of the release; not one of its files)."""
    edition = current()
    target.mkdir(parents=True, exist_ok=True)
    files, sketches = [], None
    for board in sorted(path.stem for path in (REPO / "boards").glob("*.yml")):
        built = sorted((REPO / "build" / board).glob(f"OpenOSC-Manual-*-v{edition['version']}-*.pdf"))
        if len(built) < 2:
            raise SystemExit(f"edition: build/{board} has no A4 and Letter PDF of {edition['version']}: "
                             "python3 tools/build.py --all --release")
        files += built
        archive = REPO / "build" / board / SKETCHES
        if sketches is not None and archive.read_bytes() != sketches.read_bytes():
            raise SystemExit(f"edition: {SKETCHES} differs between the boards: it is published once")
        sketches = archive
    files.append(sketches)
    for path in files:
        shutil.copyfile(path, target / path.name)
    names = sorted(path.name for path in files)
    sums = "".join(f"{hashlib.sha256((target / name).read_bytes()).hexdigest()}  {name}\n" for name in names)
    (target / "SHA256SUMS").write_text(sums)
    firmware = openosc.lock()
    lines = [f"The manual for OpenOSC {edition['upstream']}"
             + (", which its author published as a pre-release of the firmware" if firmware.get("prerelease") else "")
             + f", revision {edition['revision']}.", "", "## What is new", ""]
    lines += [f"- {change}" for change in edition["changes"]]
    labels = {}
    for path in (REPO / "boards").glob("*.yml"):
        board = yaml.safe_load(path.read_text())
        labels[board["name"]] = board["label"]
    lines += ["", "## Files", "", "| File | What it is |", "| --- | --- |"]
    for name in names:
        what = ("The sketches of the practice part, as files" if name == SKETCHES else
                f"The manual for the {labels[re.search(r'Manual-(.+?)-v', name).group(1)]}, "
                + ("A4" if name.endswith("-A4.pdf") else "US Letter") + " pages")
        lines.append(f"| `{name}` | {what} |")
    lines += ["| `SHA256SUMS` | The SHA-256 of each file: `sha256sum -c SHA256SUMS` |", "",
              "The manual is not the manufacturer's and comes without warranty: read its second page first."]
    (target / "NOTES.md").write_text("\n".join(lines) + "\n")
    return names + ["SHA256SUMS"]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check-tag", metavar="TAG")
    parser.add_argument("--collect", metavar="FOLDER", type=Path)
    parser.add_argument("--title", action="store_true")
    parser.add_argument("--prerelease", action="store_true")
    arguments = parser.parse_args()
    edition = current()
    if arguments.check_tag:
        check_tag(arguments.check_tag)
        print(f"edition: {arguments.check_tag} is the edition this tree builds")
    elif arguments.collect:
        for name in collect(arguments.collect):
            print(name)
    elif arguments.title:
        print(title(edition))
    elif arguments.prerelease:
        return 0 if openosc.lock().get("prerelease") else 1
    else:
        print(edition["version"] + ("" if edition["listed"] else "  (not in editions.yml yet)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
