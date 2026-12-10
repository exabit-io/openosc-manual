#!/usr/bin/env python3
"""Our own drawing of the front of an instrument: the screen, the keys and the multimeter's jacks.

  python3 tools/front.py zt706s     # writes build/front-zt706s.svg, to look at

Nothing of the manufacturer's is used: the shapes are drawn here and the words come from `front_panel` and
`markings` in the board file, which were read off photographs of a real instrument. A board without
`front_panel` has not been seen by anyone on this manual and gets no drawing. The brand's logo is not drawn.
tools/build.py puts the SVG into the page itself ({{ front("caption") }}), where a browser takes the page's typeface and the PDF takes the one named on the root.
"""
import html
from pathlib import Path
import re
import sys

import yaml

REPO = Path(__file__).resolve().parents[1]
INK, MUTED, WASH, RULE, RED, CASE = "#1c2430", "#566273", "#f3f5f8", "#9aa5b3", "#c0392b", "#e3e8ee"
WIDTH, HEIGHT = 660, 540          # the drawing
X0, Y0, W, H = 200, 34, 260, 450  # the case inside it
# On an A4 page the drawing is as wide as the text, 470 pt for 660 units: one unit is 0.71 pt. Every word is at least LEAST units
# high, so that the smallest print is about 7 pt. The sizes on the page were measured by hand on the A4 PDF, span by span with mutool
# (7.1 to 7.8 pt); `tools/front.py --sizes` lists the sizes the drawing sets, and `--fit` checks every line for width and overlap.
LEAST = 10


def at(fx, fy):
    """A point of the case, as fractions of its width and height."""
    return X0 + fx * W, Y0 + fy * H


def text(x, y, words, size=10, anchor="middle", weight=400, fill=INK):
    lines = words if isinstance(words, list) else [words]
    spans = "".join(f'<tspan x="{x:.1f}" dy="{0 if index == 0 else size * 1.15:.1f}">{html.escape(str(line))}</tspan>'
                    for index, line in enumerate(lines))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
            f'fill="{fill}">{spans}</text>')


def middle_of(y, lines, size):
    """The baseline of the first of `lines` lines of type `size`, so that the block of them is centred on `y`."""
    return y - (len(lines) - 1) * size * 1.15 / 2 + size * 0.36


def key(fx, fy, legend, red=False):
    x, y = at(fx, fy)
    w, h = 0.160 * W, 0.062 * H
    lines = legend if isinstance(legend, list) else [legend]
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" '
            f'fill="{"#f1c7c2" if red else "#ffffff"}" stroke="{RED if red else INK}" stroke-width="1.2"/>'
            + text(x, middle_of(y, lines, LEAST), lines, size=LEAST, weight=700, fill=RED if red else INK))


def note(side, y, words, target):
    """A note beside the case with a line to the thing it names. side: -1 left, 1 right."""
    lines = words if isinstance(words, list) else [words]
    x = X0 - 26 if side < 0 else X0 + W + 26
    tx, ty = target
    middle = y - 3 + (len(lines) - 1) * 6
    return (f'<path d="M{x + 5 * side * -1:.1f} {middle:.1f} L{tx:.1f} {ty:.1f}" stroke="{MUTED}" stroke-width="0.9" fill="none"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.2" fill="{MUTED}"/>'
            + text(x, y, lines, size=11, anchor="end" if side < 0 else "start"))


def facts(board):
    if "front_panel" not in board:
        raise SystemExit(f"front: boards/{board['id']}.yml has no front_panel: nobody has read the front of a "
                         f"{board['label']} off an instrument, so there is no drawing of it")
    return board["front_panel"], board["markings"]


def svg(board):
    panel, markings = facts(board)
    keys, jacks = panel["keys"], panel["jacks"]
    # font-family on the root: WeasyPrint does not read the stylesheet's var(--sans) for an SVG and would set the PDF in
    # DejaVu Sans, which is wider than the face the boxes were sized for; a browser still takes the stylesheet's rule.
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible Next, sans-serif" '
           f'viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">']
    # The two oscilloscope inputs stand out of the top of the case.
    for fx in (0.36, 0.64):
        x, y = at(fx, 0)
        out.append(f'<rect x="{x - 9:.1f}" y="{y - 16:.1f}" width="18" height="18" rx="2" fill="{WASH}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" rx="20" fill="{CASE}" stroke="{INK}" stroke-width="1.6"/>')
    # The cover over the generator's terminals and the USB socket, on the right side.
    x, y = at(1, 0.13)
    out.append(f'<rect x="{x - 2:.1f}" y="{y:.1f}" width="7" height="{0.1 * H:.1f}" rx="2" fill="{WASH}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(text(at(0.5, 0.052)[0], at(0.5, 0.052)[1] + LEAST * 0.36 - 3, panel["name_plate"], size=LEAST, weight=700))
    # The screen with the four labels that belong to F1 to F4.
    sx, sy = at(0.075, 0.078)
    sw, sh = 0.85 * W, 0.305 * H
    out.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>')
    for index in range(4):
        cw = sw / 4
        out.append(f'<rect x="{sx + index * cw + 2:.1f}" y="{sy + sh - 22:.1f}" width="{cw - 4:.1f}" height="19" rx="2" fill="{WASH}" stroke="{RULE}" stroke-width="0.9"/>')
    out.append(text(*at(0.5, 0.415), panel["under_screen"], size=LEAST, weight=700, fill=MUTED))
    columns = (0.205, 0.40, 0.595, 0.79)
    for fx, name in zip(columns, ("F1", "F2", "F3", "F4")):
        out.append(key(fx, 0.475, keys[name]))
    for fx, name in zip(columns, ("REL", "AUTO", "HOLD", "MODE")):
        out.append(key(fx, 0.55, keys[name], red=name == "REL"))
    # The four arrows around MENU.
    cx, cy = at(0.5, 0.70)
    out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.36 * W:.1f}" ry="{0.105 * H:.1f}" fill="#ffffff" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.15 * W:.1f}" ry="{0.042 * H:.1f}" fill="{WASH}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(text(cx, cy + LEAST * 0.36, keys["MENU"], size=LEAST, weight=700))
    for dx, dy, points in ((0, -0.073, "0,-5 5,4 -5,4"), (0, 0.073, "0,5 5,-4 -5,-4"), (-0.26, 0, "-5,0 4,-5 4,5"), (0.26, 0, "5,0 -4,-5 -4,5")):
        px, py = cx + dx * W, cy + dy * H
        out.append(f'<polygon points="{points}" transform="translate({px:.1f} {py:.1f})" fill="{INK}"/>')
    # The jacks, with the words printed beside them and their limits under them.
    places = ((0.15, 0.885), (0.385, 0.905), (0.615, 0.905), (0.85, 0.885))
    for (fx, fy), label in zip(places, jacks):
        x, y = at(fx, fy)
        colour = INK if label == "COM" else RED
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#ffffff" stroke="{colour}" stroke-width="3.2"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{INK}"/>')
        out.append(text(x, y - 16, label, size=LEAST + 0.5, weight=700))
    out.append('</svg>')
    body = "".join(out[:-1])
    # Notes on both sides.
    notes = [
        note(1, Y0 - 12, ["Oscilloscope inputs", "CH1 and CH2, on the top"], (at(0.64, 0)[0] + 9, Y0 - 8)),
        note(1, at(0, 0.18)[1], ["Generator terminals and USB", "socket, under the cover", "on this side"], (at(1, 0.18)[0] + 5, at(0, 0.18)[1])),
        note(-1, at(0, 0.2)[1], "Screen", at(0.075, 0.2)),
        note(-1, at(0, 0.36)[1], ["What F1 to F4 do now", "is written here"], (sx + 6, sy + sh - 12)),
        note(-1, at(0, 0.475)[1] + 3, "F1 to F4", (at(0.205, 0)[0] - 0.08 * W, at(0, 0.475)[1])),
        note(-1, at(0, 0.56)[1] + 3, ["REL", "Held down: power"], (at(0.205, 0)[0] - 0.08 * W, at(0, 0.55)[1])),
        note(1, at(0, 0.55)[1] + 3, ["AUTO, HOLD", "and MODE"], (at(0.79, 0)[0] + 0.08 * W, at(0, 0.55)[1])),
        note(-1, at(0, 0.70)[1] + 3, "Arrows and MENU", (cx - 0.36 * W, cy)),
        note(-1, at(0, 0.885)[1] + 3, "Multimeter jacks", (at(0.15, 0)[0] - 12, at(0, 0.885)[1])),
    ]
    notes.append(text(X0 - 26, Y0 + H + 16, ["Printed under", "the jacks"], size=11, anchor="end"))
    limits = [
        text(at(0.15, 0)[0] + 12, Y0 + H + 16, [part.strip() for part in markings["a_jack"].split(",")], size=LEAST, fill=MUTED),
        text(at(0.5, 0)[0], Y0 + H + 16, [part.strip() for part in markings["ma_jack"].split(",")], size=LEAST, fill=MUTED),
        text(at(0.85, 0)[0] - 8, Y0 + H + 16, [part.strip() for part in markings["v_jack"].split(",")], size=LEAST, fill=MUTED),
    ]
    return body + "".join(notes) + "".join(limits) + "</svg>"


def alt(board):
    panel, markings = facts(board)
    keys = panel["keys"]
    said = lambda value: " ".join(value) if isinstance(value, list) else value  # noqa: E731
    return (f"A drawing of the front of the {board['label']}. From the top: the screen, with four labels along its lower "
            f"edge; the keys F1, F2, F3 and F4; a red key marked {said(keys['REL'])} and a power symbol, then "
            f"{said(keys['AUTO'])}, {said(keys['HOLD'])} and {said(keys['MODE'])}; four arrow keys around {said(keys['MENU'])}; "
            f"and four jacks marked {', '.join(panel['jacks'][:-1])} and {panel['jacks'][-1]}. Under the jacks the case reads "
            f"{markings['a_jack']} for the 10A jack, {markings['ma_jack']} for the mA jack, and {markings['v_jack']} between "
            "COM and the V jack. Notes point to the oscilloscope inputs on the top of the case and to the generator "
            "terminals and USB socket under a cover on the right side.")


def sizes(board):
    """Every size of type the drawing sets, in units, smallest first, and the same in points on an A4 page (0.71 pt a unit)."""
    found = sorted({float(size) for size in re.findall(r'font-size="([\d.]+)"', svg(board))})
    return [(size, round(size * 470 / WIDTH, 1)) for size in found]


def fit(board):
    """Every line of type of the drawing, measured in Atkinson Hyperlegible Next (Pillow and build/fonts, which tools/fonts.py fetches),
    from the SVG itself: each line must lie inside the drawing and touch no other line, and every word of a key must lie inside its
    key, and the words inside the case and the oval must fit them. This checks widths and overlaps; it does not measure a PDF (that was done by hand, with mutool, span by span)."""
    import xml.etree.ElementTree as ET
    from PIL import ImageFont
    fonts = REPO / "build" / "fonts"
    regular = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Regular.ttf"), 100)
    bold = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Bold.ttf"), 100)
    width = lambda font, words, size: font.getlength(words) * size / 100  # noqa: E731
    panel, markings = facts(board)
    problems, boxes = [], []
    # every line of every <text>, as a box on the drawing
    ns = "{http://www.w3.org/2000/svg}"
    for element in ET.fromstring(svg(board)).iter(ns + "text"):
        size, anchor = float(element.get("font-size")), element.get("text-anchor", "start")
        font = bold if int(element.get("font-weight", "400")) >= 600 else regular
        x, y = float(element.get("x")), float(element.get("y"))
        # the lines of a text: its spans, or, when it has none, its own words as one line (a text is never skipped)
        spans = element.findall(ns + "tspan")
        pieces = ["".join(span.itertext()) for span in spans] if spans else ["".join(element.itertext())]
        if not any(piece.strip() for piece in pieces):
            problems.append(f"a text at {x:.0f},{y:.0f} has no words to measure")
        for index, words in enumerate(pieces):
            w = width(font, words, size)
            left = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
            top = y + index * size * 1.15 - size * 0.8
            box = (left, top, left + w, top + size * 1.05)
            boxes.append((words, box))
            if box[0] < 0 or box[2] > WIDTH or box[1] < 0 or box[3] > HEIGHT:
                problems.append(f"{words!r} runs off the drawing")
    for number, (first, a) in enumerate(boxes):
        for second, b in boxes[number + 1:]:
            if a[0] < b[2] + 2 and b[0] < a[2] + 2 and a[1] < b[3] and b[1] < a[3]:
                problems.append(f"{first!r} touches {second!r}")
    # the words that stand inside the case, and the one inside the oval of the arrow keys
    for words in (panel["name_plate"], panel["under_screen"]):
        if width(bold, words, LEAST) > W - 16:
            problems.append(f"{words!r} is wider than the case")
    for piece in (panel["keys"]["MENU"] if isinstance(panel["keys"]["MENU"], list) else [panel["keys"]["MENU"]]):
        if width(bold, piece, LEAST) > 2 * 0.15 * W - 8:
            problems.append(f"{piece!r} is wider than the oval round MENU")
    # the words of a key lie inside the key
    lines = lambda value: value if isinstance(value, list) else [value]  # noqa: E731
    for name, legend in panel["keys"].items():
        if name == "MENU":  # it stands in the oval, checked above
            continue
        for piece in lines(legend):
            if width(bold, piece, LEAST) > 0.160 * W - 6:
                problems.append(f"key {name}: {piece!r} is wider than its key")
        if len(lines(legend)) * LEAST * 1.15 > 0.062 * H - 3:
            problems.append(f"key {name}: {len(lines(legend))} lines do not fit its key")
    return problems


if __name__ == "__main__":
    name = next((a for a in sys.argv[1:] if not a.startswith("--")), "zt706s")
    board = yaml.safe_load((REPO / "boards" / f"{name}.yml").read_text())
    board.setdefault("id", name)
    out = REPO / "build" / f"front-{name}.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg(board))
    print(out)
    print(alt(board))
    if "--sizes" in sys.argv:
        print("type sizes, in units and in points on A4:", ", ".join(f"{u:g} = {pt} pt" for u, pt in sizes(board)))
    if "--fit" in sys.argv:
        problems = fit(board)
        print("fit:", "all words fit" if not problems else "\n  " + "\n  ".join(problems))
