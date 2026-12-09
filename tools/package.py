#!/usr/bin/env python3
"""Our own drawing of the processor's package, to find lead 1 and count the leads from it.

  python3 tools/package.py zt706s      # writes build/package-zt706s.svg

What this draws, and how far it goes (R28). The package is drawn as the firmware says it is built (a 100-lead
package, `openosc/boards/zt706s.json`: stm32h7b0vbt6) and as we saw it on one board: 25 leads on each side, seen
from above, turned as in our photograph of the processor (`photo` of the part `processor` in the board file, 4086),
so that the reader can lay the drawing beside that picture. The three marks at one corner and the mark that is not
lead 1 come from `lead1_marks` and `lead1_not` of that part; the can beside the first row is the part `crystal-25`,
with its marking from the board file. The lead numbers are ST's for the 100-lead package (DS13196 Rev 7, Table 7):
lead 1 at the marked corner, the count running anticlockwise as seen from above. No lead was tied to anything with
a meter (`lead1_measured`), and the caption says so.

Like tools/blocks.py this writes the SVG into the page itself ({{ package("caption") }}), where it takes the page's
typeface. Only for a board whose processor has its lead 1 marks in the board file.
"""
import html
from pathlib import Path
import sys

import yaml

from front import INK, MUTED, RED, RULE, WASH, text

REPO = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 660, 500
SIDE = 26 * 9.0               # the package's body: 25 leads at a 9-unit pitch, with room at the corners
LEADS = 25                    # on each side (100 in all, the firmware's variant)
PITCH = 9.0
LEAD_LONG, LEAD_WIDE = 15.0, 4.6
CUT = 16.0                    # the cut corner
X0, Y0 = 150.0, 130.0         # top left corner of the body


def parts(board):
    return {part["id"]: part for part in board["inside"]["parts"]}


def facts(board):
    """The processor's and the can's entries, checked: the drawing has nothing to stand on without them."""
    found = parts(board)
    cpu, can = found.get("processor"), found.get("crystal-25")
    if cpu is None or can is None:
        raise SystemExit("package.py: the board file needs the parts `processor` and `crystal-25`")
    for key in ("lead1_marks", "lead1_where", "lead1_count", "lead1_not", "lead1_measured", "photo"):
        if key not in cpu:
            raise SystemExit(f"package.py: the part `processor` has no `{key}` in the board file")
    if len(cpu["lead1_marks"]) != 3:
        raise SystemExit("package.py: the drawing shows three marks at the corner; `lead1_marks` lists "
                         f"{len(cpu['lead1_marks'])}")
    return cpu, can


def leads():
    """(number, x, y, horizontal) for each of the 100 leads, the body's top left at (X0, Y0). Seen from above,
    turned as in photograph 4086: lead 1 is the right-hand end of the top row; 1 to 25 run right to left along the
    top, 26 to 50 down the left side, 51 to 75 left to right along the bottom, 76 to 100 up the right side."""
    first = (SIDE - (LEADS - 1) * PITCH) / 2
    out = []
    for i in range(LEADS):
        offset = first + i * PITCH
        out.append((1 + i, X0 + SIDE - offset, Y0 - LEAD_LONG / 2, False))            # top, right to left
        out.append((26 + i, X0 - LEAD_LONG / 2, Y0 + offset, True))                     # left, top to bottom
        out.append((51 + i, X0 + offset, Y0 + SIDE + LEAD_LONG / 2, False))             # bottom, left to right
        out.append((76 + i, X0 + SIDE + LEAD_LONG / 2, Y0 + SIDE - offset, True))       # right, bottom to top
    return sorted(out)


CORNERS = (1, 25, 26, 50, 51, 75, 76, 100)


def number_at(number, x, y, horizontal):
    """Where a corner number sits: beyond the lead's tip, away from the body."""
    gap = LEAD_LONG / 2 + 12
    if not horizontal:
        return (x, y - gap - 2, "middle") if y < Y0 else (x, y + gap + 10, "middle")
    return (x - gap, y + 4, "end") if x < X0 else (x + gap, y + 4, "start")


def svg(board, marked=()):
    """marked: lead numbers drawn in red, named in the legend (a section that is about those leads)."""
    cpu, can = facts(board)
    marked = sorted(set(int(n) for n in marked))
    # font-family on the root: WeasyPrint does not read the stylesheet's var(--sans) for an SVG, and a browser still
    # takes the stylesheet's rule (senior-b's finding, job 8).
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible Next, sans-serif" '
           f'viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">']
    # The board around the package, as a wash, so that the printed dot can be drawn white on it.
    out.append(f'<rect x="20" y="20" width="{WIDTH - 40}" height="{HEIGHT - 90}" rx="8" fill="{WASH}" stroke="{RULE}" stroke-width="1"/>')
    # The can beside the middle of the first row (the row that starts at lead 1).
    cw, ch = 74, 36
    cx, cy = X0 + SIDE / 2 - cw / 2, Y0 - LEAD_LONG - 30 - ch
    out.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw}" height="{ch}" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>')
    out.append(text(cx + cw / 2, cy + ch / 2 + 4, can["marking"], size=10, weight=700))
    out.append(text(cx + cw / 2, cy - 8, "a small metal can", size=10, fill=MUTED))
    # The leads.
    for number, x, y, horizontal in leads():
        w, h = (LEAD_LONG, LEAD_WIDE) if horizontal else (LEAD_WIDE, LEAD_LONG)
        fill = RED if number in marked else INK if number == 1 else "#ffffff"
        out.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
                   f'stroke="{INK}" stroke-width="0.8"/>')
    # The body, with the marked corner (top right) cut off.
    b = [(X0, Y0), (X0 + SIDE - CUT, Y0), (X0 + SIDE, Y0 + CUT), (X0 + SIDE, Y0 + SIDE), (X0, Y0 + SIDE)]
    out.append('<polygon points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in b) +
               f'" fill="#d7dde5" stroke="{INK}" stroke-width="2"/>')
    # The small round dent just inside the marked corner, and the larger, shallower mark at the opposite corner.
    out.append(f'<circle cx="{X0 + SIDE - 30:.1f}" cy="{Y0 + 30:.1f}" r="6" fill="{INK}"/>')
    out.append(f'<circle cx="{X0 + 34:.1f}" cy="{Y0 + SIDE - 34:.1f}" r="12" fill="none" stroke="{MUTED}" '
               f'stroke-width="1.2" stroke-dasharray="3 3"/>')
    # The dot printed on the board, outside the marked corner.
    dx, dy = X0 + SIDE + 22, Y0 - 22
    out.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>')
    # The corner numbers.
    for number, x, y, horizontal in leads():
        if number in CORNERS:
            nx, ny, anchor = number_at(number, x, y, horizontal)
            words = "lead 1" if number == 1 else str(number)
            out.append(text(nx, ny, words, size=11, anchor=anchor, weight=700 if number == 1 else 400))
    # Which way the count runs: along the first row, away from the marked corner.
    ay = Y0 + 58
    out.append(f'<line x1="{X0 + SIDE - 56:.1f}" y1="{ay:.1f}" x2="{X0 + 70:.1f}" y2="{ay:.1f}" stroke="{INK}" stroke-width="1.4"/>')
    out.append(f'<polygon points="{X0 + 62:.1f},{ay:.1f} {X0 + 72:.1f},{ay - 4:.1f} {X0 + 72:.1f},{ay + 4:.1f}" fill="{INK}"/>')
    out.append(text(X0 + SIDE / 2, ay + 18, ["the count runs this way,", "then on round the package"], size=10, fill=INK))
    # Labels for the marks, outside the body, with leader lines.
    lx = X0 + SIDE + 60
    labels = [
        (dy - 4, (dx, dy), ["a dot printed on the board"]),
        (Y0 + 50, (X0 + SIDE - CUT / 2 + 2, Y0 + CUT / 2), ["the corner cut off"]),
        (Y0 + 100, (X0 + SIDE - 24, Y0 + 30), ["a small round dent", "in the package's face"]),
    ]
    for ly, (px, py), words in labels:
        out.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx - 4:.1f}" y2="{ly - 4:.1f}" stroke="{MUTED}" stroke-width="0.9"/>')
        out.append(text(lx, ly, words, size=10, anchor="start"))
    out.append(text(X0 + 54, Y0 + SIDE - 38, ["a larger, shallower", "mark: not lead 1"], size=10, anchor="start", fill=MUTED))
    # The legend under the board.
    top = HEIGHT - 40
    out.append(f'<line x1="20" y1="{top - 14}" x2="{WIDTH - 20}" y2="{top - 14}" stroke="{RULE}" stroke-width="1"/>')
    legend = [f"Seen from above, turned as in our photograph {cpu['photo']}. Lead 1 is drawn filled.",
              "Numbers: ST's for the 100-lead package. No lead was checked with a meter."]
    if marked:
        legend[0] += f" Drawn in red: {said(marked)}."
    out.append(text(20, top, legend, size=10.5, anchor="start", fill=MUTED))
    out.append("</svg>")
    return "".join(out)


def said(numbers):
    words = [str(n) for n in numbers]
    lead = "lead " if len(words) == 1 else "leads "
    return lead + (words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1])


def alt(board, marked=()):
    cpu, can = facts(board)
    marked = sorted(set(int(n) for n in marked))
    extra = f" {said(marked)[0].upper()}{said(marked)[1:]} are drawn in red." if len(marked) > 1 else (f" Lead {marked[0]} is drawn in red." if marked else "")
    return (f"A drawing of the processor's package seen from above, turned as in our photograph {cpu['photo']}: a "
            "square with 25 leads on each side. At the top right corner there are three marks: a dot printed on the "
            "board outside the package, a small round dent in the package's face just inside the corner, and the "
            f"corner itself cut off. A small metal can marked {can['marking']} sits above the middle of the top row. "
            "Lead 1 is the right-hand end of the top row. Leads 1 to 25 run right to left along the top, 26 to 50 "
            "down the left side, 51 to 75 left to right along the bottom, and 76 to 100 up the right side. A larger, "
            "shallower round mark at the bottom left corner is not the mark of lead 1. The numbers are ST's for the "
            "100-lead package; no lead was checked with a meter." + extra)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "zt706s"
    board = yaml.safe_load((REPO / "boards" / f"{name}.yml").read_text())
    out = REPO / "build" / f"package-{name}.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg(board))
    print(out)
