#!/usr/bin/env python3
"""Take the manual's screenshots from the firmware's own screen code, one set per board.

Every screenshot is declared in shots.yml with an id and the text a reader who cannot see the picture
gets. Nothing is drawn by hand, so the pictures always show what the firmware of this checkout draws.
Two sources:

  keys: "m,h"                         the desktop emulator (scripts/emulator.py) after those keys:
                                      the multimeter and oscilloscope screens
  tool: screens, screen: bode-table   a screen of the firmware's screen test
                                      (scripts/test_ui_screens.py --screenshots): the trigger panel,
                                      FFT, decoder, generator and its Wave panel, Bode plot, results and
                                      table, thermocouple views and a notice, each from a fixed fixture

  python3 tools/shots.py --board zt706s            # all screenshots of that board
  python3 tools/shots.py --board zt703s --only dmm-vdc,scope-first-look
  python3 tools/shots.py --board zt706s --screens  # write every screen of the screen test to
                                                   # build/zt706s/screens/<name>.png and list the names

Output: build/<board>/shots/<id>.png and shots.json (id, keys, the file's SHA-256 and a hash of the picture
alone: tools/release.py compares the pictures of two releases with it).
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import zlib

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openosc  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
MANUAL = REPO


def load_board(board):
    path = MANUAL / "boards" / f"{board}.yml"
    if not path.exists():
        raise SystemExit(f"shots: unknown board {board!r} (no {path.relative_to(REPO)})")
    return yaml.safe_load(path.read_text())


def load_catalog(board):
    """The screenshots of shots.yml that apply to this board."""
    catalog = yaml.safe_load((MANUAL / "shots.yml").read_text())["shots"]
    for name, shot in catalog.items():
        unknown = set(shot) - {"keys", "alt", "boards", "tool", "screen"}
        if unknown or "alt" not in shot:
            raise SystemExit(f"shots.yml: {name}: needs 'alt' and allows only keys, alt, boards, tool, screen "
                             f"{sorted(unknown)}")
        if shot.get("tool", "emulator") not in ("emulator", "screens") or (shot.get("tool") == "screens") != ("screen" in shot):
            raise SystemExit(f"shots.yml: {name}: use keys (emulator), or tool: screens with screen: <name>")
    return {name: shot for name, shot in catalog.items() if board in shot.get("boards", [board])}


def recompress(path):
    """The emulator stores PNG data uncompressed (230 KiB a screen): write it again deflated."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"shots: {path} is not a PNG")
    chunks, offset = [], 8
    while offset < len(data):
        length, kind = struct.unpack_from(">I4s", data, offset)
        chunks.append((kind, data[offset + 8:offset + 8 + length]))
        offset += 12 + length
    pixels = zlib.decompress(b"".join(body for kind, body in chunks if kind == b"IDAT"))
    out, written = [data[:8]], False
    for kind, body in chunks:
        if kind == b"IDAT":
            if written:
                continue
            body, written = zlib.compress(pixels, 9), True
        out.append(struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body)))
    path.write_bytes(b"".join(out))


def pixels(path):
    """A hash of a PNG's picture and nothing else: the same screen gives the same value whatever wrote or
    compressed the file. tools/release.py compares it between releases."""
    data = Path(path).read_bytes()
    packed, offset = [], 8
    while offset < len(data):
        length, kind = struct.unpack_from(">I4s", data, offset)
        if kind == b"IHDR":
            packed.insert(0, data[offset + 8:offset + 8 + length])
        elif kind == b"IDAT":
            packed.append(data[offset + 8:offset + 8 + length])
        offset += 12 + length
    return hashlib.sha256(packed[0] + zlib.decompress(b"".join(packed[1:]))).hexdigest()[:32]


def png(width, height, rows):
    """An 8-bit RGB PNG from rows of RGB bytes."""
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    raw = b"".join(b"\x00" + row for row in rows)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def bmp_to_png(data, name):
    """The screen test writes uncompressed 24-bit BMP files."""
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height, _, bits, compression = struct.unpack_from("<iiHHI", data, 18)
    if data[:2] != b"BM" or bits != 24 or compression != 0:
        raise SystemExit(f"shots: {name} is not an uncompressed 24-bit BMP")
    stride, rows = (width * 3 + 3) & ~3, []
    for y in range(abs(height)):
        line = abs(height) - 1 - y if height > 0 else y  # A positive height stores the bottom row first.
        row = bytearray(data[offset + line * stride:offset + line * stride + width * 3])
        row[0::3], row[2::3] = row[2::3], row[0::3]  # BGR to RGB.
        rows.append(bytes(row))
    return png(width, abs(height), rows)


def screens(board):
    """Run the firmware's screen test for the board and return {screen name: PNG path} of its English screens."""
    model = str(load_board(board)["openosc_board"])
    firmware = openosc.root()
    # The test checks every language and fails when a text does not fit in one of them. The manual uses the
    # English screens only: a finding in another language is the firmware's to fix and is only named here.
    test = subprocess.run([sys.executable, str(firmware / "scripts/test_ui_screens.py"), "--board", model, "--screenshots"],
                          cwd=firmware, capture_output=True, text=True)
    verdicts = dict(re.findall(r"^(\S+)\s+(passed|FAILED):", test.stdout, re.M))
    if verdicts.get("en") != "passed":
        raise SystemExit(f"shots: the firmware's screen test did not pass in English (status {test.returncode})\n"
                         + test.stdout[-2000:] + test.stderr[-2000:])
    for language, verdict in verdicts.items():
        if verdict != "passed":
            print(f"shots: {board}: the firmware's screen test fails in language {language!r} "
                  f"({firmware / 'build/tests'}: report.tsv); the manual's pictures are the English ones")
    source = firmware / ("build/tests/ui_screens" if model == "703" else f"build/tests/ui_screens-{model}")
    out = REPO / "build" / board / "screens"
    out.mkdir(parents=True, exist_ok=True)
    result = {}
    for bmp in sorted(source.glob("en-*.bmp")):
        name = bmp.stem[len("en-"):]
        result[name] = out / f"{name}.png"
        result[name].write_bytes(bmp_to_png(bmp.read_bytes(), bmp.name))
    # One page to look at them all: build/<board>/screens/index.html.
    cells = "".join(f'<figure><img src="{name}.png" width="320" height="240" alt=""><figcaption>{name}</figcaption></figure>'
                    for name in result)
    (out / "index.html").write_text(
        f'<!DOCTYPE html><meta charset="utf-8"><title>{board}: screens of the screen test</title>'
        "<style>body{font-family:sans-serif;background:#0b1220;color:#e8eef7;display:flex;flex-wrap:wrap;gap:16px}"
        "figure{margin:0}img{image-rendering:pixelated;display:block}figcaption{font-size:14px;padding:4px 0}</style>"
        + cells + "\n")
    return result


def take(board, only=None):
    """Take the board's screenshots of shots.yml and return {id: path}."""
    model = str(load_board(board)["openosc_board"])
    catalog = load_catalog(board)
    if only:
        missing = set(only) - set(catalog)
        if missing:
            raise SystemExit(f"shots: not in shots.yml for {board}: {sorted(missing)}")
        catalog = {name: catalog[name] for name in only}
    out = REPO / "build" / board / "shots"
    firmware = openosc.root()
    out.mkdir(parents=True, exist_ok=True)
    # One run of the project's own script builds (or reuses) the emulator of this board.
    probe = out / ".probe.png"
    subprocess.run([sys.executable, str(firmware / "scripts/emulator.py"), "--board", model, "--script", "",
                    "--shot", str(probe)], cwd=firmware, check=True, stdout=subprocess.DEVNULL)
    probe.unlink(missing_ok=True)
    build = firmware / ("build/emulator" if model == "703" else f"build/emulator-{model}")
    result, index = {}, {}
    tested = screens(board) if any(shot.get("tool") == "screens" for shot in catalog.values()) else {}
    for name, shot in catalog.items():
        target = out / f"{name}.png"
        if shot.get("tool") == "screens":
            if shot["screen"] not in tested:
                raise SystemExit(f"shots.yml: {name}: the screen test has no screen {shot['screen']!r} on {board}; "
                                 f"it has: {', '.join(sorted(tested))}")
            target.write_bytes(tested[shot["screen"]].read_bytes())
            source = {"screen": shot["screen"]}
        else:
            subprocess.run([str(build / "emulator"), "--shots", str(build / "shots"), "--script",
                            str(shot.get("keys", "")), "--shot", str(target)], cwd=firmware, check=True,
                           stdout=subprocess.DEVNULL)
            recompress(target)
            source = {"keys": str(shot.get("keys", ""))}
        result[name] = target
        index[name] = {**source, "sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "pixels": pixels(target)}
    # Two ids with the same picture mean a key sequence did nothing: the text would describe a screen
    # the reader does not see.
    seen = {}
    for name, entry in index.items():
        if entry["sha256"] in seen:
            raise SystemExit(f"shots: {name} and {seen[entry['sha256']]} are the same picture on {board}: "
                             "check their keys or screens in shots.yml")
        seen[entry["sha256"]] = name
    (out / "shots.json").write_text(json.dumps(index, indent=2, sort_keys=True) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--board", required=True, help="a board of boards, e.g. zt706s")
    parser.add_argument("--only", help="comma-separated screenshot ids")
    parser.add_argument("--screens", action="store_true", help="write and list the screen test's screens")
    args = parser.parse_args()
    if args.screens:
        found = screens(args.board)
        print(f"shots: {len(found)} screens of the screen test in build/{args.board}/screens:")
        print("  " + " ".join(found))
        sys.exit(0)
    shots = take(args.board, args.only.split(",") if args.only else None)
    print(f"shots: {len(shots)} screenshots in build/{args.board}/shots")
