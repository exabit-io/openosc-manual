#!/usr/bin/env python3
"""Lettering that collides in the drawings of a built page: a text over another text, or a text over a drawn line.

Every drawing of the page is rendered three times with the page's own fonts: its lines alone (no fills), its lettering
alone, and its lettering at half strength. Where the lines' picture and the lettering's picture are both inked, a text
stands on a line; where the half-strength picture is darker than one text can make it, two texts stand on each other.
A line that passes through a label between two of its letters or words touches almost no ink, so a point of a line
with lettering close on both sides of it, in its own row, counts as on the label too.
A drawing is reported when more than a few points collide. A label on a filled shape (a number on a part's body, a
name in a box) is not a collision: fills are left out. A formula set inside a drawing is outlines, not text, and is
not looked at.

  python3 tools/collisions.py build/zt706s/OpenOSC-Manual-ZT706S-v0.23.20-8.html     # prints what collides
  python3 tools/collisions.py <page> --pictures <folder>                             # and marks each in a picture

The build runs it on every release build (tools/build.py). It needs numpy, Pillow, WeasyPrint and pdftoppm; where one
is missing the build says that the drawings were not checked and goes on.

Found in print by the owner in 0.23.20-7: a note under the potentiometer on top of its name, and an electrolytic
capacitor's leg through its name. The check then found the same kinds in twenty drawings.
Found by the lead on a rendered page of 0.24.3-1: the y axis through a label of the power curve, between a unit and
a colon. The rule for a line between letters then found two more curves with the same fault.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "http://www.w3.org/2000/svg"
TEXTY = {f"{{{SVG}}}text", f"{{{SVG}}}tspan"}
KEEP = {f"{{{SVG}}}title", f"{{{SVG}}}desc", f"{{{SVG}}}defs", f"{{{SVG}}}style"}
DPI = 110
TEXT_ON_TEXT, TEXT_ON_LINE = 3, 4  # points at 110 to the inch: fewer than these is two shapes that touch
GAP, LINE_THROUGH = 8, 3            # a line with lettering within GAP points on both sides, on at least 3 points


def figures(page):
    """(the drawing's SVG, its caption) for every drawing of the page."""
    out = []
    for match in re.finditer(r'<figure class="circuit"[^>]*>(.*?)</figure>', page, flags=re.S):
        body = match.group(1)
        # The drawing stands before the caption. A caption can hold a drawing of its own, a formula that
        # tools/maths.py set, and that one is not part of the figure's drawing.
        drawing = body.split("<figcaption", 1)[0]
        first, last = drawing.find("<svg"), drawing.rfind("</svg>")
        if first < 0 or last < 0:
            continue
        caption = re.search(r"<figcaption>(.*?)</figcaption>", body, flags=re.S)
        words = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<svg\b.*?</svg>", " ", caption.group(1), flags=re.S))) if caption else ""
        out.append((drawing[first:last + 6], " ".join(words.split())))
    return out


def _without(element, names):
    style = element.get("style")
    if style:
        element.set("style", ";".join(part for part in style.split(";")
                                      if part.strip() and part.split(":")[0].strip() not in names))


def variant(svg, kind):
    """The drawing with only its lines ("lines"), only its lettering ("text"), or its lettering at half strength."""
    ET.register_namespace("", SVG)
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    root = ET.fromstring(svg)

    def walk(node, in_text=False):
        for child in list(node):
            if child.tag in KEEP:
                continue
            texty = in_text or child.tag in TEXTY
            if kind == "lines":
                if child.tag == f"{{{SVG}}}text":
                    node.remove(child)
                    continue
                _without(child, {"fill"})
                child.set("fill", "none")
            elif texty:
                _without(child, {"fill", "fill-opacity", "opacity"})
                child.set("fill", "#000000")
                if kind == "half" and child.tag == f"{{{SVG}}}text":
                    child.set("fill-opacity", "0.5")
            else:
                _without(child, {"fill", "stroke"})
                child.set("fill", "none")
                child.set("stroke", "none")
            walk(child, texty)
    walk(root)
    return ET.tostring(root, encoding="unicode")


def _render(svgs, faces, target, weasyprint):
    pages = "".join(f'<div class="pg"><figure>{svg}</figure></div>' for svg in svgs)
    document = ('<!doctype html><meta charset="utf-8"><style>' + faces +
                '@page { size: 1500px 1200px; margin: 0 } '
                'body { margin: 0; font-family: "Atkinson Hyperlegible Next", sans-serif } '
                '.pg { page-break-after: always; width: 1500px; height: 1199px; overflow: hidden } '
                'figure { margin: 0 } figure svg { max-width: none }</style>' + pages)
    source = target.with_suffix(".html")
    source.write_text(document)
    subprocess.run([*weasyprint, "-q", str(source), str(target)], check=True)
    stem = target.with_suffix("")
    subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", str(target), str(stem)], check=True)
    return sorted(target.parent.glob(stem.name + "-*.png"), key=lambda path: int(path.stem.rsplit("-", 1)[1]))


def check(page_path, weasyprint=None, pictures=None):
    """The drawings of the page whose lettering collides: [(number, caption, points text on text, points text on a
    line)]. None when a tool it needs is missing."""
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None
    weasyprint = weasyprint or ([shutil.which("weasyprint")] if shutil.which("weasyprint") else None)
    if not weasyprint or not shutil.which("pdftoppm"):
        return None
    page_path = Path(page_path).resolve()
    drawings = figures(page_path.read_text())
    sheet = (page_path.parent / "assets/manual.css").read_text()
    fonts = (page_path.parent / "fonts").resolve().as_uri()
    faces = " ".join(face.replace('url("../fonts/', f'url("{fonts}/') for face in re.findall(r"@font-face\s*\{[^}]*\}", sheet))
    found = []
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        kinds = ("lines", "text", "half") + (("whole",) if pictures else ())
        sets = {kind: _render([svg if kind == "whole" else variant(svg, kind) for svg, _ in drawings], faces,
                              work / f"{kind}.pdf", weasyprint) for kind in kinds}
        for index, (_, caption) in enumerate(drawings):
            lines, text, half = (np.asarray(Image.open(sets[kind][index]).convert("L"), dtype=np.uint8)
                                 for kind in ("lines", "text", "half"))
            on_line, on_text = (lines < 150) & (text < 150), half < 95
            # A thin line can pass through a label between two letters or two words and touch almost no ink. A point
            # of a line with lettering within GAP points on both sides of it, in its own row, is inside a label.
            ink = text < 150
            before, after = np.zeros_like(ink), np.zeros_like(ink)
            for step in range(1, GAP + 1):
                before[:, step:] |= ink[:, :-step]
                after[:, :-step] |= ink[:, step:]
            through = (lines < 150) & before & after & ~ink
            if on_text.sum() >= TEXT_ON_TEXT or on_line.sum() >= TEXT_ON_LINE or through.sum() >= LINE_THROUGH:
                on_line = on_line | through
                found.append((index + 1, caption, int(on_text.sum()), int(on_line.sum())))
                if pictures:
                    gray = np.asarray(Image.open(sets["whole"][index]).convert("L"), dtype=np.uint8)
                    marked = np.stack([gray, gray, gray], axis=-1).copy()
                    marked[on_line] = np.array([255, 0, 0], dtype=np.uint8)
                    marked[on_text] = np.array([255, 0, 200], dtype=np.uint8)
                    ink = np.argwhere(gray < 250)
                    if len(ink):
                        (top, left), (bottom, right) = ink.min(0), ink.max(0)
                        marked = marked[max(0, top - 6):bottom + 7, max(0, left - 6):right + 7]
                    Path(pictures).mkdir(parents=True, exist_ok=True)
                    Image.fromarray(marked).save(Path(pictures) / f"{index + 1:03d}.png")
    return found


def main(arguments):
    if not arguments:
        print(__doc__)
        return 2
    pictures = arguments[arguments.index("--pictures") + 1] if "--pictures" in arguments else None
    found = check(arguments[0], pictures=pictures)
    if found is None:
        print("collisions: numpy, Pillow, WeasyPrint or pdftoppm is missing: nothing was checked")
        return 2
    for number, caption, on_text, on_line in found:
        print(f"drawing {number}: {on_text} point(s) of text on text, {on_line} of text on a line: {caption[:90]}")
    print(f"collisions: {len(found)} drawing(s) with colliding lettering")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
