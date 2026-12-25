#!/usr/bin/env python3
"""Our own drawings for the Wireless Module chapter: the link, the tips on the cell, and the four wires.

  python3 tools/wireless.py link          # checks every cited line, writes build/wireless-link.svg
  python3 tools/wireless.py tips          # likewise (reads the board file's `inside.cell`)
  python3 tools/wireless.py wires
  python3 tools/wireless.py all --fit     # all three, and measure every line of words in the page's typeface

What these draw, and how far they go (R28). Each drawing says what the section it stands in says, and nothing else:

  link   mods/wireless-pins: the two wires between the processor's PA13 and PA14 and the module, who sends on
         each, the levels they rest at, and how the instrument holds the two leads while the link is open and
         when it is closed. Not drawn: the programmer's use of the same leads, the speed negotiation, the frames.
  tips   mods/wireless-supply: where the second meter's two tips go on the loose cell, and where neither goes.
         Not drawn: the meter, its jacks and its setting (the steps of opening/cell-choice say them).
  wires  mods/wireless-wires: the four wires, as the project's two tables join them: the module's pins to the
         pads the wiki names. Not drawn: where the pads are on a board; nothing was wired by us.

Every fact of a drawing carries `cite`: the file and the line of the firmware's source, of the module's README
(under src/esp32 in the firmware's checkout) or of the wiki that states it, and a piece of text that must be on that
line. The checkout the manual is built against is read each time (check()), and the build stops when a cited line no
longer says what it was cited for: the firmware or the wiki moved, and whoever updates the pin reads the source again.
Facts about our own cell come from `inside.cell` in the board file, and the keys the drawing leans on are checked.
The shape of a button-top cell is general knowledge of makers' data sheets and is cited as such (`general`).

Like tools/front.py and tools/blocks.py this writes the SVG into the page itself ({{ wireless("name", "caption") }}),
with the typeface named on the <svg> root: WeasyPrint does not read a variable in font-family and sets the PDF in
DejaVu Sans otherwise. A caption names the kind of source in words, never its files (the project lead's rule): the files are in the section's sources line, and `source_files` lists them for a reader of this tool.
"""
import html
from pathlib import Path
import sys

import yaml

REPO = Path(__file__).resolve().parents[1]
WIDTH = 640
INK, MUTED, WASH, RULE, RED, GREEN = "#1c2430", "#566273", "#f3f5f8", "#9aa5b3", "#c0392b", "#1e7b4a"
RIM = "#d5dbe3"
BODY, SMALL, TITLE = 13, 12, 14.5   # sizes of type, in drawing units: the page scales a 640-wide drawing to its width
LINE = 1.22                         # line height, in sizes
FACE = "Atkinson Hyperlegible Next, sans-serif"


def S(path, line, words):
    """A cite: the file (relative to the firmware checkout, or "wiki:Page.md"), the line, and the text that must be on it."""
    return (path, line, words)


README = "src/esp32/README.md"
UART = "src/application/companion/uart.cpp"
PROTOCOL = "include/openosc/companion/protocol.hpp"
WIKI = "wiki:Mod-ESP32-C3-Wireless-Module.md"


class Canvas:
    """A drawing under construction: the SVG parts, and every line of words with the room it must fit in."""

    def __init__(self, height):
        self.height, self.parts, self.words = height, [], []

    def add(self, part):
        self.parts.append(part)

    def text(self, x, y, lines, size=BODY, anchor="start", weight=400, fill=INK, room=None):
        lines = lines if isinstance(lines, list) else [lines]
        spans = "".join(f'<tspan x="{x:.1f}" dy="{0 if index == 0 else size * LINE:.1f}">{html.escape(line)}</tspan>'
                        for index, line in enumerate(lines))
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
                 f'fill="{fill}">{spans}</text>')
        for line in lines:
            self.words.append((line, size, weight, x, anchor, room))

    def rect(self, x, y, w, h, fill=WASH, stroke=INK, width=1.5, rx=4, dash=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{width}"{dashed}/>')

    def path(self, d, stroke=INK, width=1.5, fill="none", dash=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" stroke-linejoin="round" '
                 f'stroke-linecap="round"{dashed}/>')

    def circle(self, x, y, r, fill=WASH, stroke=INK, width=1.5):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def arrow(self, x1, y, x2, colour=INK):
        """A horizontal wire; the head is at x2 (a plain wire when x2 is None)."""
        self.path(f"M{x1:.1f} {y:.1f} L{x2:.1f} {y:.1f}", stroke=colour, width=2)
        step = 9 if x2 > x1 else -9
        self.add(f'<polygon points="{x2:.1f},{y:.1f} {x2 - step:.1f},{y - 5:.1f} {x2 - step:.1f},{y + 5:.1f}" fill="{colour}"/>')

    def tick(self, x, y, colour=GREEN):
        self.path(f"M{x - 6:.1f} {y:.1f} L{x - 2:.1f} {y + 5:.1f} L{x + 6:.1f} {y - 6:.1f}", stroke=colour, width=2.4)

    def cross(self, x, y, colour=RED, size=5.5):
        self.path(f"M{x - size:.1f} {y - size:.1f} L{x + size:.1f} {y + size:.1f} M{x + size:.1f} {y - size:.1f} "
                  f"L{x - size:.1f} {y + size:.1f}", stroke=colour, width=2.4)

    def badge(self, x, y, number):
        self.circle(x, y, 9, fill="#ffffff", stroke=INK, width=1.4)
        self.text(x, y + 4.5, str(number), size=12, anchor="middle", weight=700)

    def card(self, x, y, w, h, title, sub=None):
        self.rect(x, y, w, h)
        self.text(x + 12, y + 22, title, size=TITLE, weight=700, room=w - 24)
        if sub:
            self.text(x + 12, y + 22 + SMALL * LINE + 2, sub, size=SMALL, fill=MUTED, room=w - 24)

    def svg(self):
        # The page's stylesheet sets the typeface of a drawing's text, and the browser applies it. WeasyPrint's drawing code
        # does not read a variable in font-family and would set the PDF in DejaVu Sans, which is wider: the attribute names the face.
        return (f'<svg xmlns="http://www.w3.org/2000/svg" font-family="{FACE}" viewBox="0 0 {WIDTH} {self.height}" '
                f'width="{WIDTH}" height="{self.height}">' + "".join(self.parts) + "</svg>")


# ---- 1. the link (mods/wireless-pins) ----------------------------------------------------------------------------------

LINK_CITES = [
    S(UART, 18, "PA13 receives ordinary UART polarity"),
    S(UART, 19, ("Tx = GPIO_PIN_14", "Rx = GPIO_PIN_13")),
    S(UART, 132, "wake(false)"),
    S(UART, 134, ("pin.Pin = Tx", "GPIO_MODE_OUTPUT_PP")),
    S(UART, 136, ("pin.Pin = Rx", "GPIO_MODE_INPUT", "GPIO_PULLUP")),
    S(UART, 175, ("GPIO_MODE_AF_PP", "GPIO_AF0_SWJ")),
    S(UART, 176, ("pin.Pin = Rx", "GPIO_PULLUP")),
    S(UART, 178, ("pin.Pin = Tx", "GPIO_PULLDOWN")),
    S(UART, 192, "GPIOA->BSRR = high ? Tx : TxReset"),
    S(README, 16, ("GPIO4", "GPIO13", "SWCLK / PA14", "Instrument TX and wake signal")),
    S(README, 17, ("GPIO3", "GPIO12", "SWDIO / PA13", "Companion TX")),
    S(README, 27, "leaves its TX pin as an input before the handshake and during sleep"),
    S(README, 29, ("The link starts at 500000 baud, 8N2, after each wake", "up to 4000000 baud",
                   "The PA14 wire idles low and a high pulse wakes the module")),
    S(PROTOCOL, 8, "Baud = 500000"),
    S(PROTOCOL, 9, "StopBits = 2"),
]


def link():
    left, right, top, w = 10, 416, 12, 214
    row_a, row_b, bottom = 70, 188, 318
    c = Canvas(bottom + 56)
    c.card(left, top, w, bottom - top, "The instrument", "its processor")
    c.card(right, top, w, bottom - top, "The module", "ESP32-C3 or ESP32-S3")
    for x in (left, right):
        c.path(f"M{x} {row_b} L{x + w} {row_b}", stroke=RULE, width=1)
    inner = w - 24
    # instrument side: the two leads, and how the instrument holds each
    for top_row, name, opened, closed in ((row_a, "PA14 (SWCLK)", ["link open: output,", "driven low"], ["link closed: back to", "SWD, with a pull-down"]),
                                          (row_b, "PA13 (SWDIO)", ["link open: input,", "with a pull-up"], ["link closed: back to", "SWD, with a pull-up"])):
        y = top_row + 24
        c.text(left + 12, y, name, weight=700, room=inner)
        c.text(left + 12, y + BODY * LINE, opened, size=SMALL, room=inner)
        c.text(left + 12, y + BODY * LINE + 2 * SMALL * LINE + 4, closed, size=SMALL, fill=MUTED, room=inner)
    # module side
    c.text(right + 12, row_a + 24, ["GPIO4 (C3)", "GPIO13 (S3)"], weight=700, room=inner)
    c.text(right + 12, row_a + 24 + 2 * BODY * LINE + 2, ["receives; a high", "pulse wakes it"], size=SMALL, room=inner)
    c.text(right + 12, row_b + 24, ["GPIO3 (C3)", "GPIO12 (S3)"], weight=700, room=inner)
    c.text(right + 12, row_b + 24 + 2 * BODY * LINE + 2, ["sends; an input before", "the first hello and", "while asleep"], size=SMALL, room=inner)
    # the two wires, with the level each rests at
    mid = (left + w + right) / 2
    x0, x1 = left + w + 44, right - 14
    high, low = 0, 18
    for top_row, words, direction, rest in ((row_a, "the instrument sends", 1, ["at rest: low; a high pulse", "wakes a sleeping module"]),
                                            (row_b, "the module sends", -1, ["at rest: high; the instrument's", "pull-up holds it while the", "module's pin is an input"])):
        wire = top_row + 36
        c.text(mid, wire - 12, words, size=SMALL, anchor="middle", weight=700, room=176)
        if direction == 1:
            c.arrow(left + w, wire, right)
        else:
            c.arrow(right, wire, left + w)
        y = wire + 22
        level = high if direction == 1 else low        # the level the line is not at, drawn dotted for reference
        if direction == 1:
            c.path(f"M{x0} {y + low} L{x0 + 22} {y + low} L{x0 + 22} {y + high} L{x0 + 44} {y + high} L{x0 + 44} {y + low} L{x1} {y + low}",
                   stroke=INK, width=1.8)
        else:
            c.path(f"M{x0} {y + high} L{x1} {y + high}", stroke=INK, width=1.8)
        c.path(f"M{x0} {y + level} L{x1} {y + level}", stroke=RULE, width=0.8, dash="2 3")
        c.text(x0 - 6, y + high + 4, "high", size=11, anchor="end", fill=MUTED, room=36)
        c.text(x0 - 6, y + low + 4, "low", size=11, anchor="end", fill=MUTED, room=36)
        c.text(mid, y + low + 19, rest, size=SMALL, anchor="middle", room=176)
    # the line format
    c.text(12, bottom + 24, "After each wake the link starts at 500 000 baud, with 8 data bits, no parity and 2 stop bits.",
           size=SMALL, room=WIDTH - 24)
    c.text(12, bottom + 24 + SMALL * LINE, "Both sides then agree on a speed of up to 4 000 000 baud. Levels only: no time scale.",
           size=SMALL, fill=MUTED, room=WIDTH - 24)
    return c


def link_alt():
    return ("A drawing of the two wires between the instrument's processor, on the left, and the Wireless Module, on the right. "
            "The top wire is the lead PA14, called SWCLK: the instrument sends on it, and it rests low; a high pulse wakes a "
            "sleeping module. It goes to GPIO4 of an ESP32-C3 or GPIO13 of an ESP32-S3. The bottom wire is the lead PA13, called "
            "SWDIO: the module sends on it, and the instrument's pull-up holds it high at rest. It comes from GPIO3 of an ESP32-C3 "
            "or GPIO12 of an ESP32-S3, an input before the first hello and while the module sleeps. While the link is open the "
            "instrument drives PA14 low and gives PA13 a pull-up; when it closes, both leads go back to the programming interface, "
            "PA14 with a pull-down and PA13 with a pull-up. The link starts at 500 000 baud, 8 data bits, no parity and 2 stop bits, "
            "and the two sides then agree on a speed of up to 4 000 000 baud.")


# ---- 2. the tips on the cell (mods/wireless-supply) ---------------------------------------------------------------------

# What our own cell is, from the board file: the keys the drawing leans on, and the piece of each that must still be there.
TIPS_BOARD = [("plus_cap", "button"), ("minus_end_look", "flat"), ("size", "18650")]
TIPS_GENERAL = ("makers' data sheets of button-top 18650 cells, in general: the rim around the button is the minus side "
                "(as opening/cell-choice says it)")


def probe(c, x_tip, y, direction, colour):
    """A meter probe with its tip at x_tip, lying along y and reaching away from the cell in `direction` (-1 left, 1 right)."""
    d = direction
    c.path(f"M{x_tip:.1f} {y} L{x_tip + d * 12:.1f} {y - 3.5} L{x_tip + d * 12:.1f} {y + 3.5} Z", stroke=colour, fill=colour, width=1)
    c.rect(min(x_tip + d * 12, x_tip + d * 52), y - 3.5, 40, 7, fill=colour, stroke=colour, width=1, rx=1)
    c.rect(min(x_tip + d * 52, x_tip + d * 82), y - 8, 30, 16, fill=colour, stroke=colour, width=1, rx=4)
    c.path(f"M{x_tip + d * 82:.1f} {y} L{x_tip + d * 92:.1f} {y}", stroke=colour, width=2)


def tips(board):
    c = Canvas(326)
    cell = board["inside"]["cell"]
    for key, piece in TIPS_BOARD:
        if piece not in str(cell.get(key, "")):
            raise SystemExit(f"wireless: tips: board.inside.cell.{key} no longer holds {piece!r}: the drawing leans on it")
    # the side view: the loose cell on a dry surface that is not metal, minus end at the left
    c.text(12, 24, "The loose cell, from the side", size=TITLE, weight=700, room=300)
    x0, x1, y0, y1 = 102, 302, 100, 156
    ym = (y0 + y1) / 2
    c.rect(x0 - 5, y0 + 3, 5, y1 - y0 - 6, fill=RIM, stroke=INK, width=1.3, rx=1)     # the flat minus end: bare metal
    c.rect(x0, y0, x1 - x0, y1 - y0, fill=WASH, rx=5)
    c.rect(x1, ym - 11, 13, 22, fill="#ffffff", stroke=INK, width=1.5, rx=2)          # the plus button, raised
    c.rect(x1 - 5, y0 + 1, 5, y1 - y0 - 2, fill=RIM, stroke=INK, width=1, rx=1)       # the rim, at the plus end of the can
    c.add(f'<rect x="{x0 - 40}" y="{y1 + 6}" width="{x1 - x0 + 80}" height="5" fill="{RIM}" stroke="none"/>')
    c.text((x0 + x1) / 2, y1 + 30, "on a dry surface that is not metal", size=SMALL, anchor="middle", fill=MUTED, room=240)
    probe(c, x0 - 7, ym, -1, INK)
    probe(c, x1 + 15, ym, 1, RED)
    c.badge(x0 - 46, ym - 22, 1)
    c.badge(x1 + 52, ym - 22, 2)
    c.text(x0 - 5, y0 - 14, "flat minus end", size=SMALL, anchor="middle", room=110)
    c.path(f"M{x0 - 3} {y0 - 10} L{x0 - 3} {y0 + 2}", stroke=MUTED, width=1)
    c.text(x1 - 3, y0 - 28, "rim", size=SMALL, anchor="middle", room=50)
    c.path(f"M{x1 - 3} {y0 - 24} L{x1 - 3} {y0 + 1}", stroke=MUTED, width=1)
    c.text(x1 + 16, y0 - 14, "plus button", size=SMALL, anchor="start", room=90)
    c.path(f"M{x1 + 8} {y0 - 10} L{x1 + 8} {ym - 12}", stroke=MUTED, width=1)
    # the plus end seen from the front: the button inside the rim
    cx, cy = 540, 118
    c.text(cx, 24, "The plus end, from the front", size=TITLE, weight=700, anchor="middle", room=220)
    c.circle(cx, cy, 60, fill=RIM)
    c.circle(cx, cy, 45, fill="#ffffff", stroke=RULE, width=1)
    c.circle(cx, cy, 30, fill="#ffffff")
    c.text(cx, cy + 4, "button", size=SMALL, anchor="middle", room=56)
    c.text(cx + 65, cy + 4, "rim", size=SMALL, anchor="start", room=36)
    c.cross(cx + 37, cy - 37, size=5)                                                 # a tip on the rim
    c.path(f"M{cx - 25:.1f} {cy + 15:.1f} L{cx - 47:.1f} {cy + 35:.1f}", stroke=RED, width=5)  # a tip across both
    c.cross(cx - 36, cy + 25, colour="#ffffff", size=3.2)
    # what each tip may touch
    y = 224
    c.tick(22, y - 4)
    c.text(40, y, "Black tip first, on the flat minus end; then the red tip, on the flat top of the button.", size=BODY,
           room=WIDTH - 52)
    c.cross(22, y + 22)
    c.text(40, y + 26, "Neither tip on the rim around the button: the rim is the minus side.", size=BODY, room=WIDTH - 52)
    c.cross(22, y + 48)
    c.text(40, y + 52, "One tip touching the button and the rim together shorts the cell.", size=BODY, room=WIDTH - 52)
    c.text(12, y + 80, ["Not to scale. The meter, its jacks and its setting are in the steps; the drawing shows",
                        "the two tips and the start of each lead."], size=SMALL, fill=MUTED, room=WIDTH - 24)
    return c


def tips_alt():
    return ("A drawing of the loose cell with the second meter's two tips, in two views. On the left, from the side: the cell lies on "
            "a dry surface that is not metal, with its flat bare minus end on the left and its raised plus button on the right. "
            "The black tip, marked 1, touches the flat minus end first; the red tip, marked 2, touches the flat top of the button. "
            "The rim around the button is marked. On the right, the plus end from the front: the button in the middle, the rim as a ring "
            "around it, with a cross on the rim. Below: neither tip goes on the rim, because the rim is the minus side, and one tip "
            "touching the button and the rim together shorts the cell.")


# ---- 3. the four wires (mods/wireless-wires) ---------------------------------------------------------------------------

WIRES_CITES = [
    S(README, 16, ("GPIO4", "GPIO13", "SWCLK / PA14", "Instrument TX and wake signal")),
    S(README, 17, ("GPIO3", "GPIO12", "SWDIO / PA13", "Companion TX")),
    S(README, 18, ("3V3", "VDD", "Power from the instrument")),
    S(README, 19, ("GND", "Common signal ground")),
    S(WIKI, 80, "connect only one power input"),
    S(WIKI, 84, ("3V3", "or 5V", "VDD", "Add-on power")),
    S(WIKI, 85, ("GPIO4", "SWCLK / TCK (PA14)", "Instrument TX and module wake")),
    S(WIKI, 86, ("GPIO3", "SWDIO / TMS (PA13)", "Module TX")),
    S(WIKI, 87, ("GND", "GND")),
    S(WIKI, 101, ("B+", "VIN", "Add-on power")),
    S(WIKI, 102, ("GND", "GND")),
    S(WIKI, 103, ("GPIO12", "TMS / SWDIO (PA13)", "Module TX")),
    S(WIKI, 104, ("GPIO13", "TCK / SWCLK (PA14)", "Instrument TX and module wake")),
]


def wires():
    left, right, w, top = 10, 410, 220, 12
    bounds = (64, 116, 168, 234, 274)          # the four rows, and the bottom of the cards
    c = Canvas(bounds[-1] + 50)
    c.card(left, top, w, bounds[-1] - top, "The instrument", "the pads, as the wiki names them")
    c.card(right, top, w, bounds[-1] - top, "The module", "ESP32-S3 or ESP32-C3")
    rows = [  # what the instrument's side says, what the module's side says, what the wire carries, which way
        (["TCK (SWCLK)", "lead PA14"], ["S3: GPIO13", "C3: GPIO4"], ["the instrument sends,", "and wakes the module"], 1),
        (["TMS (SWDIO)", "lead PA13"], ["S3: GPIO12", "C3: GPIO3"], ["the module sends"], -1),
        (["VIN (S3 table)", "VDD (C3 table)"], ["S3: B+ in the wiki,", "3V3 in the README", "C3: 3V3 or 5V"], ["power for the module"], 1),
        (["GND"], ["S3 and C3: GND"], ["ground"], 0),
    ]
    mid = (left + w + right) / 2

    def centred(x, lines, centre, size, weight=400):
        first = centre - (len(lines) - 1) * size * LINE / 2 + size * 0.35
        c.text(x, first, lines, size=size, weight=weight, room=w - 20)

    for index, (pad, module, carries, way) in enumerate(rows):
        a, b = bounds[index], bounds[index + 1]
        y = (a + b) / 2
        if index:
            for x in (left, right):
                c.path(f"M{x} {a} L{x + w} {a}", stroke=RULE, width=1)
        centred(left + 12, pad, y, BODY, 700)
        centred(right + 12, module, y, SMALL if len(module) > 2 else BODY)
        if way == 1:
            c.arrow(left + w, y, right)
        elif way == -1:
            c.arrow(right, y, left + w)
        else:
            c.path(f"M{left + w} {y} L{right} {y}", width=2)
        c.text(mid, y - 8 - (len(carries) - 1) * SMALL * LINE, carries, size=SMALL, anchor="middle", room=right - left - w - 12)
    c.text(12, bounds[-1] + 24, "One supply wire only: no other supply pin of the module is wired (the wiki's rule).",
           size=SMALL, room=WIDTH - 24)
    c.text(12, bounds[-1] + 24 + SMALL * LINE, "The project's two tables, joined as they give them. We have wired none of it.", size=SMALL,
           fill=MUTED, room=WIDTH - 24)
    return c


def wires_alt():
    return ("A drawing of the four wires between the instrument's pads, on the left, and the Wireless Module, on the right. "
            "First, from the instrument to the module: the instrument sends and wakes the module, on the pad TCK, also called SWCLK, "
            "the processor's lead PA14, to GPIO13 of an ESP32-S3 or GPIO4 of an ESP32-C3. Second, from the module to the instrument: "
            "the module sends, from GPIO12 of an S3 or GPIO3 of a C3, to the pad TMS, also called SWDIO, the lead PA13. Third, "
            "power for the module, from the pad the wiki's S3 table calls VIN and its C3 table calls VDD, to B+ on the S3 in the wiki's "
            "table (the README says 3V3), or to 3V3 or 5V on the C3. Fourth, ground to ground. No second supply pin of the module is wired.")


FIGURES = {"link": (link, link_alt, LINK_CITES), "tips": (tips, tips_alt, []), "wires": (wires, wires_alt, WIRES_CITES)}


# ---- the check, the words, the fit -------------------------------------------------------------------------------------

def draw(name, board):
    maker = FIGURES[name][0]
    return (maker(board) if name == "tips" else maker())


def svg(name, board=None):
    return draw(name, board).svg()


def alt(name, board=None):
    return FIGURES[name][1]()


def cites(name):
    return FIGURES[name][2]


def source_files(name):
    """The files the drawing rests on, as the caption names them: the source's, then the wiki's."""
    names = []
    for path, _, _ in cites(name):
        text = path.removeprefix("wiki:") if path.startswith("wiki:") else path if path == README else Path(path).name
        names.append(("wiki: " if path.startswith("wiki:") else "") + text)
    if name == "tips":
        names.append("the cell's entry in the board file")
    return list(dict.fromkeys(sorted(names, key=lambda item: (item.startswith("wiki"), item))))


def check(name, firmware, wiki):
    """Each cited line must say what it is cited for. A mismatch stops the build: the source changed."""
    problems, lines = [], {}
    for path, number, words in cites(name):
        place = (wiki / path.removeprefix("wiki:")) if path.startswith("wiki:") else (firmware / path)
        if place not in lines:
            lines[place] = place.read_text(errors="replace").split("\n") if place.exists() else None
        if lines[place] is None:
            problems.append(f"{path}: the file is not in the checkout")
            continue
        if not 1 <= number <= len(lines[place]):
            problems.append(f"{path}:{number}: the file has {len(lines[place])} lines")
            continue
        pieces = [words] if isinstance(words, str) else list(words)
        missing = [piece for piece in pieces if piece not in lines[place][number - 1]]
        if missing:
            problems.append(f"{path}:{number}: no longer reads {missing!r}; it reads: {lines[place][number - 1].strip()[:90]!r}")
    if problems:
        raise SystemExit("wireless: the source no longer says what tools/wireless.py cites it for; read it again, move the cite, "
                         "and check the words of the drawing:\n  " + "\n  ".join(problems))


def fit(name, board=None):
    """Measure every line of words against the room it was given and against the drawing's edges, in Atkinson Hyperlegible
    Next. Needs Pillow and the fonts that tools/fonts.py fetches; says so and stops when it has neither."""
    try:
        from PIL import ImageFont
    except ImportError:
        raise SystemExit("wireless --fit: Pillow is not installed")
    fonts = REPO / "build" / "fonts"
    try:
        regular = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Regular.ttf"), 100)
        bold = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Bold.ttf"), 100)
    except OSError:
        raise SystemExit("wireless --fit: the fonts are not in build/fonts (python3 tools/fonts.py fetches them)")
    problems = []
    for words, size, weight, x, anchor, room in draw(name, board).words:
        if not words:
            continue
        width = (bold if weight >= 600 else regular).getlength(words) * size / 100
        left = x if anchor == "start" else x - width / 2 if anchor == "middle" else x - width
        if left < 3 or left + width > WIDTH - 3:
            problems.append(f"{name}: {words!r} runs off the drawing ({left:.0f} to {left + width:.0f} of {WIDTH})")
        if room is not None and width > room:
            problems.append(f"{name}: {width:.0f} > {room:.0f}: {words!r}")
    return problems


if __name__ == "__main__":
    args = sys.argv[1:]
    wanted = next((a for a in args if not a.startswith("--")), "all")
    names = list(FIGURES) if wanted == "all" else [wanted]
    import openosc

    board = yaml.safe_load((REPO / "boards" / "zt706s.yml").read_text())
    board.setdefault("id", "zt706s")
    out = REPO / "build"
    out.mkdir(exist_ok=True)
    for name in names:
        check(name, openosc.root(), openosc.wiki())
        target = out / f"wireless-{name}.svg"
        target.write_text(svg(name, board))
        print(target)
        print(alt(name, board))
        print(", ".join(source_files(name)))
        if "--fit" in args:
            problems = fit(name, board)
            print("fit:", "all words fit" if not problems else "\n  " + "\n  ".join(problems))
