#!/usr/bin/env python3
"""Photographs of an instrument, and screenshots that an instrument saved itself (photos/photos.yml).

Everything else the manual shows is drawn or made on a computer. These are the exception, and the rules
for them are strict because the repository is public and a camera file says where it was taken:

 * A picture file is in the tree only if photos/photos.yml lists it, with the words that stand for it
   (`alt`), where it comes from (`source`) and who looked at it before it went in (`cleared`).
 * A picture file carries no metadata at all: no EXIF, no XMP, no colour profile, no comment, no text
   chunk. check() reads the file's own structure and fails the build on anything else.
 * A photograph shows the instrument, its parts and a plain surface: no hand, no room, no label of other
   equipment, no serial number. No program can check that: `cleared` names who did.
 * The camera originals never enter the tree. `derive` makes a picture from one of them:

     python3 tools/photos.py derive --originals DIR --source IMG_4015.jpeg --crop 0.30,0.25,0.72,0.90 \
         --to inside/opened.jpg [--rotate 90] [--long-side 1600]

   It writes a new image (the pixels only), prints the entry to add to photos.yml, and needs Pillow.

  python3 tools/photos.py            # check every picture file and the catalogue

A section shows a picture with {{ photo("name", "caption") }}. Numbered marks are not painted into the
file: the build sets them over the picture from `marks` (per cent from the left and from the top), so
they are text, they stay sharp, and an editor can move one without the original.
"""
import argparse
import html
from pathlib import Path
import struct
import sys

import yaml

MANUAL = Path(__file__).resolve().parent.parent
PHOTOS = MANUAL / "photos"
CATALOG = PHOTOS / "photos.yml"
KINDS = ("photograph", "screen")
REQUIRED = ("file", "board", "kind", "alt", "source", "cleared")
# What a clean file may contain. JPEG: the JFIF header and the picture's own tables and data. PNG: the
# picture's own chunks. Everything else is metadata, or could carry it.
JPEG_ALLOWED = {0xDB, 0xC0, 0xC1, 0xC2, 0xC4, 0xDA, 0xDD, 0xD9}
PNG_ALLOWED = {b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND", b"sRGB", b"gAMA", b"pHYs"}


class PhotoError(SystemExit):
    pass


def catalog():
    if not CATALOG.exists():
        return {}
    return yaml.safe_load(CATALOG.read_text(encoding="utf-8")) or {}


def _jpeg_problems(data):
    if data[:2] != b"\xff\xd8":
        return ["not a JPEG file"]
    problems, at = [], 2
    while True:
        if at + 2 > len(data) or data[at] != 0xFF:
            return problems + [f"broken structure at byte {at}"]
        marker = data[at + 1]
        if marker == 0xD9:
            if at + 2 != len(data):
                problems.append("data after the end of the picture")
            return problems
        if at + 4 > len(data):
            return problems + [f"broken structure at byte {at}"]
        (length,) = struct.unpack(">H", data[at + 2:at + 4])
        body = data[at + 4:at + 2 + length]
        if marker == 0xE0 and body[:5] == b"JFIF\x00":
            if length != 16:
                problems.append("the JFIF header carries a thumbnail")
        elif marker not in JPEG_ALLOWED:
            what = {0xE1: "EXIF or XMP", 0xE2: "a colour profile", 0xFE: "a comment", 0xED: "IPTC"}.get(
                marker, f"segment FF{marker:02X}")
            problems.append(f"carries {what}")
        at += 2 + length
        if marker == 0xDA:      # picture data follows: it runs to the next marker that is not a restart
            while at + 1 < len(data) and not (data[at] == 0xFF and data[at + 1] != 0x00
                                              and not 0xD0 <= data[at + 1] <= 0xD7):
                at += 1


def _png_problems(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return ["not a PNG file"]
    problems, at = [], 8
    while at < len(data):
        (length,) = struct.unpack(">I", data[at:at + 4])
        kind = data[at + 4:at + 8]
        if kind not in PNG_ALLOWED:
            problems.append(f"carries a {kind.decode('latin-1')} chunk")
        at += 12 + length
        if kind == b"IEND":
            if at != len(data):
                problems.append("data after the end of the picture")
            break
    return problems


def file_problems(path):
    """What in this file is not the picture itself."""
    data = path.read_bytes()
    if path.suffix.lower() in (".jpg", ".jpeg"):
        return _jpeg_problems(data)
    if path.suffix.lower() == ".png":
        return _png_problems(data)
    return ["neither .jpg nor .png"]


def check():
    """Every problem with the pictures and their catalogue, as a list of sentences."""
    problems, entries = [], catalog()
    listed = {}
    for name, entry in entries.items():
        missing = [key for key in REQUIRED if not str(entry.get(key) or "").strip()]
        if missing:
            problems.append(f"photos.yml: {name}: no {', '.join(missing)}")
            continue
        if entry["kind"] not in KINDS:
            problems.append(f"photos.yml: {name}: kind is {entry['kind']!r}, not one of {', '.join(KINDS)}")
        path = PHOTOS / entry["file"]
        if not path.is_file():
            problems.append(f"photos.yml: {name}: {entry['file']} is not in photos/")
            continue
        listed[path.resolve()] = name
        for number, mark in enumerate(entry.get("marks") or [], 1):
            at = mark.get("at") or []
            if mark.get("n") != number or len(at) != 2 or not all(0 <= float(v) <= 100 for v in at):
                problems.append(f"photos.yml: {name}: mark {number} needs n: {number} and at: [left %, top %]")
    for path in sorted(PHOTOS.rglob("*")) if PHOTOS.is_dir() else []:
        if not path.is_file() or path == CATALOG:
            continue
        relative = path.relative_to(PHOTOS)
        if path.resolve() not in listed:
            problems.append(f"photos/{relative}: not listed in photos.yml (a picture goes in only with its entry)")
        problems += [f"photos/{relative}: {problem}" for problem in file_problems(path)]
    return problems


def entry(name, board):
    entries = catalog()
    if name not in entries:
        raise PhotoError(f"manual: photo({name!r}) is not in photos/photos.yml")
    found = entries[name]
    if found["board"] != board:
        raise PhotoError(f"manual: photo({name!r}) shows a {found['board']}, and this edition is for the {board}")
    return found


def figure(name, found, caption):
    """The Markdown of one figure. A screen saved by an instrument is set like the screens made on a
    computer; a photograph gets a frame that its numbered marks are placed in."""
    alt = found["alt"].strip().replace('"', "'")
    if found["kind"] == "screen":
        return f'\n\n![{caption}](photos/{found["file"]}){{.screen .instrument alt="{alt}"}}\n\n'
    marks = "".join(
        f'<span class="mark" style="left: {float(mark["at"][0]):.1f}%; top: {float(mark["at"][1]):.1f}%">'
        f'{int(mark["n"])}</span>' for mark in found.get("marks") or [])
    width = float(found.get("width", 100))
    # A photograph with marks takes the whole width on a narrow screen (assets/manual.css, "frame marked"), so that
    # its marks do not overlap there; one without marks keeps the width it is given.
    frame = "frame marked" if marks else "frame"
    return (f'\n\n```{{=html}}\n<figure class="photo">\n<div class="{frame}" style="width: {width:.0f}%">'
            f'<img src="photos/{html.escape(found["file"], quote=True)}" alt="{html.escape(alt, quote=True)}">'
            f'{marks}</div>\n<figcaption>{html.escape(caption, quote=False)}</figcaption>\n</figure>\n```\n\n')


def derive(arguments):
    from PIL import Image, ImageCms, ImageOps   # only here: the build itself needs no Pillow

    source = Path(arguments.originals) / arguments.source
    target = PHOTOS / arguments.to
    if target.exists() and not arguments.replace:
        raise PhotoError(f"photos: {target} exists (--replace to write it again)")
    picture = ImageOps.exif_transpose(Image.open(source))
    profile = picture.info.get("icc_profile")
    if profile:     # a phone's wide-gamut picture, shown without its profile, would look dull: convert first
        import io
        picture = ImageCms.profileToProfile(picture.convert("RGB"), ImageCms.ImageCmsProfile(io.BytesIO(profile)),
                                            ImageCms.createProfile("sRGB"), outputMode="RGB")
    picture = picture.convert("RGB")
    width, height = picture.size
    x0, y0, x1, y1 = (float(value) for value in arguments.crop.split(","))
    picture = picture.crop((round(x0 * width), round(y0 * height), round(x1 * width), round(y1 * height)))
    if arguments.rotate:
        picture = picture.rotate(arguments.rotate, expand=True)
    picture.thumbnail((arguments.long_side, arguments.long_side), Image.LANCZOS)
    clean = Image.new("RGB", picture.size)
    clean.paste(picture)            # a new image: only the pixels come along
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.suffix.lower() == ".png":
        clean.save(target, optimize=True)
    else:
        clean.save(target, quality=arguments.quality, optimize=True)
    problems = file_problems(target)
    if problems:
        target.unlink()
        raise PhotoError(f"photos: {target.name} was not clean and is removed: {'; '.join(problems)}")
    print(f"photos: wrote {target.relative_to(MANUAL)} ({clean.size[0]}x{clean.size[1]}, {target.stat().st_size // 1024} KiB)")
    print("Add to photos/photos.yml, after LOOKING at the file:\n")
    print(f"NAME:\n  file: {arguments.to}\n  board: zt706s\n  kind: photograph\n  alt: >-\n    ...\n"
          f"  source: \"our photograph {Path(arguments.source).stem.replace('IMG_', '')}, "
          f"crop {arguments.crop}\"\n  cleared: \"...\"")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command")
    make = commands.add_parser("derive", help="make a picture for the tree from a camera original")
    make.add_argument("--originals", required=True, help="the folder of the originals (outside the tree)")
    make.add_argument("--source", required=True, help="file name of the original")
    make.add_argument("--crop", default="0,0,1,1", help="x0,y0,x1,y1 as fractions of the upright picture")
    make.add_argument("--rotate", type=int, default=0)
    make.add_argument("--long-side", type=int, default=1600)
    make.add_argument("--quality", type=int, default=82)
    make.add_argument("--to", required=True, help="path under photos/")
    make.add_argument("--replace", action="store_true")
    arguments = parser.parse_args()
    if arguments.command == "derive":
        derive(arguments)
        return
    problems = check()
    for problem in problems:
        print(problem)
    print(f"photos: {len(catalog())} picture(s), {len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
