#!/usr/bin/env python3
"""The feature inventory: what this firmware checkout offers on one board, read from the firmware itself.

Small host programs (tools/inventory/*.cpp) are compiled against the firmware's own tables for the
board and print what they find. The manual's derived chapters are generated from the result, so a row
that the firmware gains appears in the manual as a new, unwritten section without anyone listing it.

  python3 tools/inventory.py --board zt706s            # write build/zt706s/inventory.json
  python3 tools/inventory.py --board zt706s --print    # and show it as a tree
  python3 tools/inventory.py --compare zt703s zt706s   # features only one of two boards has

Each feature has
  id           stable and readable: settings/display/brightness (from the firmware's own enumerator names)
  label        what the instrument shows, in English
  path         the labels that lead to it: ["Settings", "Display", "Brightness"]
  kind         page (opens more rows), information (a read-only page) or row
  fingerprint  changes when the label, the place or the action behind the row changes: a section that
               records the fingerprint it was written for is stale when the two differ

The inventory also holds every text the firmware can show (locales/en.json: key and English wording) and
the languages it speaks (locales/languages.json), in the firmware's order. A new label is a new feature
somewhere, whatever menu or panel it is on: tools/release.py compares the texts of two releases and wants
each new one quoted in the manual or accounted for.

Rows with their place: the Settings menu. The instrument panels (Channel, Acquisition, Measurements, DMM,
Bode) are not walked yet; their labels are in the texts.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openosc  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MANUAL = REPO
# The Settings menu as the instrument builds it: __arm__ keeps the rows a host build leaves out
# (Wireless Module), and the board define selects the pages its capabilities give it.
SETTINGS_SOURCES = [str(REPO / "tools/inventory/settings_dump.cpp"), "src/ui/settings/menu.cpp", "src/ui/settings/catalog.cpp",
                    "src/i18n/text.cpp", "src/i18n/utf8.cpp", "src/i18n/catalog.cpp"]


def enumerators(header, name):
    """The names of `enum class <name>` in declaration order (none of them has an explicit value)."""
    text = (openosc.root() / header).read_text()
    match = re.search(r"enum class %s\b[^{]*\{(.*?)\};" % name, text, re.S)
    if not match:
        raise SystemExit(f"inventory: enum class {name} not found in {header}")
    body = re.sub(r"//[^\n]*", "", match.group(1))
    names = [part.strip() for part in body.split(",") if part.strip()]
    if any("=" in part for part in names):
        raise SystemExit(f"inventory: {name} in {header} has explicit values; map them here")
    return names


def snake(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower()


def slug(text_id):
    """A TextId name as a readable id part: SettingsTopBarCounter -> top-bar-counter."""
    return snake(re.sub(r"^(Settings|Page)", "", text_id) or text_id).replace("_", "-")


def texts(strings=None):
    """{key: {"text": the full English wording, "variants": every wording (full, short, compact), "note": ...}}
    of locales/en.json, or of the `strings` of another release's file."""
    if strings is None:
        strings = json.loads((openosc.root() / "locales/en.json").read_text())["strings"]
    found = {}

    def walk(node, prefix):
        for key, value in node.items():
            if isinstance(value, str):
                found[prefix + key] = {"text": value, "variants": [value], "note": ""}
            elif isinstance(value, dict) and "full" in value:
                variants = [value[name] for name in ("full", "short", "compact") if name in value]
                found[prefix + key] = {"text": value["full"], "variants": variants, "note": value.get("note", "")}
            elif isinstance(value, dict):
                walk(value, f"{prefix}{key}.")  # a group of texts
    walk(strings, "")
    return found


def languages(read=None):
    """The languages of the firmware in its own order: code, the language's own name, its English name.
    `read(path)` returns a file of another release; by default the checkout's files are read."""
    read = read or (lambda path: (openosc.root() / path).read_text())
    found = []
    for entry in json.loads(read("locales/languages.json"))["languages"]:
        language = json.loads(read(f"locales/{entry['code']}.json"))["language"]
        found.append({"code": entry["code"], "name": language["name"], "english": language["english"]})
    return found


def dump_settings(model, out):
    binary = out / "settings_dump"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["g++", "-std=c++17", "-O1", f"-DOPENOSC_BOARD={model}", "-D__arm__", "-Iinclude",
                    *SETTINGS_SOURCES, "-o", str(binary)], cwd=openosc.root(), check=True)
    return json.loads(subprocess.run([str(binary)], check=True, capture_output=True, text=True).stdout)


def settings_features(tree):
    text_ids = enumerators("include/openosc/i18n/text_id.hpp", "TextId")
    actions = enumerators("include/openosc/ui/settings/menu.hpp", "SettingsAction")
    features = []

    def add(kind, ident, label, path, action, extra=""):
        fingerprint = hashlib.sha256("\0".join([kind, ident, label, "/".join(path), action, extra]).encode()).hexdigest()[:16]
        features.append({"id": ident, "label": label, "path": path, "kind": kind, "action": action,
                         "fingerprint": fingerprint})

    def page(node, ident, path):
        for row in node["rows"]:
            action = actions[row["action"]]
            if action in ("Back", "Close"):
                continue
            name = text_ids[row["name_id"]]
            child_id, child_path = f"{ident}/{slug(name)}", [*path, row["name"]]
            if "child" in row:
                kind = "information" if row["child"]["information"] else "page"
                add(kind, child_id, row["name"], child_path, action, extra=str(len(row["child"]["rows"])))
                page(row["child"], child_id, child_path)
            else:
                add("row", child_id, row["name"], child_path, action)

    page(tree, "settings", ["Settings"])
    duplicates = {f["id"] for f in features if sum(1 for g in features if g["id"] == f["id"]) > 1}
    if duplicates:
        raise SystemExit(f"inventory: ids are not unique: {sorted(duplicates)}")
    return features


def build(board):
    """Write build/<board>/inventory.json and return the inventory."""
    facts = yaml.safe_load((MANUAL / "boards" / f"{board}.yml").read_text())
    out = REPO / "build" / board
    features = settings_features(dump_settings(str(facts["openosc_board"]), out / "inventory"))
    inventory = {"board": board, "version": openosc.version(), "features": features, "languages": languages(),
                 "texts": {key: entry["text"] for key, entry in texts().items()}}
    (out / "inventory.json").write_text(json.dumps(inventory, indent=1) + "\n")
    return inventory


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--board")
    group.add_argument("--compare", nargs=2, metavar="BOARD")
    parser.add_argument("--print", action="store_true", help="show the inventory as a tree")
    args = parser.parse_args()
    if args.compare:
        first, second = (build(board) for board in args.compare)
        ids = [{f["id"]: f for f in inventory["features"]} for inventory in (first, second)]
        for name, mine, other in ((args.compare[0], ids[0], ids[1]), (args.compare[1], ids[1], ids[0])):
            only = [feature for ident, feature in mine.items() if ident not in other]
            print(f"only on {name}: {len(only)}")
            for feature in only:
                print(f"  {feature['id']}  ({' > '.join(feature['path'])})")
        return
    inventory = build(args.board)
    kinds = {kind: sum(1 for f in inventory["features"] if f["kind"] == kind) for kind in ("page", "information", "row")}
    print(f"inventory: {args.board}: {len(inventory['features'])} features "
          f"({kinds['page']} pages, {kinds['information']} information pages, {kinds['row']} rows)")
    if args.print:
        for feature in inventory["features"]:
            indent = "  " * (len(feature["path"]) - 2)
            print(f"  {indent}{feature['label']}" + ("" if feature["kind"] == "row" else f"  [{feature['kind']}]"))


if __name__ == "__main__":
    main()
