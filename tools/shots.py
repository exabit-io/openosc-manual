#!/usr/bin/env python3
"""Take the manual's screenshots with the desktop emulator (scripts/emulator.py), one set per board.

Every screenshot is declared in shots.yml: an id, the emulator keys that reach the screen, and the
text a reader who cannot see the picture gets. Nothing is drawn by hand, so the pictures always show
what the firmware of this checkout draws.

  python3 tools/shots.py --board zt706s            # all screenshots of that board
  python3 tools/shots.py --board zt703s --only dmm-vdc,scope-first-look

Output: build/<board>/shots/<id>.png and shots.json (id, keys and SHA-256 of every picture: compare
two versions' shots.json to see which screens changed).
"""
import argparse
import hashlib
import json
from pathlib import Path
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
        unknown = set(shot) - {"keys", "alt", "boards", "tool"}
        if unknown or "alt" not in shot:
            raise SystemExit(f"shots.yml: {name}: needs 'alt' and allows only keys, alt, boards, tool {sorted(unknown)}")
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


def take(board, only=None):
    """Build the emulator for the board, take the screenshots and return {id: path}."""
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
    for name, shot in catalog.items():
        if shot.get("tool", "emulator") != "emulator":
            raise SystemExit(f"shots.yml: {name}: tool {shot['tool']!r} is not implemented")
        target = out / f"{name}.png"
        subprocess.run([str(build / "emulator"), "--shots", str(build / "shots"), "--script", str(shot.get("keys", "")),
                        "--shot", str(target)], cwd=firmware, check=True, stdout=subprocess.DEVNULL)
        recompress(target)
        result[name] = target
        index[name] = {"keys": str(shot.get("keys", "")), "sha256": hashlib.sha256(target.read_bytes()).hexdigest()}
    # Two ids with the same picture mean a key sequence did nothing: the text would describe a screen
    # the reader does not see.
    seen = {}
    for name, entry in index.items():
        if entry["sha256"] in seen:
            raise SystemExit(f"shots: {name} and {seen[entry['sha256']]} are the same picture on {board}: "
                             "check their keys in shots.yml")
        seen[entry["sha256"]] = name
    (out / "shots.json").write_text(json.dumps(index, indent=2, sort_keys=True) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--board", required=True, help="a board of boards, e.g. zt706s")
    parser.add_argument("--only", help="comma-separated screenshot ids")
    args = parser.parse_args()
    shots = take(args.board, args.only.split(",") if args.only else None)
    print(f"shots: {len(shots)} screenshots in build/{args.board}/shots")
