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

Every panel of the instrument is read as well (tools/inventory/panels_dump.cpp, through the firmware's own
ui::PropertyList): the multimeter's MEASUREMENT menu and its pages, the oscilloscope's ANALYZE, Channel,
Acquisition, Trigger, Measurements, Display, Colors and Decoder panels, the generator's two panels and
the Settings pages, each row with its kind, its choices and, for a setting, its default.

  panels   the panels as the firmware builds them, a panel with variants once per variant (the trigger
           types, the decoder's protocols, the generator's shapes)
  pages    the menus as the keys show them, one page at a time: the rows of a page in their order, and for
           a row that opens a page the id of that page (`opens`) or what it opens instead (`elsewhere`).
           A page of a panel has the panel's id, or <panel>/<the row that opens it>. With `when`, the page as
           it is after a choice that gives it other rows
  rows     one entry per row: id, label, panel, kind, choices, the variants it appears in, and a
           fingerprint that changes when any of those does. `shown` says where the row is on the instrument:
           page, place in it, variant. A row of a panel that has pages and no `shown` is in no menu
  menu_paths  every path of labels from the name of a menu (MENU_ROOTS) to a row of its pages
  unwalked panel classes of the firmware that panels_dump.cpp does not open yet
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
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


# Panel classes of the firmware that panels_dump.cpp leaves out on purpose, and why.
NOT_PANELS = {
    "ScopeEditor": "the common base of the Channel and Acquisition panels",
    "MappedList": "the common base of the menus that show another panel's rows in pages (Analyze, Channel, the meter's)",
    "ZeroProgress": "the progress page of a zero calibration: nothing to set",
    "GainProgress": "the progress page of a gain calibration: nothing to set",
    "GainMatchProgress": "the progress page of the channel match: nothing to set",
    "Confirmation": "the question an action asks before it runs",
    "ArrangementProperties": "Layout: one row per place on the screen, each a choice among the same blocks",
    "ThemeList": "Theme (v0.24.4): Built-in, one row per theme file found in /openosc/UI, and Reload: a list of files, not fixed rows",
}


# The menus that a key opens, by the name the manual gives each in menu("Analyze", ...), and their first page.
MENU_ROOTS = {
    "Analyze": "scope/analyze",
    "Channel": "scope/channel",
    "Trigger": "scope/trigger",
    "Measurement": "meter/measurement",
    "Wave": "generator/wave",
    "Params": "generator/parameters",
}
# Rows of Settings that open a page of another menu (src/application/settings/actions.cpp): the page, or None when
# the build cannot read it (panels_elsewhere in manual.yml).
SETTINGS_OPENS = {
    "ScopeLayout": None,
    "ScopeColors": "scope/colors",
    "MeterAppearance": "meter/measurement/appearance",
    "GeneratorLayout": None,
    "Companion": None,
    "MeterFunctionKeys": "meter/measurement/meter-function-keys",
}


def dump_panels(model, out, dumper=None):
    """Compile panels_dump.cpp for a board and run it. The panels need most of the firmware's user interface,
    so it is linked with the objects of the firmware's own screen test (scripts/test_ui_screens.py), built
    with that script's flags and its cache: after tools/shots.py has run, only the dumper is compiled.

    The objects are compiled with exactly the screen test's command. Its cache rebuilds an object whenever the
    command differs, so a command of our own made every checker run and every build recompile the whole user
    interface in turn, and two of them at once in one checkout overwrote each other's objects in mid link."""
    root = openosc.root()
    sys.path.insert(0, str(root / "scripts"))
    import cmsis_dsp  # noqa: E402  (the firmware's own build lists)
    import test_ui_screens as screens  # noqa: E402
    import ui_sources  # noqa: E402
    build = screens.BUILD if model == "703" else screens.BUILD.with_name(f"{screens.BUILD.name}-{model}")
    cc, cxx = ["gcc", "-std=c99", *screens.flags(model)], ["g++", "-std=c++17", *screens.flags(model)]
    test_cxx = ["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", *screens.flags(model)]  # main() of the screen test
    c_sources = ui_sources.lvgl(root) + list(cmsis_dsp.SOURCES)
    cpp_sources = ui_sources.ui(root) + ui_sources.COMMON + ui_sources.RESULTS + screens.BOARDS[model]
    with ThreadPoolExecutor(int(os.environ.get("EMULATOR_JOBS", "0")) or None) as pool:
        objects = list(pool.map(lambda source: screens.compile_one(build, cc, source), c_sources))
        objects += list(pool.map(lambda source: screens.compile_one(build, test_cxx, source), cpp_sources))
    binary = out / "panels_dump"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run([*cxx, str(dumper or REPO / "tools/inventory/panels_dump.cpp"), *map(str, objects), "-lm", "-o", str(binary)],
                   cwd=root, check=True)
    listing = subprocess.run([str(binary)], check=True, capture_output=True, text=True,
                             env={**os.environ, "ASAN_OPTIONS": "detect_leaks=0"}).stdout
    dumped = json.loads(listing)
    return dumped["panels"], dumped.get("constants", {}), dumped.get("pages", [])


def unwalked():
    """Panel classes of the firmware that panels_dump.cpp does not name: a panel a release added."""
    dumper = (REPO / "tools/inventory/panels_dump.cpp").read_text()
    found = set()
    for header in (openosc.root() / "include/openosc/ui").rglob("*.hpp"):
        found |= set(re.findall(r"class\s+(\w+)\s+(?:final\s+)?:\s*public\s+(?:PropertyList|ScopeEditor|MappedList)\b", header.read_text()))
    return sorted(name for name in found if name not in NOT_PANELS and not re.search(rf"\b{name}\b", dumper))


def private_panels():
    """Panels whose rows nothing here can read: a list of rows that the firmware defines inside one source
    file (a class in an unnamed namespace), where panels_dump.cpp cannot name it. [{"class", "source"}]. The
    menu map has to say that they are missing from its trees (manual.yml, `panels_elsewhere`)."""
    found = []
    for source in sorted((openosc.root() / "src").rglob("*.cpp")):
        for name in re.findall(r"class\s+(\w+)\s+(?:final\s+)?:\s*public\s+(?:ui::)?PropertyList\b", source.read_text()):
            found.append({"class": name, "source": str(source.relative_to(openosc.root()))})
    return found


def settings_rows_per_page():
    """How many rows one page of a Settings list shows: the last number of the page that the firmware's Settings
    view builds (`const PropertyRows page{firstY, 24, 22, 4};`). A property panel has no such fixed number: it
    shows three, four or five rows, by the notice above them."""
    source = (openosc.root() / "src/ui/settings/view.cpp").read_text()
    found = re.search(r"PropertyRows\s+page\{[^{}]*,\s*(\d+|SettingsMenu::PageRows)\s*\}", source)
    if not found:
        raise SystemExit("inventory: src/ui/settings/view.cpp no longer builds its page as PropertyRows page{..., rows}: "
                         "read it and correct settings_rows_per_page()")
    if found.group(1).isdigit():
        return int(found.group(1))
    # Since v0.24 the number has a name, and the menu's own header gives it.
    header = (openosc.root() / "include/openosc/ui/settings/menu.hpp").read_text()
    named = re.findall(r"\bPageRows\s*=\s*(\d+)\s*[;,]", header)
    if len(named) != 1:
        raise SystemExit("inventory: include/openosc/ui/settings/menu.hpp does not give SettingsMenu::PageRows as one "
                         "number: read it and correct settings_rows_per_page()")
    return int(named[0])


def panel_rows(panels, features):
    """One entry per row of every panel. A Settings row takes the id of its feature; any other row is
    <panel id>/<its text id, or its label>."""
    text_ids = enumerators("include/openosc/i18n/text_id.hpp", "TextId")
    by_path = {tuple(feature["path"]): feature["id"] for feature in features}
    rows = {}
    for panel in panels:
        for index, row in enumerate(panel["rows"]):
            if panel["id"] == "settings":
                ident = by_path.get((*panel["variant"].split(" / "), row["name"]))
                if ident is None:
                    continue  # Back and Close
            else:
                name = slug(text_ids[row["name_id"]]) if row["name_id"] < len(text_ids) else \
                    re.sub(r"[^a-z0-9]+", "-", row["name"].lower()).strip("-")
                ident = f"panel/{panel['id']}/{name}"
            entry = rows.setdefault(ident, {"id": ident, "label": row["name"], "panel": panel["id"], "title": panel["title"],
                                            "kind": row["kind"], "options": [], "variants": []})
            entry["options"] += [option for option in row.get("options", []) if option not in entry["options"]]
            # Where the row stands in its list, once per variant of the panel: how many rows are above it, and
            # the name of the one just above (row_number() and row_after() in the templates).
            entry.setdefault("places", []).append(
                {"variant": panel["variant"], "index": index, "after": panel["rows"][index - 1]["name"] if index else None})
            if panel["id"] == "settings" or panel.get("defaults"):
                entry["default"] = row["value"]  # as a new instrument shows it
            elif panel["variant"]:
                entry["variants"].append(panel["variant"])
    for entry in rows.values():
        parts = [entry["panel"], entry["label"], entry["kind"], *entry["options"], "|", *entry["variants"], "|",
                 entry.get("default", "")]
        entry["fingerprint"] = hashlib.sha256("\0".join(parts).encode()).hexdigest()[:16]
    return rows


def name_pages(pages, text_ids):
    """The pages of panels_dump.cpp with readable ids: scope/decoder:<number of a text> becomes
    scope/decoder/decoder-thresholds. Stops when a row opens a page that was not dumped."""
    def named(ident):
        panel, _, name = ident.partition(":")
        return f"{panel}/{slug(text_ids[int(name)]) if name.isdigit() else name}" if name else panel

    for page in pages:
        page["panel"], page["id"] = page["id"].partition(":")[0], named(page["id"])
        for row in page["rows"]:
            if "opens" in row:
                row["opens"] = named(row["opens"])
    known = {page["id"] for page in pages}
    for page in pages:
        for row in page["rows"]:
            if row.get("opens", page["id"]) not in known:
                raise SystemExit(f"inventory: {row['name']!r} on the page {page['id']} opens {row['opens']}, which "
                                 "tools/inventory/panels_dump.cpp does not dump")
    return pages


def page_rows(rows, pages, text_ids):
    """Adds to `rows` where each row is on the instrument (`shown`), and an entry for each row that only a page
    has. A row keeps the id <panel>/<its text id> when it moves to another page of its panel. Entries that
    panel_rows() made keep every field they have."""
    made, titles = {}, {}
    for page in pages:
        titles.setdefault(page["panel"], page["title"])  # the panel's first page comes first
        for index, row in enumerate(page["rows"]):
            text_id = text_ids[row["name_id"]] if row["name_id"] < len(text_ids) else "Count"
            name = slug(text_id) if text_id != "Count" else re.sub(r"[^a-z0-9]+", "-", row["name"].lower()).strip("-")
            ident = f"panel/{page['panel']}/{name}"
            row["id"] = ident
            if ident not in rows:
                rows[ident] = made[ident] = {"id": ident, "label": row["name"], "panel": page["panel"],
                                             "title": titles[page["panel"]], "kind": row["kind"], "options": [], "variants": []}
            if ident in made:
                entry = made[ident]
                entry["options"] += [option for option in row.get("options", []) if option not in entry["options"]]
                if page["variant"] and page["variant"] not in entry["variants"]:
                    entry["variants"].append(page["variant"])
            place = {"page": page["id"], "variant": page["variant"], "index": index,
                     "after": page["rows"][index - 1]["name"] if index else None, "label": row["name"], "kind": row["kind"]}
            if "when" in page:
                place["when"] = page["when"]
            rows[ident].setdefault("shown", []).append(place)
    for entry in made.values():
        parts = [entry["panel"], entry["label"], entry["kind"], *entry["options"], "|", *entry["variants"], "|",
                 *sorted({place["page"] for place in entry["shown"]})]
        entry["fingerprint"] = hashlib.sha256("\0".join(parts).encode()).hexdigest()[:16]
    paged = {page["panel"] for page in pages}
    for entry in rows.values():
        if entry["panel"] in paged:
            entry.setdefault("shown", [])


def menu_paths(pages, features, rows, wordings):
    """[{"path": [labels], "row": id}]: every path a reader can follow from a key's menu, and on from the rows of
    Settings that open a page of such a menu. `wordings`: every text of the firmware, to check MENU_ROOTS."""
    by_id = {}
    for page in pages:
        by_id.setdefault(page["id"], []).append(page)
    found = {}

    def walk(ident, path, open_pages):
        for page in by_id[ident]:
            for row in page["rows"]:
                here = (*path, row["name"])
                found.setdefault(here, row["id"])
                if row.get("opens") and row["opens"] not in open_pages:
                    walk(row["opens"], here, {*open_pages, row["opens"]})

    for name, ident in MENU_ROOTS.items():
        if name not in wordings or ident not in by_id:
            raise SystemExit(f"inventory: MENU_ROOTS: the firmware has no text {name!r} or no menu {ident}")
        walk(ident, (name,), {ident})
    for feature in features:
        if feature["action"] in SETTINGS_OPENS:
            ident = SETTINGS_OPENS[feature["action"]]
            if ident and ident not in by_id:
                raise SystemExit(f"inventory: SETTINGS_OPENS: {feature['action']} opens {ident}, which is no page")
            if ident:
                walk(ident, tuple(feature["path"]), {ident})
        elif feature["kind"] == "row" and rows.get(feature["id"], {}).get("kind") == "page":
            raise SystemExit(f"inventory: {' > '.join(feature['path'])} opens a page outside Settings: say which in "
                             "SETTINGS_OPENS (src/application/settings/actions.cpp)")
    return [{"path": list(path), "row": ident} for path, ident in found.items()]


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
            if name == "Count" and not row["name"] and "child" not in row:
                # A row with no text of its own: the page fills it in while it is open (the Key guide lists the
                # shortcuts of the instrument in front, v0.24). It is no feature to document by itself; the page
                # is, and the number of such rows is part of the page's fingerprint.
                continue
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
    panels, constants, pages = dump_panels(str(facts["openosc_board"]), out / "inventory")
    text_ids = enumerators("include/openosc/i18n/text_id.hpp", "TextId")
    rows, wordings = panel_rows(panels, features), texts()
    page_rows(rows, name_pages(pages, text_ids), text_ids)
    paths = menu_paths(pages, features, rows, {variant for entry in wordings.values() for variant in entry["variants"]})
    inventory = {"board": board, "version": openosc.version(), "features": features, "languages": languages(),
                 "texts": {key: entry["text"] for key, entry in wordings.items()},
                 "panels": panels, "pages": pages, "rows": rows, "menu_paths": paths, "unwalked": unwalked(),
                 "private_panels": private_panels(),
                 # Limits of the firmware that no row shows (panels_dump.cpp): constant("voltage_warning.min_volts").
                 "constants": {**constants, "settings.rows_per_page": settings_rows_per_page()}}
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
          f"({kinds['page']} pages, {kinds['information']} information pages, {kinds['row']} rows) in Settings; "
          f"{len(inventory['panels'])} panels with {len(inventory['rows'])} rows in all; "
          f"{len({page['id'] for page in inventory['pages']})} menu pages; "
          f"{len(inventory['texts'])} texts; {len(inventory['languages'])} languages")
    if inventory["unwalked"]:
        print(f"inventory: panel classes that tools/inventory/panels_dump.cpp does not open: {', '.join(inventory['unwalked'])}")
    if args.print:
        for feature in inventory["features"]:
            indent = "  " * (len(feature["path"]) - 2)
            print(f"  {indent}{feature['label']}" + ("" if feature["kind"] == "row" else f"  [{feature['kind']}]"))
        for entry in inventory["menu_paths"]:
            print(f"  {' > '.join(entry['path'])}  ({entry['row']})")


if __name__ == "__main__":
    main()
