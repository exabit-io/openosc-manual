#!/usr/bin/env python3
"""Drawings of the part "Electronics from the beginning" (job 9): curves worked out from a formula, scales, parts
as they look beside their symbols. Our own drawings, in the page's typeface (like tools/front.py).

  python3 tools/figures.py              # writes every drawing to build/figures/<id>.svg, to look at
  python3 tools/figures.py --list       # the ids, and which are still to be drawn

A section shows one with {{ figure("id", "Caption.") }}. The words for a reader who cannot see it are `alt` in
course/figures.yml. Every number a drawing shows comes from data: the worked examples of course/examples.yml
(tools/course.py), the parts of circuits/parts.yml. A curve is computed from its formula and its caption says so;
no point is read off anybody's printed graph (project lead, RULINGS-1.md).

An id that course/figures.yml lists but this file cannot draw yet prints a marked placeholder, and the build with
--release fails on it: a placeholder never reaches a published edition.
"""
import html
import math
from pathlib import Path
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import course  # noqa: E402
import maths  # noqa: E402
from circuits import eng  # noqa: E402
from front import INK, MUTED, RED, RULE, WASH, text  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
BLUE = "#2f6db5"


def frame(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}">' + "".join(body) + "</svg>")


def line(x1, y1, x2, y2, colour=INK, width=1.2, dash=None):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" stroke-width="{width}"{extra}/>'


def path(points, colour=INK, width=1.8):
    d = " ".join(("M" if i == 0 else "L") + f"{x:.1f},{y:.1f}" for i, (x, y) in enumerate(points))
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'


def vertical(x, y, words, size=10.5):
    """An axis title written upward along the axis."""
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate(-90)">' + text(0, 0, words, size=size) + "</g>"


# ---- curves from a formula ------------------------------------------------------------------------------

def curve(ex, charging):
    """A capacitor charging (1 - e^(-t/τ)) or emptying (e^(-t/τ)) through a resistor, from 0 to five time
    constants, with the time constant marked. τ comes from the example tau-rc."""
    tau = ex["tau-rc"]
    w, h, left, top, pw, ph = 560, 322, 70, 24, 450, 210
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    for k in range(0, 6):
        x = left + pw * k / 5
        body.append(line(x, top + ph, x, top + ph + 5))
        label = "0" if k == 0 else ("τ" if k == 1 else f"{k}τ")
        body.append(text(x, top + ph + 18, label, size=11))
    for share, label in ((0, "0"), (1, "the full voltage")):
        y = top + ph * (1 - share)
        body.append(line(left - 5, y, left, y))
        body.append(text(left - 8, y + 4, label if share == 0 else "full", size=10, anchor="end"))
    points = []
    for i in range(0, 201):
        t = 5 * i / 200
        v = 1 - math.exp(-t) if charging else math.exp(-t)
        points.append((left + pw * t / 5, top + ph * (1 - v)))
    body.append(path(points, BLUE, 2.2))
    mark = 1 - math.exp(-1) if charging else math.exp(-1)
    x1, y1 = left + pw / 5, top + ph * (1 - mark)
    body.append(line(left, y1, x1, y1, MUTED, 1, "4 3"))
    body.append(line(x1, y1, x1, top + ph, MUTED, 1, "4 3"))
    share = tau["share_one"] if charging else tau["left_one"]
    # Left of the dashed line the label is longer than the room between it and the axis, and ran through the axis.
    # It stands right of the upright dashed line: under the level line when the capacitor charges (the curve is
    # above it there), over it when the capacitor empties (the curve is below).
    if charging:
        body.append(text(x1 + 8, y1 + 16, f"{share} after one time constant", size=10, anchor="start", fill=MUTED))
    else:
        body.append(text(x1 + 8, y1 - 8, f"{share} after one time constant", size=10, anchor="start", fill=MUTED))
    # The time constant is a formula, so it is set as mathematics (maths.placed), under the axis' name.
    body.append(text(left + pw / 2, h - 28, "time, in time constants", size=10.5))
    formula = (r"\tau = RC = " + maths.tex(tau["ohms"]) + r" \cdot " + maths.tex(tau["farads"]) + " = " + maths.tex(tau["tau"]))
    body.append(maths.placed(formula, left + pw / 2, h - 8, 12, "middle", INK)[0])
    body.append(vertical(22, top + ph / 2, "voltage"))
    return frame(w, h, body)


def ohm_line(ex):
    """The voltage across 1 kΩ and across 10 kΩ against the current through them, V = I × R, from zero to the
    battery's voltage (examples ohm-loop and ohm-loop-10k). The larger resistance is the steeper line."""
    a, b = ex["ohm-loop"], ex["ohm-loop-10k"]
    vmax, imax = a["volts_value"], a["current_value"]
    w, h, left, top, pw, ph = 560, 300, 80, 20, 430, 220
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    for k in range(0, 4):
        x = left + pw * k / 3
        body.append(line(x, top + ph, x, top + ph + 5))
        body.append(text(x, top + ph + 18, eng(imax * k / 3, "A"), size=10))
    for k in range(0, 4):
        y = top + ph * (1 - k / 3)
        body.append(line(left - 5, y, left, y))
        body.append(text(left - 8, y + 4, eng(vmax * k / 3, "V"), size=10, anchor="end"))
    for entry, colour, side in ((a, BLUE, "below"), (b, RED, "right")):
        end = entry["current_value"] / imax  # where the line reaches the battery's voltage, as a share of the axis
        body.append(path([(left, top + ph), (left + pw * end, top)], colour, 2.2))
        if side == "below":
            body.append(text(left + pw * 0.62 + 12, top + ph * 0.50, entry["ohms"], size=11, anchor="start", fill=colour))
        else:
            body.append(text(left + pw * end + 8, top + 14, entry["ohms"], size=11, anchor="start", fill=colour))
    body.append(f'<circle cx="{left + pw:.1f}" cy="{top:.1f}" r="4" fill="{BLUE}"/>')
    body.append(text(left + pw - 8, top + ph * 0.74, f"{a['current']} through {a['ohms']}: {a['volts']}", size=10,
                     anchor="end", fill=MUTED))
    body.append(text(left + pw / 2, h - 8, "current through the resistor", size=10.5))
    body.append(vertical(18, top + ph / 2, "voltage across it"))
    return frame(w, h, body)


def tolerance_band(ex):
    """A marked value, the band its tolerance allows, and a reading inside it (example tol-10k)."""
    t = ex["tol-10k"]
    w, h, left, pw, y = 560, 130, 60, 440, 62
    lo, hi, val = t["low_value"], t["high_value"], (t["low_value"] + t["high_value"]) / 2
    span_lo, span_hi = val - 2.2 * (val - lo), val + 2.2 * (hi - val)

    def x(v):
        return left + pw * (v - span_lo) / (span_hi - span_lo)
    body = [line(left, y, left + pw, y, MUTED, 1.2)]
    body.append(f'<rect x="{x(lo):.1f}" y="{y - 14:.1f}" width="{x(hi) - x(lo):.1f}" height="28" fill="{WASH}" '
                f'stroke="{BLUE}" stroke-width="1.4"/>')
    for v, label in ((lo, t["low"]), (val, t["value"]), (hi, t["high"])):
        body.append(line(x(v), y - 18, x(v), y + 18, INK if v == val else BLUE, 1.4))
        body.append(text(x(v), y + 34, label, size=11))
    body.append(text(x(val), y - 24, f"marked {t['value']}, {t['tolerance']}", size=11))
    reading = val + 0.45 * (hi - val)
    body.append(f'<path d="M{x(reading):.1f},{y - 4:.1f} l-6,-12 h12 z" fill="{RED}"/>')
    body.append(text(x(hi) + 8, y - 8, "a reading", size=10, anchor="start", fill=RED))
    body.append(text(left + pw / 2, h - 6, "a reading inside the band agrees with the marking", size=10.5, fill=MUTED))
    return frame(w, h, body)


def prefix_scale(ex):
    """The prefixes from pico to mega, each a thousand times the last, as powers of ten."""
    rows = [("p", "pico", -12), ("n", "nano", -9), ("µ", "micro", -6), ("m", "milli", -3), ("", "(none)", 0),
            ("k", "kilo", 3), ("M", "mega", 6)]
    w, h, left, step = 600, 130, 50, 83
    body = [line(left - 10, 64, left + step * 6 + 10, 64, RULE, 1.2)]
    for i, (sign, name, power) in enumerate(rows):
        x = left + step * i
        body.append(line(x, 58, x, 70, INK, 1.4))
        body.append(text(x, 46, sign or "1", size=16, weight=700))
        body.append(text(x, 88, name, size=10.5))
        body.append(text(x, 106, f"10^{power}" if power else "10^0", size=10, fill=MUTED))
    body.append(text(w / 2, 124, "each step is a thousand times the one before", size=10, fill=MUTED))
    return frame(w, h, body)


# ---- parts as they look ---------------------------------------------------------------------------------

# IEC 60062: the colour of each digit, the multiplier and the tolerance bands of a leaded resistor.
DIGIT_COLOURS = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
PAINT = {"black": "#1b1b1b", "brown": "#7a4a22", "red": "#c62828", "orange": "#ef7d00", "yellow": "#f4d03f",
         "green": "#2e8b57", "blue": "#1f5fbf", "violet": "#7b3fa0", "grey": "#8c8c8c", "white": "#f7f7f7",
         "gold": "#c9a227", "silver": "#c0c0c0"}
TOLERANCE_COLOUR = {0.01: "brown", 0.02: "red", 0.05: "gold", 0.1: "silver"}


def bands(value, tolerance, digits=3):
    """The bands of a resistor of this value: `digits` significant digits, the multiplier, the tolerance."""
    exponent = int(math.floor(math.log10(value))) - (digits - 1)
    significant = round(value / 10 ** exponent)
    colours = [DIGIT_COLOURS[int(c)] for c in f"{significant:0{digits}d}"]
    colours.append(DIGIT_COLOURS[exponent] if exponent >= 0 else {-1: "gold", -2: "silver"}[exponent])
    colours.append(TOLERANCE_COLOUR[tolerance])
    return colours


def resistor_bands(part, tolerance):
    def draw(ex):
        parts = yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]
        value = parts[part]["value"]
        colours = bands(value, tolerance)
        w, h, mid = 560, 200, 100
        body = [line(20, mid, 140, mid, MUTED, 3), line(420, mid, 540, mid, MUTED, 3)]
        body.append(f'<rect x="140" y="{mid - 22}" width="280" height="44" rx="20" fill="#d9c7a1" stroke="{INK}" stroke-width="1.4"/>')
        xs = [180, 222, 264, 306, 380]
        for x, colour in zip(xs, colours):
            body.append(f'<rect x="{x - 8}" y="{mid - 22}" width="16" height="44" fill="{PAINT[colour]}" stroke="{INK}" stroke-width="0.6"/>')
        names = ["first digit", "second digit", "third digit", "multiplier", "tolerance"]
        for i, (x, colour, name) in enumerate(zip(xs, colours, names)):
            if i % 2 == 0:
                body.append(line(x, mid + 24, x, mid + 40, RULE, 0.8))
                body.append(text(x, mid + 54, [colour, name], size=9.5))
            else:
                body.append(line(x, mid - 24, x, mid - 40, RULE, 0.8))
                body.append(text(x, mid - 58, [colour, name], size=9.5))
        body.append(text(w / 2, 18, f"{parts[part]['text']}, {round(tolerance * 100)} %", size=12, weight=700))
        return frame(w, h, body)
    return draw


DRAWINGS = {
    "charge-curve": lambda ex: curve(ex, True),
    "discharge-curve": lambda ex: curve(ex, False),
    "ohm-line": ohm_line,
    "tolerance-band": tolerance_band,
    "prefix-scale": prefix_scale,
    "bands-1k": resistor_bands("r-1k", 0.01),
    "bands-10k": resistor_bands("r-10k", 0.01),
    "bands-100k": resistor_bands("r-100k", 0.01),
}


# ---- circuit drawings and parts beside their symbols ----------------------------------------------------

def _schematic(build):
    """A schemdraw drawing in the style of tools/circuits.py, as (svg, width, height)."""
    import re
    import circuits as c
    schemdraw, elm = c._elements()
    d = schemdraw.Drawing(show=False)
    d.config(unit=3, fontsize=12.5, font=c.FONT, lw=1.5, color=c.INK, margin=0.6)
    build(d, elm, c)
    data = d.get_imagedata("svg").decode()
    data = data[data.index("<svg"):]
    w = float(re.search(r'width="([\d.]+)', data).group(1))
    h = float(re.search(r'height="([\d.]+)', data).group(1))
    return data, w, h


def _place(fragment, x, y, scale=1.0):
    """A nested drawing at (x, y) in the figure."""
    import re
    width = float(re.search(r'width="([\d.]+)', fragment).group(1))
    height = float(re.search(r'height="([\d.]+)', fragment).group(1))
    fragment = re.sub(r'<svg ', f'<svg x="{x:.1f}" y="{y:.1f}" ', fragment, count=1)
    fragment = re.sub(r'width="[\d.]+(pt)?"', f'width="{width * scale:.1f}"', fragment, count=1)
    fragment = re.sub(r'height="[\d.]+(pt)?"', f'height="{height * scale:.1f}"', fragment, count=1)
    return fragment


def _parts_values():
    return yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]


def _lead_taps(d, elm, c, top_at, bottom_at, red="red lead\n(VΩHz jack)", black="black lead\n(COM jack)"):
    d += elm.Line().at(top_at).right().length(2)
    c.tap(d, elm, red, "right", c.RED)
    d += elm.Line().at(bottom_at).right().length(2)
    c.tap(d, elm, black, "right")


def voltage_two_points(ex):
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"]}
        source = c.cell(d, elm, t, "up", 4, plus="end")
        _lead_taps(d, elm, c, source.end, source.start)
    svg_, w, h = _schematic(build)
    return svg_


def voltage_from_common(ex):
    parts = _parts_values()
    circuit = yaml.safe_load((REPO / "circuits/circuits.yml").read_text())["circuits"]["divider"]["parts"]

    def build(d, elm, c):
        t = {"BT1": parts[circuit["BT1"]]["text"], "R1": parts[circuit["R1"]]["text"], "R2": parts[circuit["R2"]]["text"]}
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(3)
        d += (top := elm.Dot())
        d += elm.Resistor().down().label(c.label(t, "R1"))
        d += (middle := elm.Dot())
        d += elm.Resistor().down().label(c.label(t, "R2"))
        d += (bottom := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Line().at(top.center).right().length(2)
        c.tap(d, elm, "red lead: the top", "right", c.RED)
        d += elm.Line().at(middle.center).right().length(2)
        c.tap(d, elm, "red lead: the middle", "right", c.RED)
        d += elm.Line().at(bottom.center).right().length(2)
        c.tap(d, elm, "black lead (COM jack):\nstays here", "right")
    return _schematic(build)[0]


def _loop(button=False):
    """The 9 V battery and a 1 kΩ resistor in one loop, opened for the meter (ohm-loop) or closed by a push
    button with the meter's leads across it (short-open)."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "R1": parts["r-1k"]["text"], "SW1": parts["sw-push"]["text"]}
        source = c.cell(d, elm, t, "up", 4, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1"))
        d += elm.Line().right().length(1)
        if button:
            d += (a := elm.Dot())
            d += elm.Button().down().length(4).label(c.label(t, "SW1"), "left")
            d += (b := elm.Dot())
            d += elm.Line().left().tox(source.start)
            d += elm.Line().at(a.center).right().length(1.5)
            c.tap(d, elm, "red lead\n(VΩHz jack)", "right", c.RED)
            d += elm.Line().at(b.center).right().length(1.5)
            c.tap(d, elm, "black lead\n(COM jack)", "right")
        else:
            c.tap(d, elm, "red lead\n(mA jack)", "right", c.RED)
            d += elm.Gap().down().length(4)
            c.tap(d, elm, "black lead\n(COM jack)", "right")
            d += elm.Line().left().tox(source.start)
    return _schematic(build)


# Parts as they look, drawn simply: an outline, the leads, the marking. Each returns (svg body, width, height).

def _resistor_look(value=1.0e3, x=0, y=0):
    colours = bands(value, 0.01)
    body = [line(x, y + 20, x + 30, y + 20, MUTED, 2.5), line(x + 120, y + 20, x + 150, y + 20, MUTED, 2.5),
            f'<rect x="{x + 30}" y="{y + 8}" width="90" height="24" rx="10" fill="#d9c7a1" stroke="{INK}" stroke-width="1.2"/>']
    for i, colour in enumerate(colours):
        bx = x + 44 + i * 13 if i < 4 else x + 104
        body.append(f'<rect x="{bx}" y="{y + 8}" width="7" height="24" fill="{PAINT[colour]}"/>')
    return body


def _battery9v_look(x=0, y=0):
    return [f'<rect x="{x}" y="{y + 14}" width="60" height="90" rx="6" fill="#3b4656" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="{x + 8}" y="{y + 4}" width="16" height="12" rx="2" fill="#c9ced6" stroke="{INK}"/>',
            f'<rect x="{x + 36}" y="{y + 4}" width="16" height="12" rx="6" fill="#c9ced6" stroke="{INK}"/>',
            text(x + 16, y + 34, "+", size=14, fill="#ffffff"), text(x + 44, y + 34, "−", size=14, fill="#ffffff"),
            text(x + 30, y + 70, "9 V", size=13, fill="#ffffff", weight=700)]


def _meter_look(x=0, y=0, jacks=("10A", "mA", "COM", "VΩHz"), red="mA"):
    body = [f'<rect x="{x}" y="{y}" width="110" height="150" rx="12" fill="#e3e8ee" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="{x + 12}" y="{y + 12}" width="86" height="50" rx="4" fill="#ffffff" stroke="{INK}"/>',
            text(x + 55, y + 44, "meter", size=11, fill=MUTED)]
    for i, name in enumerate(jacks):
        jx = x + 18 + i * 25
        body.append(f'<circle cx="{jx}" cy="{y + 125}" r="7" fill="#ffffff" stroke="{INK}"/>')
        body.append(text(jx, y + 108, name, size=7.5))
    return body


def _pictorial_loop(button=False):
    """The loop's parts as they look: the battery, the resistor, the meter, joined by wires."""
    body = _battery9v_look(10, 30)
    body += _resistor_look(1.0e3, 110, 18)
    body += _meter_look(300, 40)
    # wires: battery + to the resistor's left lead, the resistor's right lead to the meter's red jack (mA),
    # the meter's COM jack back to the battery's minus side.
    body.append(path([(26, 34), (26, 20), (110, 20), (110, 38)], RED, 2))
    body.append(path([(260, 38), (280, 38), (280, 210), (343, 210), (343, 172)], RED, 2))   # to the mA jack
    body.append(path([(54, 34), (54, 24), (90, 24), (90, 235), (368, 235), (368, 172)], INK, 2))  # from COM
    return body, 430, 250


def ohm_loop(ex):
    picture, pw, ph = _pictorial_loop()
    schem, sw, sh = _loop()
    scale = min(1.0, 250 / sh)
    w, h = pw + 30 + sw * scale, max(ph, sh * scale) + 10
    body = picture + [_place(schem, pw + 30, 0, scale)]
    return frame(int(w), int(h), body)


def short_open(ex):
    return _loop(button=True)[0]


def drawing_from_parts(ex):
    return ohm_loop(ex)


def _pair(pictures, symbols, width=600):
    """Parts as they look on the left, their symbols on the right, each with its name below it."""
    import circuits as c
    body, x = [], 10
    height = 188  # the names stand at height - 8; a picture's legs and its own note end at 164 at most
    for draw, w, name in pictures:
        body += draw(x, 20)
        body.append(text(x + w / 2, height - 8, name, size=10.5))
        x += w + 24
    x += 10
    body.append(line(x - 17, 10, x - 17, height - 10, RULE, 1))
    for build, name in symbols:
        sym, sw, sh = _schematic(build)
        scale = min(1.0, 110 / sh, 130 / sw)
        body.append(_place(sym, x, 30, scale))
        body.append(text(x + sw * scale / 2, height - 8, name, size=10.5))
        x += sw * scale + 24
    return frame(int(max(width, x)), height, body)


def _sym(maker, length=3):
    def build(d, elm, c):
        d += getattr(maker(elm), "right")().length(length) if length else maker(elm)
    return build


def fuse_pair(ex):
    def look(x, y):
        return [line(x, y + 55, x + 20, y + 55, MUTED, 2.5), line(x + 150, y + 55, x + 170, y + 55, MUTED, 2.5),
                f'<rect x="{x + 20}" y="{y + 40}" width="22" height="30" rx="3" fill="#c9ced6" stroke="{INK}"/>',
                f'<rect x="{x + 128}" y="{y + 40}" width="22" height="30" rx="3" fill="#c9ced6" stroke="{INK}"/>',
                f'<rect x="{x + 42}" y="{y + 42}" width="86" height="26" fill="#f4f1ea" stroke="{INK}"/>',
                text(x + 85, y + 60, "current, voltage", size=8.5, fill=MUTED)]
    return _pair([(look, 170, "a cylindrical fuse, 5 × 20 mm")], [(_sym(lambda e: e.Fuse()), "fuse")])


def relay_pair(ex):
    def look(x, y):
        return [f'<rect x="{x}" y="{y}" width="150" height="110" rx="6" fill="#f2efe6" stroke="{INK}" stroke-width="1.2"/>',
                f'<rect x="{x + 18}" y="{y + 40}" width="40" height="50" fill="#b87333" stroke="{INK}"/>',
                text(x + 38, y + 104, "coil", size=9.5),
                path([(x + 70, y + 36), (x + 120, y + 26)], INK, 2.5), text(x + 98, y + 20, "armature", size=9.5),
                line(x + 120, y + 44, x + 140, y + 44, INK, 2), line(x + 120, y + 70, x + 140, y + 70, INK, 2),
                text(x + 128, y + 60, "contacts", size=8.5)]
    return _pair([(look, 150, "a relay, its case open")], [(lambda d, elm, c: d.add(elm.Relay(unit=2.5)), "relay")])


def crystal_pair(ex):
    def look(x, y):
        return [f'<rect x="{x + 20}" y="{y + 10}" width="90" height="56" rx="20" fill="#d4d8de" stroke="{INK}" stroke-width="1.2"/>',
                text(x + 65, y + 44, "frequency", size=9.5), line(x + 50, y + 66, x + 50, y + 120, MUTED, 2.5),
                line(x + 80, y + 66, x + 80, y + 120, MUTED, 2.5)]
    return _pair([(look, 130, "a crystal in a metal can")], [(_sym(lambda e: e.Crystal()), "crystal")])


def capacitor_pair(ex):
    def ceramic(x, y):
        return [f'<ellipse cx="{x + 45}" cy="{y + 40}" rx="38" ry="32" fill="#e3a33a" stroke="{INK}" stroke-width="1.2"/>',
                text(x + 45, y + 45, "104", size=13, weight=700), line(x + 32, y + 70, x + 32, y + 125, MUTED, 2.5),
                line(x + 58, y + 70, x + 58, y + 125, MUTED, 2.5)]

    def electrolytic(x, y):
        return [f'<rect x="{x + 15}" y="{y}" width="60" height="96" rx="8" fill="#20406a" stroke="{INK}" stroke-width="1.2"/>',
                f'<rect x="{x + 15}" y="{y}" width="16" height="96" fill="#c9ced6"/>',
                text(x + 23, y + 30, "−", size=13), text(x + 23, y + 60, "−", size=13),
                line(x + 32, y + 96, x + 32, y + 126, MUTED, 2.5), line(x + 58, y + 96, x + 58, y + 140, MUTED, 2.5),
                text(x + 75, y + 138, "+", size=12, anchor="start")]
    return _pair([(ceramic, 90, "ceramic"), (electrolytic, 90, "electrolytic")],
                 [(_sym(lambda e: e.Capacitor()), "capacitor"), (_sym(lambda e: e.Capacitor(polar=True)), "with a plus side")])


def resistor_pair(ex):
    def leaded(x, y):
        return _resistor_look(1.0e4, x, y + 40)

    def chip(x, y):
        return [f'<rect x="{x + 10}" y="{y + 45}" width="50" height="26" fill="#1b1b1b" stroke="{INK}"/>',
                f'<rect x="{x + 4}" y="{y + 45}" width="10" height="26" fill="#c9ced6" stroke="{INK}"/>',
                f'<rect x="{x + 56}" y="{y + 45}" width="10" height="26" fill="#c9ced6" stroke="{INK}"/>',
                text(x + 35, y + 62, "103", size=10, fill="#ffffff")]
    return _pair([(leaded, 150, "with leads"), (chip, 70, "a chip resistor")], [(_sym(lambda e: e.Resistor()), "resistor")])


def coil_pair(ex):
    def leaded(x, y):
        body = [line(x, y + 55, x + 20, y + 55, MUTED, 2.5), line(x + 110, y + 55, x + 130, y + 55, MUTED, 2.5)]
        for i in range(8):
            body.append(f'<ellipse cx="{x + 28 + i * 11}" cy="{y + 55}" rx="7" ry="20" fill="none" stroke="#b87333" stroke-width="2.5"/>')
        return body

    def chip(x, y):
        return [f'<rect x="{x + 6}" y="{y + 38}" width="60" height="40" rx="4" fill="#3a3a3a" stroke="{INK}"/>',
                text(x + 36, y + 63, "4R7", size=11, fill="#ffffff")]
    return _pair([(leaded, 130, "a coil with leads"), (chip, 72, "a chip coil")], [(_sym(lambda e: e.Inductor2()), "coil")])


def transformer_pair(ex):
    def look(x, y):
        body = [f'<rect x="{x + 10}" y="{y + 10}" width="140" height="110" fill="none" stroke="#6c7480" stroke-width="10"/>']
        for i in range(6):
            body.append(f'<ellipse cx="{x + 15}" cy="{y + 30 + i * 13}" rx="14" ry="5" fill="none" stroke="#b87333" stroke-width="2.5"/>')
            body.append(f'<ellipse cx="{x + 145}" cy="{y + 30 + i * 13}" rx="14" ry="5" fill="none" stroke="#2f6db5" stroke-width="2.5"/>')
        return body
    return _pair([(look, 160, "two windings on one core")],
                 [(lambda d, elm, c: d.add(elm.Transformer(t1=4, t2=4, core=True)), "transformer")])


def pot_pair(ex):
    def look(x, y):
        return [f'<circle cx="{x + 60}" cy="{y + 50}" r="40" fill="#5b6470" stroke="{INK}" stroke-width="1.2"/>',
                f'<rect x="{x + 52}" y="{y + 10}" width="16" height="40" rx="3" fill="#c9ced6" stroke="{INK}"/>',
                line(x + 35, y + 90, x + 35, y + 130, MUTED, 2.5), line(x + 60, y + 90, x + 60, y + 130, MUTED, 2.5),
                line(x + 85, y + 90, x + 85, y + 130, MUTED, 2.5), text(x + 60, y + 144, "wiper in the middle", size=8.5)]
    return _pair([(look, 120, "a potentiometer")], [(_sym(lambda e: e.Potentiometer()), "potentiometer")])


def switch_pair(ex):
    def slide(x, y):
        return [f'<rect x="{x}" y="{y + 40}" width="90" height="34" rx="4" fill="#3b4656" stroke="{INK}"/>',
                f'<rect x="{x + 18}" y="{y + 28}" width="20" height="16" fill="#c9ced6" stroke="{INK}"/>',
                line(x + 20, y + 74, x + 20, y + 110, MUTED, 2.5), line(x + 45, y + 74, x + 45, y + 110, MUTED, 2.5),
                line(x + 70, y + 74, x + 70, y + 110, MUTED, 2.5)]

    def button(x, y):
        return [f'<rect x="{x + 10}" y="{y + 40}" width="60" height="60" rx="4" fill="#3b4656" stroke="{INK}"/>',
                f'<circle cx="{x + 40}" cy="{y + 70}" r="16" fill="#1b1b1b" stroke="{INK}"/>',
                line(x + 14, y + 100, x + 14, y + 118, MUTED, 2.5), line(x + 66, y + 100, x + 66, y + 118, MUTED, 2.5)]
    return _pair([(slide, 90, "a slide switch"), (button, 80, "a push button")],
                 [(_sym(lambda e: e.Switch()), "switch"), (lambda d, elm, c: d.add(elm.SwitchSpdt2()), "two-way switch"),
                  (_sym(lambda e: e.Button()), "push button")], width=700)


def button_pins(ex):
    w, h = 420, 220
    body = [f'<rect x="130" y="40" width="140" height="140" rx="8" fill="#3b4656" stroke="{INK}" stroke-width="1.2"/>',
            f'<circle cx="200" cy="110" r="36" fill="#1b1b1b" stroke="{INK}"/>']
    pins = {"A": (130, 60), "B": (270, 60), "C": (130, 160), "D": (270, 160)}
    for name, (x, y) in pins.items():
        side = -1 if x < 200 else 1
        body.append(line(x, y, x + side * 30, y, MUTED, 3))
        body.append(text(x + side * 44, y + 4, name, size=12, weight=700))
    body.append(path([(100, 60), (100, 160)], BLUE, 2.5))
    body.append(path([(300, 60), (300, 160)], BLUE, 2.5))
    body.append(text(60, 114, "joined", size=10, fill=BLUE))
    body.append(text(340, 114, "joined", size=10, fill=BLUE))
    body.append(text(200, 26, "seen from above", size=10, fill=MUTED))
    body.append(text(200, 206, "pressed, the button joins the left pair to the right pair", size=10.5))
    return frame(w, h, body)


def cell_pair(ex):
    def aa(x, y):
        return [f'<rect x="{x + 10}" y="{y + 20}" width="34" height="100" rx="4" fill="#c9a227" stroke="{INK}"/>',
                f'<rect x="{x + 20}" y="{y + 12}" width="14" height="9" fill="#c9ced6" stroke="{INK}"/>',
                text(x + 27, y + 75, "AA", size=10, weight=700)]

    def nine(x, y):
        return _battery9v_look(x, y + 14)

    def li(x, y):
        return [f'<rect x="{x + 6}" y="{y + 20}" width="40" height="110" rx="5" fill="#2e8b57" stroke="{INK}"/>',
                f'<rect x="{x + 18}" y="{y + 12}" width="16" height="9" fill="#c9ced6" stroke="{INK}"/>',
                text(x + 26, y + 80, "Li-ion", size=8.5, fill="#ffffff")]

    def coin(x, y):
        return [f'<circle cx="{x + 30}" cy="{y + 80}" r="28" fill="#c9ced6" stroke="{INK}" stroke-width="1.2"/>',
                text(x + 30, y + 84, "+", size=13)]
    return _pair([(aa, 54, "AA cell"), (nine, 60, "9 V battery"), (li, 52, "lithium cell"), (coin, 60, "coin cell")],
                 [(lambda d, elm, c: d.add(elm.BatteryCell().right()), "cell"), (_sym(lambda e: e.Battery()), "battery")],
                 width=720)


def sound_pair(ex):
    def buzzer(x, y):
        return [f'<circle cx="{x + 40}" cy="{y + 60}" r="34" fill="#1b1b1b" stroke="{INK}"/>',
                f'<circle cx="{x + 40}" cy="{y + 60}" r="6" fill="#3b4656"/>', text(x + 70, y + 30, "+", size=12)]

    def speaker(x, y):
        return [f'<path d="M{x + 20},{y + 45} h18 l30,-25 v80 l-30,-25 h-18 z" fill="#c9ced6" stroke="{INK}" stroke-width="1.2"/>']

    def mic(x, y):
        return [f'<circle cx="{x + 30}" cy="{y + 60}" r="22" fill="#5b6470" stroke="{INK}"/>',
                line(x + 22, y + 82, x + 22, y + 120, MUTED, 2.5), line(x + 38, y + 82, x + 38, y + 120, MUTED, 2.5)]
    return _pair([(buzzer, 80, "buzzer"), (speaker, 80, "speaker"), (mic, 60, "microphone")],
                 [(lambda d, elm, c: d.add(elm.Speaker()), "speaker"), (lambda d, elm, c: d.add(elm.Mic()), "microphone")],
                 width=720)


DRAWINGS.update({
    "voltage-two-points": voltage_two_points, "voltage-from-common": voltage_from_common, "ohm-loop": ohm_loop,
    "short-open": short_open, "drawing-from-parts": drawing_from_parts, "fuse-pair": fuse_pair,
    "relay-pair": relay_pair, "crystal-pair": crystal_pair, "capacitor-pair": capacitor_pair,
    "resistor-pair": resistor_pair, "coil-pair": coil_pair, "transformer-pair": transformer_pair,
    "pot-pair": pot_pair, "switch-pair": switch_pair, "button-pins": button_pins, "cell-pair": cell_pair,
    "sound-pair": sound_pair,
})


def wire_kinds(ex):
    w, h = 680, 190
    body = []
    # solid: one copper core in insulation, stripped at the end
    body += [f'<rect x="20" y="40" width="120" height="16" rx="8" fill="#c62828" stroke="{INK}"/>',
             line(140, 48, 175, 48, "#b87333", 4), text(95, 90, "solid wire", size=10.5),
             text(95, 106, "one core", size=9.5, fill=MUTED)]
    # stranded: several thin strands
    body += [f'<rect x="200" y="40" width="120" height="16" rx="8" fill="#1f5fbf" stroke="{INK}"/>']
    for dy in (-4, -1.5, 1, 3.5):
        body.append(path([(320, 48 + dy), (340, 48 + dy * 1.6), (355, 48 + dy * 2.2)], "#b87333", 1.2))
    body += [text(275, 90, "stranded wire", size=10.5), text(275, 106, "many thin strands", size=9.5, fill=MUTED)]
    # jumper wire with pins
    body += [path([(390, 48), (420, 30), (470, 30), (500, 48)], "#2e8b57", 4),
             f'<rect x="380" y="44" width="14" height="10" fill="#1b1b1b"/>', f'<rect x="496" y="44" width="14" height="10" fill="#1b1b1b"/>',
             line(376, 49, 380, 49, "#c0c0c0", 3), line(510, 49, 514, 49, "#c0c0c0", 3),
             text(445, 90, "jumper wire", size=10.5), text(445, 106, "a pin at each end", size=9.5, fill=MUTED)]
    # flat cable
    for i in range(6):
        body.append(line(540, 36 + i * 4, 660, 36 + i * 4, "#8c8c8c" if i else "#c62828", 3))
    body += [text(600, 90, "flat cable", size=10.5), text(600, 106, "wires side by side", size=9.5, fill=MUTED)]
    body.append(text(w / 2, 160, "Drawn, not to scale.", size=9.5, fill=MUTED))
    return frame(w, h, body)


def _chip(x, y, code, w=64, h=30, colour="#1b1b1b", ink="#ffffff"):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{colour}" stroke="{INK}"/>',
            f'<rect x="{x - 8}" y="{y}" width="10" height="{h}" fill="#c9ced6" stroke="{INK}"/>',
            f'<rect x="{x + w - 2}" y="{y}" width="10" height="{h}" fill="#c9ced6" stroke="{INK}"/>',
            text(x + w / 2, y + h / 2 + 5, code, size=13, fill=ink, weight=700)]


def chip_codes(ex):
    """Chip resistors printed 102, 4R7 and 0, with what each code stands for (the usual reading of a printed code:
    two digits and a number of zeros; R for the decimal point; 0 for a link)."""
    w, h = 600, 150
    rows = [("102", ["10, then 2 zeros:", "1000 Ω = 1 kΩ"]), ("4R7", ["R is the decimal point:", "4.7 Ω"]),
            ("0", ["a link of almost", "no resistance"])]
    body = []
    for i, (code, words) in enumerate(rows):
        x = 60 + i * 190
        body += _chip(x, 30, code)
        body.append(text(x + 32, 92, words, size=10.5))
    return frame(w, h, body)


def ceramic_code(ex):
    w, h = 560, 170
    body = [f'<ellipse cx="110" cy="70" rx="56" ry="46" fill="#e3a33a" stroke="{INK}" stroke-width="1.2"/>',
            text(110, 77, "104", size=20, weight=700), line(95, 116, 95, 160, MUTED, 2.5), line(125, 116, 125, 160, MUTED, 2.5)]
    steps = [("1 0", "the first two digits"), ("× 10 000", "4: that many zeros"), ("= 100 000 pF", "in picofarads"),
             ("= 100 nF", "the same value, shorter")]
    for i, (a, b) in enumerate(steps):
        if a.startswith("×"):  # the multiplier is a power of ten: a formula (rule 10)
            drawn, _, _ = maths.placed(r"\times 10^{4}", 240, 40 + i * 30, 13, anchor="start", colour=INK)
            body.append(drawn)
        else:
            body.append(text(240, 40 + i * 30, a, size=13, anchor="start", weight=700))
        body.append(text(380, 40 + i * 30, b, size=10.5, anchor="start", fill=MUTED))
    return frame(w, h, body)


def electrolytic_marks(ex):
    w, h = 560, 220
    body = [f'<rect x="80" y="20" width="90" height="140" rx="10" fill="#20406a" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="80" y="20" width="22" height="140" fill="#c9ced6"/>']
    for k in range(4):
        body.append(text(91, 50 + k * 30, "−", size=15))
    body += [text(136, 80, "100µF", size=12, fill="#ffffff", weight=700), text(136, 100, "16V", size=12, fill="#ffffff"),
             line(100, 160, 100, 192, MUTED, 2.5), line(150, 160, 150, 212, MUTED, 2.5)]
    notes = [(60, "a stripe of minus signs: the minus side"), (95, "the value and the voltage it may take"),
             (190, "the minus lead is the shorter one"), (210, "the plus lead is the longer one")]
    for y, words in notes:
        body.append(line(185, y, 230, y, RULE, 0.8))
        body.append(text(238, y + 4, words, size=10.5, anchor="start"))
    return frame(w, h, body)


def battery_clip(ex):
    w, h = 560, 240
    body = _battery9v_look(30, 90)
    body += [f'<rect x="34" y="70" width="52" height="22" rx="4" fill="#1b1b1b" stroke="{INK}"/>']
    # the breadboard's two rails
    body += [f'<rect x="250" y="60" width="290" height="150" rx="6" fill="#f4f4f2" stroke="{INK}"/>',
             line(260, 76, 530, 76, RED, 1.5), line(260, 196, 530, 196, BLUE, 1.5)]
    for k in range(18):
        body.append(f'<circle cx="{268 + k * 15}" cy="86" r="2.5" fill="#555"/>')
        body.append(f'<circle cx="{268 + k * 15}" cy="186" r="2.5" fill="#555"/>')
    # the clip's wires, drawn over the board, each ending in a hole of its rail
    body += [path([(46, 70), (46, 40), (298, 40), (298, 86)], RED, 3),
             path([(74, 70), (74, 56), (220, 56), (220, 186), (283, 186)], INK, 3),
             f'<circle cx="298" cy="86" r="4" fill="{RED}"/>', f'<circle cx="283" cy="186" r="4" fill="{INK}"/>']
    body += [text(395, 112, "the rail you use as +9 V", size=10.5), text(395, 172, "the rail you use as ground", size=10.5),
             text(170, 30, "red wire: plus", size=10, fill=RED), text(180, 220, "black wire: minus", size=10)]
    return frame(w, h, body)


def breadboard_holes(ex):
    """A breadboard from above: runs of five holes joined on each side of the centre gap, and the rails along
    both edges, one of them split in the middle as on some boards."""
    w, h, cols = 640, 260, 30
    x0, dx = 40, 19
    body = [f'<rect x="20" y="10" width="600" height="240" rx="8" fill="#f4f4f2" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="20" y="124" width="600" height="12" fill="#e2e2de"/>']
    rails = [(28, RED), (40, BLUE), (220, RED), (232, BLUE)]
    for y, colour in rails:
        for k in range(cols):
            body.append(f'<circle cx="{x0 + k * dx}" cy="{y}" r="2.6" fill="#555"/>')
    body.append(line(x0, 28, x0 + (cols - 1) * dx, 28, RED, 1.6))
    body.append(line(x0, 40, x0 + (cols - 1) * dx, 40, BLUE, 1.6))
    half = (cols // 2) - 1
    body.append(line(x0, 220, x0 + half * dx, 220, RED, 1.6))
    body.append(line(x0 + (half + 1) * dx, 220, x0 + (cols - 1) * dx, 220, RED, 1.6))
    body.append(line(x0, 232, x0 + (cols - 1) * dx, 232, BLUE, 1.6))
    body.append(text(x0 + (half + 0.5) * dx, 214, "split", size=9, fill=MUTED))
    for k in range(cols):
        x = x0 + k * dx
        for top in (58, 146):
            for r in range(5):
                body.append(f'<circle cx="{x}" cy="{top + r * 14}" r="2.6" fill="#555"/>')
            if k in (3, 4, 12):
                body.append(line(x, top, x, top + 56, "#2e8b57", 2))
    body.append(text(320, 130 + 4, "centre gap: nothing joined across it", size=9.5, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({"wire-kinds": wire_kinds, "chip-codes": chip_codes, "ceramic-code": ceramic_code,
                 "electrolytic-marks": electrolytic_marks, "battery-clip": battery_clip, "breadboard-holes": breadboard_holes})


# ---- edition B --------------------------------------------------------------------------------------------

def _kit_texts(**refs):
    parts = _parts_values()
    return {name: parts[part]["text"] for name, part in refs.items()}


def series_pair(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k", R2="r-10k")
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(3)
        d += elm.Resistor().down().label(c.label(t, "R1"))
        d += elm.Dot()
        d += elm.Resistor().down().label(c.label(t, "R2"))
        d += elm.Line().left().tox(source.start)
    return _schematic(build)[0]


def parallel_pair(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k", R2="r-10k")
        source = c.cell(d, elm, t, "up", 4, plus="end")
        d += elm.Line().right().length(3)
        d += (a := elm.Dot())
        d += elm.Resistor().down().length(4).label(c.label(t, "R1"))
        d += (b := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Line().at(a.center).right().length(3)
        d += elm.Resistor().down().length(4).label(c.label(t, "R2"))
        d += elm.Line().left().tox(b.center)
    return _schematic(build)[0]


def kvl_loop(ex):
    """The series pair with the meter's leads across each resistor in turn."""
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k", R2="r-10k")
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(3)
        d += (top := elm.Dot())
        d += elm.Resistor().down().label(c.label(t, "R1"))
        d += (mid := elm.Dot())
        d += elm.Resistor().down().label(c.label(t, "R2"))
        d += (bottom := elm.Dot())
        d += elm.Line().left().tox(source.start)
        for at, name, colour in ((top.center, "a", c.RED), (mid.center, "b", c.INK), (bottom.center, "c", c.INK)):
            d += elm.Line().at(at).right().length(2)
            c.tap(d, elm, f"point {name}", "right", colour)
    return _schematic(build)[0]


def kcl_joint(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k", R2="r-10k", R3="r-10k")
        source = c.cell(d, elm, t, "up", 4, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1"))
        d += (j := elm.Dot().label("joint", "top"))
        d += elm.Resistor().down().length(4).label(c.label(t, "R2"))
        d += (b := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Line().at(j.center).right().length(3)
        d += elm.Resistor().down().length(4).label(c.label(t, "R3"))
        d += elm.Line().left().tox(b.center)
    return _schematic(build)[0]


def ladder_two_node(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k", R2="r-10k", R3="r-10k", R4="r-10k")
        source = c.cell(d, elm, t, "up", 4, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1"))
        d += (a := elm.Dot().label("A", "top"))
        d += elm.Resistor().down().length(4).label(c.label(t, "R2"))
        d += (g := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Resistor().at(a.center).right().label(c.label(t, "R3"))
        d += (b := elm.Dot().label("B", "top"))
        d += elm.Resistor().down().length(4).label(c.label(t, "R4"))
        d += elm.Line().left().tox(g.center)
        d += elm.Ground().at(g.center)
    return _schematic(build)[0]


def loaded_divider_fig(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-10k", R2="r-10k")
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(3)
        d += elm.Resistor().down().label(c.label(t, "R1"))
        d += (mid := elm.Dot())
        d += elm.Resistor().down().label(c.label(t, "R2"))
        d += (bottom := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Line().at(mid.center).right().length(3)
        d += elm.Resistor().down().label("RL\nthe load", "bottom")
        d += elm.Line().left().tox(bottom.center)
    return _schematic(build)[0]


def thevenin_equivalent(ex):
    def build(d, elm, c):
        x = ex["loaded-divider"]
        source = c.cell(d, elm, {"BT1": x["thevenin_v"]}, "up", 4, plus="end", text=f"source\n{x['thevenin_v']}")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(f"its resistance\n{x['thevenin_r']}")
        d += elm.Line().right().length(1)
        d += (out := elm.Dot(open=True).label("output", "right"))
        d += elm.Gap().down().length(4)
        d += elm.Dot(open=True).label("ground", "right")
        d += elm.Line().left().tox(source.start)
    return _schematic(build)[0]


def source_load_fig(ex):
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-1k")
        source = c.cell(d, elm, t, "up", 4, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1") + "\nstands for the\nsource's own")
        d += (a := elm.Dot())
        d += elm.Resistor().down().length(4).label("RL\nthe load", "bottom")
        d += (b := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Line().at(a.center).right().length(2)
        c.tap(d, elm, "red lead", "right", c.RED)
        d += elm.Line().at(b.center).right().length(2)
        c.tap(d, elm, "black lead", "right")
    return _schematic(build)[0]


def current_flow(ex):
    """Charge in a wire: electrons drifting one way, the conventional current drawn the other way."""
    w, h = 600, 200
    body = [f'<rect x="40" y="70" width="520" height="50" rx="25" fill="#e8c9a0" stroke="{INK}" stroke-width="1.2"/>',
            text(300, 60, "a wire", size=11, fill=MUTED)]
    for i in range(12):
        x = 70 + i * 40
        body.append(f'<circle cx="{x}" cy="{95 + (6 if i % 2 else -6)}" r="6" fill="{BLUE}"/>')
        body.append(text(x, 99 + (6 if i % 2 else -6), "−", size=10, fill="#ffffff"))
    body.append(path([(520, 150), (80, 150)], BLUE, 2))
    body.append(f'<path d="M80,150 l12,-6 v12 z" fill="{BLUE}"/>')
    body.append(text(300, 168, "the electrons drift this way, from minus to plus", size=10.5, fill=BLUE))
    body.append(path([(80, 34), (520, 34)], RED, 2))
    body.append(f'<path d="M520,34 l-12,-6 v12 z" fill="{RED}"/>')
    body.append(text(300, 26, "current is drawn this way, from plus to minus: the convention", size=10.5, fill=RED))
    body.append(text(30, 99, "+", size=16, weight=700))
    body.append(text(572, 99, "−", size=16, weight=700))
    return frame(w, h, body)


def power_curve(ex):
    """Heat in one resistor against the current through it, P = I² × R, for 1 kΩ, up to the battery's current."""
    a = ex["ohm-loop"]
    r = a["volts_value"] / a["current_value"]
    imax = a["current_value"]
    pmax = imax * imax * r
    w, h, left, top, pw, ph = 560, 300, 80, 20, 430, 220
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    for k in range(0, 4):
        x = left + pw * k / 3
        body.append(line(x, top + ph, x, top + ph + 5))
        body.append(text(x, top + ph + 18, eng(imax * k / 3, "A"), size=10))
        y = top + ph * (1 - k / 3)
        body.append(line(left - 5, y, left, y))
        body.append(text(left - 8, y + 4, eng(pmax * k / 3, "W"), size=10, anchor="end"))
    pts = [(left + pw * s, top + ph * (1 - s * s)) for s in [i / 100 for i in range(101)]]
    body.append(path(pts, RED, 2.2))
    # Inside the plot, clear of the y axis: the label is longer than the room an end anchor left it.
    body.append(text(left + 12, top + ph * 0.45, f"{a['ohms']}: twice the current, four times the heat", size=10,
                     anchor="start", fill=MUTED))
    body.append(text(left + pw / 2, h - 8, "current through the resistor", size=10.5))
    body.append(vertical(18, top + ph / 2, "heat in it"))
    return frame(w, h, body)


def dc_ac(ex):
    """A steady voltage beside an alternating one, and a wave standing on a steady part: computed shapes."""
    w, h = 660, 220
    body = []
    panels = [("direct: one direction", lambda s: 0.6), ("alternating: both directions", lambda s: 0.8 * math.sin(2 * math.pi * 2 * s)),
              ("a wave on a steady part", lambda s: 0.45 + 0.35 * math.sin(2 * math.pi * 2 * s))]
    for k, (name, fn) in enumerate(panels):
        x0, y0, pw, ph = 20 + k * 215, 30, 190, 150
        zero = y0 + ph / 2
        body.append(line(x0, zero, x0 + pw, zero, RULE, 1))
        body.append(text(x0 - 4, zero + 4, "0", size=9, anchor="end", fill=MUTED))
        pts = [(x0 + pw * s, zero - (ph / 2) * fn(s)) for s in [i / 200 for i in range(201)]]
        body.append(path(pts, BLUE, 2))
        body.append(text(x0 + pw / 2, y0 + ph + 26, name, size=10.5))
    body.append(text(w / 2, 16, "voltage against time; drawn from formulas, not measured", size=10, fill=MUTED))
    return frame(w, h, body)


def wave_numbers(ex):
    """A sine with its period, peak, peak to peak and RMS marked, from wave-sine."""
    x = ex["wave-sine"]
    w, h, left, top, pw, ph = 600, 300, 70, 30, 470, 220
    zero = top + ph / 2
    amp = ph * 0.4
    body = [line(left, zero, left + pw, zero, RULE, 1), line(left, top, left, top + ph, INK, 1.2)]
    pts = [(left + pw * s, zero - amp * math.sin(2 * math.pi * 1.5 * s)) for s in [i / 300 for i in range(301)]]
    body.append(path(pts, BLUE, 2.2))
    peak_y, low_y, rms_y = zero - amp, zero + amp, zero - amp / math.sqrt(2)
    body.append(line(left, peak_y, left + pw, peak_y, MUTED, 1, "4 3"))
    body.append(line(left, low_y, left + pw, low_y, MUTED, 1, "4 3"))
    body.append(line(left, rms_y, left + pw * 0.95, rms_y, RED, 1, "2 3"))
    body.append(text(left + pw + 4, peak_y + 4, f"peak {x['peak']}", size=10, anchor="start"))
    body.append(text(left + pw * 0.95 + 4, rms_y + 4, f"RMS {x['rms']}", size=10, anchor="start", fill=RED))
    xp = left + pw * (0.75 / 1.5) / 1.0
    body.append(line(left + pw * 0.08, peak_y, left + pw * 0.08, low_y, INK, 1))
    body.append(text(left + pw * 0.08 + 4, zero + 18, f"peak to peak {x['peak_to_peak']}", size=10, anchor="start"))
    p0, p1 = left + pw * (1 / 6), left + pw * (1 / 6 + 2 / 3)
    body.append(line(p0, top + 8, p1, top + 8, INK, 1))
    body.append(text((p0 + p1) / 2, top + 2, f"one period, {x['period']}: {x['frequency']}", size=10))
    body.append(text(left - 6, zero + 4, "0", size=10, anchor="end"))
    body.append(text(w / 2, h - 6, "a sine of 1 V peak at 1 kHz: an illustration, drawn from its formula", size=10, fill=MUTED))
    return frame(w, h, body)


def pulse_numbers(ex):
    """A pulse train with its width, period and duty, and one edge between a tenth and nine tenths, from wave-square."""
    x = ex["wave-square"]
    w, h, left, top, pw, ph = 660, 300, 110, 40, 520, 180
    low, high = top + ph, top
    period = pw / 2.2
    width = period * 0.25
    edge = width * 0.18
    pts = [(left, low)]
    for k in range(3):
        s = left + k * period + 20
        if s + width > left + pw:
            break
        pts += [(s, low), (s + edge, high), (s + width, high), (s + width + edge, low)]
    pts.append((left + pw, low))
    body = [path(pts, BLUE, 2.2), line(left, low, left + pw, low, RULE, 1)]
    s = left + 20
    t10, t90 = low - 0.1 * ph, low - 0.9 * ph
    body.append(line(s - 30, t10, s + edge + 6, t10, RED, 1, "3 3"))
    body.append(line(s - 30, t90, s + edge + 6, t90, RED, 1, "3 3"))
    body.append(text(s - 34, t10 + 4, "a tenth", size=9.5, anchor="end", fill=RED))
    body.append(text(s - 34, t90 + 4, "nine tenths", size=9.5, anchor="end", fill=RED))
    body.append(text(s + edge / 2, top + ph + 30, "rise time", size=10, fill=RED))
    body.append(line(s, top - 12, s + width, top - 12, INK, 1))
    body.append(text(s + width / 2, top - 18, "width", size=10))
    body.append(line(s, top + ph + 48, s + period, top + ph + 48, INK, 1))
    body.append(text(s + period / 2, top + ph + 64, f"one period, {x['period']}", size=10))
    formula, _, _ = maths.placed(r"\text{duty} = \frac{\text{width}}{\text{period}}", w - 10, 18, 10.5, anchor="end")
    body.append(formula)
    body.append(text(w - 10, 33, f"{x['duty']} here; the average is {x['average']} for a high of {x['high']}",
                     size=10.5, anchor="end"))
    return frame(w, h, body)


DRAWINGS.update({
    "series-pair": series_pair, "parallel-pair": parallel_pair, "kvl-loop": kvl_loop, "kcl-joint": kcl_joint,
    "ladder-two-node": ladder_two_node, "loaded-divider": loaded_divider_fig, "thevenin-equivalent": thevenin_equivalent,
    "source-load": source_load_fig, "current-flow": current_flow, "power-curve": power_curve, "dc-ac": dc_ac,
    "wave-numbers": wave_numbers, "pulse-numbers": pulse_numbers,
})


def superposition_fig(ex):
    """The senior's circuit: the battery through R1 to node N, R3 from N to ground; the small board's 5V pin through
    R2 to N; the meter's red lead on N, its black lead and the board's GND on ground."""
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-47k", R2="r-10k", R3="r-10k")
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1"))
        d += (n := elm.Dot().label("N", "top", ofst=(-0.3, 0.12)))
        d += elm.Resistor().down().length(6).label(c.label(t, "R3"), "bottom")
        d += (g := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Ground().at(g.center)
        d += elm.Resistor().at(n.center).right().label(c.label(t, "R2"))
        d += elm.Dot(open=True).label("the small board's\npin marked 5V", "right")
        d += elm.Line().at(n.center).up().length(1.5)
        c.tap(d, elm, "meter's\nred lead", "top", c.INK)
        d += elm.Line().at(g.center).right().length(6)
        d += elm.Dot(open=True).label("meter's black lead,\nthe board's GND", "right")
    return _schematic(build)[0]


DRAWINGS["superposition"] = superposition_fig


# ---- edition C --------------------------------------------------------------------------------------------

def pn_junction(ex):
    w, h = 600, 200
    body = [f'<rect x="80" y="50" width="220" height="90" fill="#f3d9d0" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="300" y="50" width="220" height="90" fill="#d6e3f3" stroke="{INK}" stroke-width="1.2"/>',
            line(300, 40, 300, 150, RED, 2, "5 3"), text(300, 32, "the junction", size=10.5, fill=RED),
            text(190, 100, "p: the silicon has holes,", size=10.5), text(190, 116, "places an electron can go", size=10.5),
            text(410, 100, "n: the silicon has", size=10.5), text(410, 116, "spare electrons", size=10.5),
            path([(110, 172), (490, 172)], INK, 1.6), f'<path d="M490,172 l-10,-5 v10 z" fill="{INK}"/>',
            text(300, 192, "current passes this way, from p to n, when p is the more positive", size=10.5),
            text(60, 100, "+", size=16, weight=700), text(540, 100, "−", size=16, weight=700)]
    return frame(w, h, body)


def _diode_look(x, y, band=True, body="#1b1b1b", length=90):
    out = [line(x, y + 20, x + 30, y + 20, MUTED, 2.5), line(x + 30 + length, y + 20, x + 60 + length, y + 20, MUTED, 2.5),
           f'<rect x="{x + 30}" y="{y + 10}" width="{length}" height="20" rx="4" fill="{body}" stroke="{INK}"/>']
    if band:
        out.append(f'<rect x="{x + 30 + length - 16}" y="{y + 10}" width="8" height="20" fill="#c9ced6"/>')
    return out


def diode_pair(ex):
    def look(x, y):
        out = _diode_look(x, y + 40)
        out += [text(x + 20, y + 90, "anode", size=9.5), text(x + 130, y + 90, "cathode, the band", size=9.5)]
        return out
    return _pair([(look, 160, "a diode with its band")],
                 [(lambda d, elm, c: d.add(elm.Diode().right().label("anode", "left").label("cathode", "right")), "diode")])


def diode_curve(ex):
    """The shape of the diode equation, I = Is × (e^(V / (n × Vt)) − 1), for the kit's 1N4148, drawn through the
    typical figure circuits/parts.yml gives (`forward` at `forward_current`) with n taken as 2, an
    assumption: the curve shows the shape. Marked beside it, the maker's own stated maximum from course/
    datasheets.yml (ds-1n4148: 1 V at most at 10 mA): a good part's curve passes to the left of that point."""
    parts = _parts_values()
    vf = parts["d-signal"]["forward"]
    i_point, n, vt = parts["d-signal"]["forward_current"], 2.0, 0.02585
    i_s = i_point / (math.exp(vf / (n * vt)) - 1)
    sheet = ex["ds-1n4148"]
    vmax, imax = 1.2, 12e-3
    w, h, left, top, pw, ph = 580, 310, 80, 24, 440, 224
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    for k in range(0, 7):
        x = left + pw * k / 6
        body.append(line(x, top + ph, x, top + ph + 5))
        body.append(text(x, top + ph + 18, eng(vmax * k / 6, "V"), size=10))
    for k in range(0, 4):
        y = top + ph * (1 - k / 3)
        body.append(line(left - 5, y, left, y))
        body.append(text(left - 8, y + 4, eng(imax * k / 3, "A"), size=10, anchor="end"))
    pts = []
    for i in range(0, 601):
        v = vmax * i / 600
        cur = i_s * (math.exp(v / (n * vt)) - 1)
        if cur > imax:
            break
        pts.append((left + pw * v / vmax, top + ph * (1 - cur / imax)))
    body.append(path(pts, BLUE, 2.2))
    tx, ty = left + pw * vf / vmax, top + ph * (1 - i_point / imax)
    body.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="{BLUE}"/>')
    body.append(text(tx - 6, ty - 10, f"typical: {eng(vf, 'V')} at {eng(i_point, 'A')}", size=10, anchor="end", fill=BLUE))
    mx, my = left + pw * 1.0 / vmax, top + ph * (1 - 10e-3 / imax)
    body.append(f'<rect x="{mx - 4:.1f}" y="{my - 4:.1f}" width="8" height="8" fill="{RED}"/>')
    body.append(text(left + pw * 0.68, my + 26, f"the maker's maximum: {sheet['vf']},", size=10, anchor="start", fill=RED))
    body.append(text(left + pw * 0.68, my + 40, sheet["vf_condition"], size=10, anchor="start", fill=RED))
    body.append(text(left + pw / 2, h - 8, "voltage from anode to cathode", size=10.5))
    body.append(vertical(18, top + ph / 2, "current"))
    body.append(text(left + 10, top + 12, ["the shape of the diode equation", "through the typical figure"], size=10,
                     anchor="start", fill=MUTED))
    return frame(w, h, body)


def diode_kinds(ex):
    import circuits as c

    def sym(maker, name):
        return (lambda d, elm, cc: d.add(maker(elm).right()), name)
    return _pair([], [sym(lambda e: e.Diode(), "signal or rectifier"), sym(lambda e: e.Schottky(), "Schottky"),
                      sym(lambda e: e.Zener(), "Zener"), sym(lambda e: e.LED(), "LED"),
                      sym(lambda e: e.Photodiode(), "photodiode")], width=700)


def led_pair(ex):
    def look(x, y):
        bx = x + 115  # the body's left edge; labels sit left and right of it
        return [f'<path d="M{bx},{y + 70} v-40 a20,20 0 0 1 40,0 v40 z" fill="#e53935" fill-opacity="0.8" stroke="{INK}"/>',
                f'<rect x="{bx - 4}" y="{y + 66}" width="44" height="6" fill="#e53935" stroke="{INK}"/>',  # flush on the right: the flat
                line(bx + 10, y + 72, bx + 10, y + 120, MUTED, 2.5), line(bx + 30, y + 72, bx + 30, y + 102, MUTED, 2.5),
                text(bx + 4, y + 118, "anode: the longer leg", size=10, anchor="end"),
                text(bx + 36, y + 100, "cathode: the shorter leg", size=10, anchor="start"),
                text(bx + 46, y + 73, "the flat of the rim", size=10, anchor="start")]
    return _pair([(look, 290, "an LED, as it usually comes")], [(lambda d, elm, c: d.add(elm.LED().right()), "LED")])


def light_sensing_pair(ex):
    def photodiode(x, y):
        return _diode_look(x, y + 50, band=True, body="#cfd8e3", length=60)

    def receiver(x, y):
        return [f'<rect x="{x + 10}" y="{y + 20}" width="60" height="70" rx="6" fill="#1b1b1b" stroke="{INK}"/>',
                f'<circle cx="{x + 40}" cy="{y + 50}" r="16" fill="#3b4656" stroke="{INK}"/>',
                line(x + 22, y + 90, x + 22, y + 140, MUTED, 2.5), line(x + 40, y + 90, x + 40, y + 140, MUTED, 2.5),
                line(x + 58, y + 90, x + 58, y + 140, MUTED, 2.5)]
    return _pair([(photodiode, 150, "a photodiode"), (receiver, 80, "an infrared receiver")],
                 [(lambda d, elm, c: d.add(elm.Photodiode().right()), "photodiode"),
                  (lambda d, elm, c: d.add(elm.BjtNpn(circle=True).label("light", "left")), "phototransistor")], width=700)


def _to92(x, y, legs, stagger=False):
    """A TO-92 from the front, flat face towards the reader, its legs named; stagger drops every other name a line,
    for names longer than a letter."""
    out = [f'<path d="M{x + 10},{y + 70} v-40 a30,30 0 0 1 60,0 v40 z" fill="#1b1b1b" stroke="{INK}"/>',
           text(x + 40, y + 55, "flat face", size=8.5, fill="#ffffff")]
    for k, name in enumerate(legs):
        lx = x + 20 + k * 20
        foot = y + (100 if stagger else 110)
        out += [line(lx, y + 70, lx, foot, MUTED, 2.5), text(lx, foot + 14 + (12 if stagger and k % 2 else 0), name, size=10)]
    return out


def bjt_pair(ex):
    return _pair([(lambda x, y: _to92(x + 30, y, ["E", "B", "C"]), 140, "2N3904, flat face to you")],
                 [(lambda d, elm, c: d.add(elm.BjtNpn(circle=True).label("NPN", "right")), "NPN"),
                  (lambda d, elm, c: d.add(elm.BjtPnp(circle=True).label("PNP", "right")), "PNP")])


def bjt_junctions(ex):
    """An NPN transistor for the diode test: two diodes with their anodes at the base, one to the collector and
    one to the emitter."""
    def build(d, elm, c):
        d += elm.Dot(open=True).label("base", "left")
        d += elm.Line().right().length(2)
        d += (b := elm.Dot())
        d += elm.Diode().up().length(2.5)
        d += elm.Dot(open=True).label("collector", "right")
        d += elm.Diode().at(b.center).down().length(2.5)
        d += elm.Dot(open=True).label("emitter", "right")
    return _schematic(build)[0]


def fet_pair(ex):
    return _pair([(lambda x, y: _to92(x + 30, y, ["S", "G", "D"]), 140, "2N7000, flat face to you")],
                 [(lambda d, elm, c: d.add(elm.NFet().theta(0).label("drain", loc="drain", halign="left", ofst=(0.15, 0.1))
                                            .label("source", loc="source", halign="left", ofst=(0.15, -0.1))
                                            .label("gate", loc="gate", halign="left", ofst=(0.15, 0))), "N-channel MOSFET")])


def fet_switch(ex):
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "R1": parts["r-1k"]["text"], "R2": parts["r-100k"]["text"], "D1": parts["led-red"]["text"]}
        source = c.cell(d, elm, t, "up", 8, plus="end")
        d += elm.Line().right().length(4)
        d += elm.Resistor().down().length(2.5).label(c.label(t, "R1"))
        d += elm.LED().down().length(2.5).label(c.label(t, "D1"))
        # upright, drain on top, source below, gate right: placed as the transistor of bjt-switch, to lay beside it
        d += (q := elm.NFet(anchor="drain").theta(0).label("Q1\n2N7000", "left"))
        d += elm.Dot(open=True).at(q.drain).label("drain", "right")
        d += elm.Line().at(q.source).down().length(1)
        d += elm.Dot(open=True).label("source", "right")
        d += elm.Line().toy(source.start)
        d += elm.Line().tox(source.start)
        d += elm.Line().at(q.gate).right().length(1.5)
        d += elm.Resistor().right().length(2.5).label(c.label(t, "R2"), "top")
        d += elm.Dot(open=True).label("gate: to + (high)\nor to − (low)", "right")
    return _schematic(build)[0]


def bjt_switch(ex):
    """semiconductors/bipolar's loop: the 2N3904 switching the LED, its base driven through 10 kΩ from + or from −,
    with the points where the meter's leads go."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "R1": parts["r-1k"]["text"], "R2": parts["r-10k"]["text"], "D1": parts["led-red"]["text"]}
        source = c.cell(d, elm, t, "up", 9, plus="end")
        d += elm.Line().right().length(4)
        d += elm.Resistor().down().length(2.5).label(c.label(t, "R1"))
        d += elm.LED().down().length(2.5).label(c.label(t, "D1"))
        d += (q := elm.BjtNpn(circle=True, anchor="collector").theta(0).reverse().label("Q1\n2N3904", "left", ofst=0.5))  # upright, base right
        d += elm.Dot(open=True).at(q.collector).label("red lead: C", "right", ofst=0.3)
        d += elm.Line().at(q.emitter).down().length(1)
        d += elm.Dot(open=True).label("black lead: E", "right")
        d += elm.Line().toy(source.start)
        d += elm.Line().tox(source.start)
        d += elm.Line().at(q.base).right().length(1.5)
        d += elm.Dot(open=True).label("red lead: B", "bottom", ofst=0.3)
        d += elm.Resistor().right().length(2.5).label(c.label(t, "R2"), "top")
        d += elm.Dot(open=True).label("drive: to + (on)\nor to − (off)", "right")
    return _schematic(build)[0]


def regulator_pair(ex):
    """The 78L05 in its TO-92, flat face towards the reader, legs named from the sheet's order, beside its symbol."""
    return _pair([(lambda x, y: _to92(x + 30, y, ["OUT", "GND", "IN"], stagger=True), 140, "78L05, flat face to you")],
                 [(lambda d, elm, c: d.add(elm.VoltageRegulator().label("78L05", "top")), "voltage regulator")])


def regulator_loop(ex):
    """power/regulator: the sheet's standard application from the 9 V battery, C1 at the input, C2 at the output,
    the load resistor, and the points where the meter's leads go."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "C1": parts["c-330n"]["text"], "C2": parts["c-100n"]["text"],
             "R1": parts["r-4k7"]["text"] + " or " + parts["r-220"]["text"]}
        source = c.cell(d, elm, t, "up", 5, plus="end")
        d += elm.Line().right().length(2)
        d += (a := elm.Dot(open=True).label("red lead: in", "top"))
        d += elm.Capacitor().at(a.center).down().toy(source.start).label(c.label(t, "C1"), "left")
        d += elm.Line().at(a.center).right().length(1.5)
        d += (u := elm.VoltageRegulator().anchor("in").label("U1  78L05", "top"))
        d += elm.Line().at(u.gnd).toy(source.start)
        d += (g := elm.Dot(open=True).label("black lead: ground", "bottom"))
        d += elm.Line().at(u.out).right().length(1.5)
        d += (b := elm.Dot(open=True).label("red lead: out", "top"))
        d += elm.Capacitor().at(b.center).down().toy(source.start).label(c.label(t, "C2"), "left")
        d += elm.Line().at(b.center).right().length(2.5)
        d += (r := elm.Resistor().down().toy(source.start).label(c.label(t, "R1"), "bottom"))
        d += elm.Line().at(r.end).tox(source.start)
    return _schematic(build)[0]


def clip_lead_tip(ex):
    """bench/breadboard: a clip lead holding a test lead's tip on a row, and the wound-wire way without one."""
    w, h = 640, 250
    body = []
    def strip(x):  # a piece of breadboard, seen from the side, with a few holes
        out = [f'<rect x="{x}" y="190" width="200" height="30" rx="3" fill="#f2efe6" stroke="{RULE}"/>']
        out += [f'<rect x="{x + 18 + k * 24}" y="196" width="6" height="6" fill="#555"/>' for k in range(8)]
        return out
    def tip(x, y):  # a test lead's probe, pointing down to (x, y)
        return [f'<path d="M{x},{y} l-5,-18 h10 z" fill="#c0c0c0" stroke="{INK}"/>',
                f'<rect x="{x - 8}" y="{y - 78}" width="16" height="60" rx="4" fill="#202020"/>',
                line(x, y - 78, x, y - 100, "#202020", 4)]
    def clip(x, y):  # a crocodile clip's jaws, seen from the side
        return [f'<path d="M{x - 12},{y - 6} L{x + 12},{y - 2} L{x + 12},{y + 2} L{x - 12},{y + 6} z" fill="{RED}" stroke="{INK}"/>']
    # with a clip lead
    body += strip(20)
    jx = 20 + 18 + 3 * 24 + 3
    body += [line(jx, 199, jx, 150, BLUE, 3), text(jx - 8, 175, "jumper wire", size=9.5, anchor="end")]
    body += clip(jx, 146)
    body += tip(160, 120)
    body += clip(160, 124)
    body += [f'<path d="M{jx + 12},146 C{jx + 60},175 {110},100 148,124" fill="none" stroke="{RED}" stroke-width="2.5"/>',
             text(122, 96, "clip lead", size=9.5, fill=RED)]
    body += [text(185, 70, "test lead", size=9.5, anchor="start"), text(120, 240, "with a clip lead", size=10.5)]
    # without: a jumper wire wound round the tip
    body += strip(400)
    jx2 = 400 + 18 + 4 * 24 + 3
    body += tip(jx2, 120)
    body += [path([(jx2, 199), (jx2 + 14, 160), (jx2 + 6, 120)], BLUE, 3)]
    body += [f'<ellipse cx="{jx2}" cy="{110 - k * 6}" rx="9" ry="2.5" fill="none" stroke="{BLUE}" stroke-width="2"/>' for k in range(3)]
    body += [text(jx2 - 18, 112, "bare end wound", size=9.5, anchor="end"), text(jx2 - 18, 125, "round the tip", size=9.5, anchor="end"),
             text(500, 240, "without clip leads", size=10.5)]
    body.append(text(w / 2, 18, "the meter's tip held on a breadboard row (drawn, not to scale)", size=10, fill=MUTED))
    return frame(w, h, body)


def _timing():
    """The 555 of practice/timer-astable: its high and low times from its own timing parts (r-10k, r-47k, c-10n)."""
    parts = _parts_values()
    a, b, c = parts["r-10k"]["value"], parts["r-47k"]["value"], parts["c-10n"]["value"]
    return 0.693 * (a + b) * c, 0.693 * b * c


def _plot_axes(left, top, pw, ph, xmax, ymin, ymax, xstep, ystep, xunit, yunit, scale_x=1.0):
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    k = 0
    while k * xstep <= xmax + 1e-12:
        x = left + pw * k * xstep / xmax
        body += [line(x, top + ph, x, top + ph + 5), text(x, top + ph + 18, eng(k * xstep * scale_x, xunit), size=9.5)]
        k += 1
    v = ymin
    while v <= ymax + 1e-9:
        y = top + ph * (1 - (v - ymin) / (ymax - ymin))
        body += [line(left - 5, y, left, y), text(left - 8, y + 4, eng(v, yunit), size=9.5, anchor="end")]
        v += ystep
    return body


def coil_switch(ex):
    """switching/transistor-switch: the 2N7000, driven by the 555's output, switching the battery through R1 and the
    coil; the 1N5817 across the coil, its band towards the supply; the probe on the drain, its ground clip on the common."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "R1": parts["r-1k"]["text"], "L1": parts["l-1m"]["text"], "D1": parts["d-schottky"]["text"]}
        source = c.cell(d, elm, t, "up", 8, plus="end")
        d += elm.Line().right().length(4)
        d += elm.Resistor().down().length(2.6).label(c.label(t, "R1"), "bottom")
        d += (x := elm.Dot())
        d += elm.Inductor2().down().length(2.4).label(c.label(t, "L1"), "bottom")
        d += (drain := elm.Dot())
        d += elm.Line().at(drain.center).left().length(1.6)
        d += elm.Diode().up().toy(x.center).label(c.label(t, "D1"), "left")
        d += elm.Line().tox(x.center)
        d += (q := elm.NFet(anchor="drain").theta(0).at(drain.center).label("Q1\n2N7000", "left", ofst=(0, -0.6)))
        d += elm.Line().at(q.gate).right().length(1.5)
        d += elm.Dot(open=True).label("from the 555's output", "right")
        d += elm.Line().at(drain.center).right().length(0.01)
        d += elm.Line().at(q.source).toy(source.start)
        d += (g := elm.Dot())
        d += elm.Line().at(g.center).tox(source.start)
        d += elm.Line().at(g.center).right().length(1.5)
        d += elm.Dot(open=True).label("ground clip", "right")
        d += elm.Line().at(drain.center).right().length(2.6)
        d += elm.Dot(open=True).label("probe, X10", "right")
    return _schematic(build)[0]


def coil_switch_trace(ex):
    """The drain's voltage over two periods of the 555, expected, drawn from the numbers of coil-switch: near 0 V
    while the 2N7000 is on; at turn-off the supply plus the diode's drop, falling to the supply as the coil's current
    dies away through the diode (its time constant is the coil's own, L over its wire); the supply until the next
    turn-on. The diode's drop is drawn falling with the current: a shape, not a promise."""
    parts = _parts_values()
    vs, l, rc = parts["bt-9v"]["value"], parts["l-1m"]["value"], parts["l-1m"]["resistance"]
    on, off = _timing()
    tau, vf = l / rc, 0.32
    w, h, left, top, pw, ph = 600, 290, 70, 30, 500, 200
    total = 2 * (on + off)
    body = _plot_axes(left, top, pw, ph, total, 0, 10, 250e-6, 2, "s", "V")
    pts = []
    for i in range(0, 801):
        tt = total * i / 800
        ph_ = tt % (on + off)
        v = 0.044 if ph_ < on else vs + vf * math.exp(-(ph_ - on) / tau)
        pts.append((left + pw * tt / total, top + ph * (1 - v / 10)))
    body.append(path(pts, BLUE, 2))
    xo = left + pw * on / total
    body += [text(left + pw * on / total / 2, top + ph - 8, "on", size=10), text(xo + pw * off / total / 2, top + ph * (1 - vs / 10) + 18, "off", size=10)]
    body.append(text(xo + 6, top + ph * (1 - (vs + vf) / 10) - 14, f"about {eng(vs + vf, 'V')}, falling to {eng(vs, 'V')}", size=9.5, anchor="start", fill=BLUE))
    body.append(text(left + pw / 2, h - 6, "time", size=10.5))
    body.append(vertical(18, top + ph / 2, "drain to common"))
    body.append(text(w / 2, 16, "expected, drawn from the numbers, not measured", size=10, fill=MUTED))
    return frame(w, h, body)


def cc_cv(ex):
    """power/charging: a lithium cell's charge, the shape only: constant current while the voltage climbs, then constant
    voltage while the current falls, until the current is small and the charge ends. No values."""
    w, h, left, top, pw, ph = 600, 280, 70, 30, 500, 190
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    t1 = 0.55
    v_pts, i_pts = [], []
    for k in range(0, 401):
        s = k / 400
        if s < t1:
            vv = 0.45 + 0.45 * (1 - math.exp(-3 * s / t1)) / (1 - math.exp(-3)); ii = 0.8
        else:
            vv = 0.9; ii = 0.8 * math.exp(-4 * (s - t1) / (0.92 - t1)) if s < 0.92 else None
        v_pts.append((left + pw * s, top + ph * (1 - vv)))
        if ii is not None:
            i_pts.append((left + pw * s, top + ph * (1 - ii)))
    body += [path(v_pts, RED, 2.2), path(i_pts, BLUE, 2.2)]
    xs = left + pw * t1
    body += [line(xs, top, xs, top + ph, RULE, 1, "4 3"), line(left + pw * 0.92, top, left + pw * 0.92, top + ph, RULE, 1, "4 3")]
    body += [text(left + pw * t1 / 2, top + ph + 18, "constant current", size=10), text((xs + left + pw * 0.92) / 2, top + ph + 18, "constant voltage", size=10),
             text(left + pw * 0.96, top + ph + 18, "stop", size=10)]
    body += [text(left + 8, top + ph * (1 - 0.8) - 8, "current", size=10, anchor="start", fill=BLUE),
             text(left + 8, top + ph * (1 - 0.45) + 16, "voltage", size=10, anchor="start", fill=RED)]
    body.append(text(left + pw / 2, h - 8, "time", size=10.5))
    body.append(text(w / 2, 16, "the shape only: no values", size=10, fill=MUTED))
    return frame(w, h, body)


def gain_waves(ex):
    """switching/amplifier: the input and the output on one time axis, the output the gain times larger and upside
    down (the common-emitter amplifier inverts). The gain from ex amp-gain."""
    g = float(ex["amp-gain"]["gain"])
    w, h, left, top, pw, ph = 600, 280, 50, 30, 520, 200
    mid = top + ph / 2
    body = [line(left, mid, left + pw, mid, RULE, 1), line(left, top, left, top + ph)]
    amp = ph / 2 * 0.9 / g * g
    inp, out = [], []
    for k in range(0, 401):
        s = k / 400
        inp.append((left + pw * s, mid - (ph / 2 * 0.9 / g) * math.sin(4 * math.pi * s)))
        out.append((left + pw * s, mid + (ph / 2 * 0.9) * math.sin(4 * math.pi * s)))
    body += [path(out, RED, 2.2), path(inp, BLUE, 2.2)]
    body += [text(left + pw * 0.125 + 8, mid - ph / 2 * 0.9 / g - 8, "input", size=10, anchor="start", fill=BLUE),
             text(left + pw * 0.375 + 8, mid - ph / 2 * 0.9 - 4, f"output: {ex['amp-gain']['gain']} times as tall, and upside down", size=10, anchor="start", fill=RED)]
    body.append(text(left + pw / 2, h - 8, "time", size=10.5))
    body.append(text(w / 2, 16, "drawn from the gain the two resistors set, not measured", size=10, fill=MUTED))
    return frame(w, h, body)


def coil_step(ex):
    """power/switching: the 555's output switching the coil and R1 in series to the common, the 1N5817 a catch diode
    from the common to the output, its band at the output; channel 1 on the output, channel 2 on the row between the
    coil and the resistor; both ground clips on the common."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"R1": parts["r-1k"]["text"], "L1": parts["l-1m"]["text"], "D1": parts["d-schottky"]["text"]}
        d += elm.Dot(open=True).label("555 output\n(pin 3)", "left")
        d += elm.Line().right().length(1.5)
        d += (a := elm.Dot())
        d += elm.Line().at(a.center).up().length(1)
        c.tap(d, elm, "CH1", "top")
        d += elm.Inductor2().at(a.center).right().length(3).label(c.label(t, "L1"))
        d += (b := elm.Dot())
        d += elm.Line().at(b.center).up().length(1)
        c.tap(d, elm, "CH2", "top")
        d += (r := elm.Resistor().at(b.center).down().length(3).label(c.label(t, "R1"), "bottom"))
        d += elm.Line().at(r.end).tox(a.center)
        d += (g := elm.Dot())
        d += elm.Diode().at(g.center).up().toy(a.center).label(c.label(t, "D1"), "top")
        c.clips(d, elm, g.center, generator=False, where="left")
    return _schematic(build)[0]


def coil_step_trace(ex):
    """The two channels of coil-step at the switching edges, expected, drawn from its numbers: channel 2 (the
    resistor's voltage, the coil's current times R1) rising with the time constant after the output goes high, and
    falling through the diode after it goes low. The end level is drawn at the upper end of the range coil-step gives;
    the dashed line is the lower end."""
    parts = _parts_values()
    vs, l, rc, r = parts["bt-9v"]["value"], parts["l-1m"]["value"], parts["l-1m"]["resistance"], parts["r-1k"]["value"]
    tau = l / (r + rc)
    hi, lo = vs * r / (r + rc), (vs - 1.7) * r / (r + rc)
    w, h, left, top, pw, ph = 620, 290, 70, 34, 520, 200
    span = 12 * tau
    body = _plot_axes(left, top, pw, ph, span, 0, 10, 2e-6, 2, "s", "V")
    pts = []
    for i in range(0, 601):
        tt = span * i / 600
        v = hi * (1 - math.exp(-tt / tau)) if tt < 6 * tau else hi * (1 - math.exp(-6)) * math.exp(-(tt - 6 * tau) / tau)
        pts.append((left + pw * tt / span, top + ph * (1 - v / 10)))
    body.append(path(pts, RED, 2.2))
    yl = top + ph * (1 - lo / 10)
    body.append(line(left, yl, left + pw * 0.5, yl, RED, 1, "5 4"))
    x6 = left + pw * 0.5
    body += [line(x6, top, x6, top + ph, RULE, 1, "4 3"), text(left + pw * 0.25, top - 8, "output high: the current rises", size=10),
             text(left + pw * 0.75, top - 8, "output low: it falls through the diode", size=10)]
    xt = left + pw * tau / span
    body += [line(xt, top + ph * (1 - 0.632 * hi / 10), xt, top + ph, MUTED, 1, "2 3"), text(xt + 4, top + ph - 6, "one time constant", size=9, anchor="start", fill=MUTED)]
    body.append(text(left + pw / 2, h - 6, "time", size=10.5))
    body.append(vertical(18, top + ph / 2, "channel 2: across R1"))
    body.append(text(w / 2, h - 22 - 0, "", size=1))
    return frame(w, h, body)


def converter_buck(ex):
    """power/switching: the step-down arrangement, no values: a switch from the input to a node, the diode from the
    common to that node, the coil to the output, the capacitor and the load on the output."""
    def build(d, elm, c):
        d += elm.Dot(open=True).label("in", "left")
        d += elm.Switch().right().label("switch")
        d += (n := elm.Dot())
        d += elm.Inductor2().right().label("coil", ofst=0.35)
        d += (o := elm.Dot())
        d += elm.Line().right().length(1.5)
        d += (o2 := elm.Dot())
        d += elm.Line().right().length(1.5)
        d += elm.Dot(open=True).label("out", "right")
        d += (cap := elm.Capacitor().at(o.center).down().label("capacitor"))
        d += elm.Resistor().at(o2.center).down().toy(cap.end).label("load", "bottom")
        d += (dd := elm.Diode().at((n.center[0], cap.end[1])).up().toy(n.center).label("diode"))
        d += elm.Line().at((n.center[0], cap.end[1])).to((o2.center[0], cap.end[1]))
        d += elm.Ground().at((n.center[0], cap.end[1]))
    return _schematic(build)[0]


def converter_boost(ex):
    """power/switching: the step-up arrangement, no values: the coil from the input to a node, the switch from that
    node to the common, the diode on to the output, the capacitor and the load on the output."""
    def build(d, elm, c):
        d += elm.Dot(open=True).label("in", "left")
        d += elm.Inductor2().right().label("coil", ofst=0.35)
        d += (n := elm.Dot())
        d += elm.Diode().right().label("diode", ofst=0.3)
        d += (o := elm.Dot())
        d += elm.Line().right().length(1.5)
        d += (o2 := elm.Dot())
        d += elm.Line().right().length(1.5)
        d += elm.Dot(open=True).label("out", "right")
        d += (sw := elm.Switch().at(n.center).down().label("switch"))
        d += elm.Capacitor().at(o.center).down().toy(sw.end).label("capacitor")
        d += elm.Resistor().at(o2.center).down().toy(sw.end).label("load", "bottom")
        d += elm.Line().at(sw.end).tox(o2.center)
        d += elm.Ground().at(sw.end)
    return _schematic(build)[0]


def rail_load(ex):
    """power/rails: a source with its own resistance, the rail it feeds, and a load on the rail; the rail's voltage
    is the source's less the drop across its own resistance."""
    def build(d, elm, c):
        d += (b := elm.Battery().up().length(3).label("source", "left"))
        d += elm.Resistor().right().length(2.5).label("its own\nresistance")
        d += (n := elm.Dot(open=True).label("the rail", "top"))
        d += elm.Line().right().length(2)
        d += (r := elm.Resistor().down().toy(b.start).label("load", "right"))
        d += elm.Line().tox(b.start)
    return _schematic(build)[0]


def reverse_diode(ex):
    """power/protection: the 9 V battery, the 1N5817 in series and a kit resistor as the load; the meter's points on
    the diode and on the resistor. Reversing the battery's connection on the breadboard is the second half."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "D1": parts["d-schottky"]["text"], "R1": parts["r-1k"]["text"]}
        source = c.cell(d, elm, t, "up", 5, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Diode().right().length(2.5).label(c.label(t, "D1"))
        d += elm.Line().right().length(1)
        d += (r := elm.Resistor().down().toy(source.start).label(c.label(t, "R1"), "right"))
        d += elm.Line().tox(source.start)
    return _schematic(build)[0]


def comparator_levels(ex):
    """switching/comparator: the output against the wiper's voltage, with the levels of comparator-levels: the output
    high below the lower level, low above the upper one, and between them it keeps what it had. The upper level is a
    range (the output's high level is a range by the sheet); it is drawn at its middle with its range written."""
    q = ex["comparator-levels"]
    num = lambda s: float(str(s).split()[0].replace("\u00a0", " ").split()[0])
    vs, ref, vl = 5.0, num(q["ref"].replace("\xa0", " ")), num(q["vl"].replace("\xa0", " "))
    lo_hi = [float(x) for x in q["vh"].replace(" V", "").split(" to ")]
    vh, span = sum(lo_hi) / 2, num(q["span_hi"].replace("\xa0", " "))
    vhigh = vs - 0.75
    w, h, left, top, pw, ph = 600, 310, 70, 40, 480, 210
    X = lambda v: left + pw * v / span
    Y = lambda v: top + ph * (1 - v / vs)
    body = _plot_axes(left, top, pw, ph, span, 0, vs, 0.5, 1, "V", "V")
    body += [path([(X(0), Y(vhigh)), (X(vh), Y(vhigh)), (X(vh), Y(0.02)), (X(span), Y(0.02))], RED, 2.2),
             path([(X(span), Y(0.02) - 6), (X(vl), Y(0.02) - 6), (X(vl), Y(vhigh) + 6), (X(0), Y(vhigh) + 6)], BLUE, 1.8)]
    body += [text(X(vh) + 6, Y(vhigh * 0.55), f"rising: {q['vh']}", size=9.5, anchor="start", fill=RED),
             text(X(vl) - 6, Y(vhigh * 0.35), f"falling: {q['vl']}", size=9.5, anchor="end", fill=BLUE),
             line(X(ref), top, X(ref), top + ph, MUTED, 1, "3 3"), text(X(ref), top - 22, f"reference {q['ref']}", size=9.5, fill=MUTED),
             path([(X(vl), top - 6), (X(vh), top - 6)], INK, 1), line(X(vl), top - 10, X(vl), top - 2), line(X(vh), top - 10, X(vh), top - 2),
             text(X(vh) + 6, top - 4, f"the gap: {q['gap']}", size=9.5, anchor="start")]
    body.append(text(left + pw / 2, h - 6, "the wiper's voltage", size=10.5))
    body.append(vertical(18, top + ph / 2, "output"))
    return frame(w, h, body)


def feedback_loop(ex):
    """switching/opamp: the non-inverting stage: the signal to the plus input; R2 from the output back to the minus
    input; R1 from the minus input to the common."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"R1": parts["r-10k"]["text"], "R2": parts["r-100k"]["text"]}
        d += (o := elm.Opamp(leads=True).flip())  # plus input on top, minus below
        d += elm.Line().at(o.in2).left().length(1.2)
        d += elm.Dot(open=True).label("signal in", "left")
        d += elm.Line().at(o.in1).left().length(0.6)
        d += (m := elm.Dot())
        d += elm.Line().at(m.center).down().length(1.6)
        d += elm.Resistor().right().tox(o.out).label(c.label(t, "R2"), "bottom")
        d += elm.Line().toy(o.out)
        d += elm.Line().at(o.out).right().length(1)
        d += elm.Dot(open=True).label("out", "right")
        d += elm.Line().at(m.center).left().length(1.2)
        d += elm.Resistor().down().length(2.2).label(c.label(t, "R1"))
        d += elm.Ground()
    return _schematic(build)[0]


def attenuator(ex):
    """switching/attenuator: a divider from the battery, and the probe at X10 with the input it feeds drawn as a divider
    of ratio ten, with no values (no source of ours gives the resistances inside the probe or the input)."""
    parts = _parts_values()

    def build(d, elm, c):
        t = {"BT1": parts["bt-9v"]["text"], "R1": parts["r-1m"]["text"], "R2": parts["r-100k"]["text"]}
        source = c.cell(d, elm, t, "up", 5, plus="end")
        d += elm.Line().right().length(2)
        d += elm.Resistor().down().length(2.2).label(c.label(t, "R1"), "bottom")
        d += (n := elm.Dot())
        d += elm.Resistor().down().toy(source.start).label(c.label(t, "R2"), "bottom")
        d += elm.Line().tox(source.start)
        d += elm.Line().at(n.center).right().length(1.5)
        d += elm.Dot(open=True).label("out", "right")
        # the probe and the input, a divider of ratio ten
        x0 = n.center[0] + 6
        top = (x0, source.end[1])
        d += elm.Dot(open=True).at(top).label("probe tip", "top")
        d += elm.Resistor().at(top).down().length(2.2).label("in the probe", "bottom")
        d += (m := elm.Dot())
        d += elm.Resistor().down().toy(source.start).label("the input", "bottom")
        d += elm.Ground()
        d += elm.Line().at(m.center).right().length(1.5)
        d += elm.Dot(open=True).label("what the input\nsees: a tenth", "right")
    return _schematic(build)[0]


def rc_clock(ex):
    """time/rc-clock: practice/relaxation's capacitor between its two levels over two periods, worked from the kit's
    values: rising towards the output's high level from the lower level to the upper, falling towards the common."""
    parts = _parts_values()
    vs, drop = parts["bt-9v"]["value"], parts["u-opamp"]["high_drop"]
    r, c = parts["r-100k"]["value"], parts["c-10n"]["value"]
    top = vs - drop
    upper, lower = (vs + top) / 3, vs / 3
    rise = r * c * math.log((top - lower) / (top - upper)); fall = r * c * math.log(upper / lower)
    period = rise + fall
    w, h, left, top_, pw, ph = 600, 280, 70, 30, 500, 190
    span = 2 * period
    body = _plot_axes(left, top_, pw, ph, span, 0, 9, 0.5e-3, 3, "s", "V")
    Y = lambda v: top_ + ph * (1 - v / 9)
    pts = []
    for i in range(0, 601):
        tt = span * i / 600; ph_ = tt % period
        v = top - (top - lower) * math.exp(-ph_ / (r * c)) if ph_ < rise else upper * math.exp(-(ph_ - rise) / (r * c))
        pts.append((left + pw * tt / span, Y(v)))
    body.append(path(pts, BLUE, 2.2))
    for lv, name in ((upper, "upper level"), (lower, "lower level")):
        body += [line(left, Y(lv), left + pw, Y(lv), MUTED, 1, "4 3"), text(left + pw + 4, Y(lv) + 4, name, size=9, anchor="start", fill=MUTED)]
    xr = left + pw * rise / span
    body += [text(left + pw * rise / span / 2, Y(lower) + 16, "rise", size=10), text(xr + pw * fall / span / 2, Y(lower) + 16, "fall", size=10)]
    body.append(text(left + pw / 2, h - 6, "time", size=10.5))
    body.append(vertical(18, top_ + ph / 2, "the capacitor"))
    body.append(text(w / 2, 16, "worked from the kit's values, not measured", size=10, fill=MUTED))
    return frame(w + 60, h, body)


def timer_astable_wave(ex):
    """time/timer: practice/timer-astable's capacitor between a third and two thirds of the supply, and the output, high
    while the capacitor charges through both resistors and low while it empties through one; from the kit's values."""
    parts = _parts_values()
    vs = parts["bt-9v"]["value"]
    a, b, c = parts["r-10k"]["value"], parts["r-47k"]["value"], parts["c-10n"]["value"]
    th, tl = 0.693 * (a + b) * c, 0.693 * b * c
    period = th + tl
    w, h, left, top_, pw = 600, 330, 70, 30, 500
    span = 2 * period
    ph1, gap, ph2 = 170, 30, 70
    Y1 = lambda v: top_ + ph1 * (1 - v / vs)
    Y2 = lambda v: top_ + ph1 + gap + ph2 * (1 - v / vs)
    body = _plot_axes(left, top_, pw, ph1, span, 0, vs, 250e-6, 3, "s", "V")
    pts, out = [], []
    for i in range(0, 801):
        tt = span * i / 800; ph_ = tt % period
        if ph_ < th:
            v = vs - (vs - vs / 3) * math.exp(-ph_ / ((a + b) * c)); o = vs - 1.7
        else:
            v = (2 * vs / 3) * math.exp(-(ph_ - th) / (b * c)); o = 0.0
        x = left + pw * tt / span
        pts.append((x, Y1(v))); out.append((x, Y2(o)))
    body += [path(pts, BLUE, 2.2), path(out, RED, 2.2)]
    body += [line(left, top_ + ph1 + gap + ph2, left + pw, top_ + ph1 + gap + ph2), line(left, top_ + ph1 + gap, left, top_ + ph1 + gap + ph2)]
    for frac, name in ((2 / 3, "two thirds"), (1 / 3, "a third")):
        body += [line(left, Y1(frac * vs), left + pw, Y1(frac * vs), MUTED, 1, "4 3"), text(left + pw + 4, Y1(frac * vs) + 4, name, size=9, anchor="start", fill=MUTED)]
    body += [text(left + 8, Y1(vs) + 14, "the capacitor", size=10, anchor="start", fill=BLUE),
             text(left + 8, Y2(vs) - 4, "the output", size=10, anchor="start", fill=RED)]
    body.append(text(left + pw / 2, h - 6, "time (the axis is the capacitor's)", size=10.5))
    body.append(text(w / 2, 16, "worked from the kit's values and the sheet's equations, not measured", size=10, fill=MUTED))
    return frame(w + 60, h, body)


def gate_count(ex):
    """time/counting: a counter counts a signal's rising edges inside a gate. Drawn with fewer edges than the example's
    count, which the labels give from ex gate-count."""
    q = ex["gate-count"]
    w, h, left, pw = 620, 220, 40, 540
    body = []
    n = 14
    y0, y1 = 140, 100
    pts = [(left, y0)]
    for k in range(n):
        x = left + pw * k / n
        pts += [(x, y0), (x, y1), (x + pw / n / 2, y1), (x + pw / n / 2, y0)]
    pts.append((left + pw, y0))
    body.append(path(pts, BLUE, 2))
    g0, g1 = left + pw * 2 / n - 6, left + pw * 12 / n - 6
    body += [f'<rect x="{g0:.1f}" y="70" width="{g1 - g0:.1f}" height="90" fill="{BLUE}" fill-opacity="0.06" stroke="{INK}" stroke-dasharray="5 3"/>',
             text((g0 + g1) / 2, 62, f"the gate: {q['windows']} windows of {q['window']}, {q['gate']} in all" if q['windows'] != "1" else f"the gate: {q['gate']}", size=10.5)]
    for k in range(2, 12):
        x = left + pw * k / n
        body.append(f'<circle cx="{x:.1f}" cy="{y1 - 8}" r="2.5" fill="{RED}"/>')
    body += [text((g0 + g1) / 2, 185, f"a {q['frequency']} signal: {q['edges']} rising edges counted in {q['gate']}, so the count steps by {q['step']}", size=10, fill=RED),
             text(w / 2, 22, "drawn with fewer edges than it counts", size=10, fill=MUTED)]
    return frame(w, h, body)


def ne555_block(ex):
    """time/timer: our block drawing of what the NE555's sheet says is inside it (ds-ne555 block): a divider of three
    equal resistors, two comparators, a latch, the output stage and the discharge transistor. Pins by name."""
    w, h = 680, 330
    body = []
    def box(x, y, bw, bh, label, fill="#eef3f8"):
        return [f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="{fill}" stroke="{INK}"/>', text(x + bw / 2, y + bh / 2 + 4, label, size=10)]
    body += [f'<rect x="20" y="20" width="600" height="290" rx="8" fill="none" stroke="{RULE}" stroke-width="1.5"/>']
    # divider
    for k in range(3):
        y = 60 + k * 70
        body += [f'<rect x="60" y="{y}" width="16" height="40" fill="none" stroke="{INK}"/>', line(68, y + 40, 68, y + 70)]
    body += [line(68, 40, 68, 60), text(68, 34, "VCC", size=9.5), line(68, 270, 68, 290), text(68, 302, "GND", size=9.5),
             text(84, 104, "2/3", size=9, anchor="start", fill=MUTED), text(84, 194, "1/3", size=9, anchor="start", fill=MUTED)]
    # comparators
    body += box(150, 85, 110, 50, "comparator") + box(150, 175, 110, 50, "comparator")
    body += [line(68, 110, 150, 110), line(68, 200, 150, 200), text(130, 104, "", size=1)]
    body += [line(110, 95, 150, 95), line(110, 95, 110, 50), text(110, 44, "THRES", size=9.5), line(110, 215, 150, 215), line(110, 215, 110, 275), text(110, 288, "TRIG", size=9.5)]
    body += [line(68, 110, 34, 110), text(26, 126, "CONT", size=9, anchor="start")]
    # latch, output, discharge
    body += box(320, 130, 90, 60, "latch") + box(470, 90, 110, 44, "output stage") + box(470, 190, 110, 44, "discharge")
    body += [line(260, 110, 320, 145), line(260, 200, 320, 175), line(410, 150, 470, 112), line(410, 170, 470, 212),
             line(580, 112, 610, 112), text(612, 116, "OUT", size=9.5, anchor="start"), line(580, 212, 610, 212), text(612, 216, "DISCH", size=9.5, anchor="start"),
             line(365, 130, 365, 60), text(365, 52, "RESET", size=9.5)]
    body.append(text(w / 2, 324, "our drawing of what the sheet says is inside (not the maker's figure)", size=9.5, fill=MUTED))
    return frame(w, h + 6, body)


def crystal_oscillator(ex):
    """time/oscillator: a chip's oscillator as its sheet draws it in words: an inverting amplifier between XTAL1 and
    XTAL2, the crystal (or resonator) across the two pins, and two equal capacitors from the pins to the common."""
    import schemdraw.logic as logic

    def build(d, elm, c):
        d += (a := elm.Dot().label("XTAL1", "left"))
        d += logic.Not().right().at(a.center).label("inside the chip", "top", ofst=0.3)
        d += elm.Line().right().length(0.5)
        d += (b := elm.Dot().label("XTAL2", "right"))
        d += elm.Line().at(a.center).up().length(1.6)
        d += elm.Crystal().right().tox(b.center).label("crystal or resonator", "top")
        d += elm.Line().toy(b.center)
        d += elm.Capacitor().at(a.center).down().length(2).label("C1", "top")
        d += elm.Ground()
        d += elm.Capacitor().at(b.center).down().length(2).label("C2", "bottom")
        d += elm.Ground()
    return _schematic(build)[0]


def _two_traces(w, h, left, pw, top1, ph1, top2, ph2, span, f1, lo1, hi1, f2, lo2, hi2, c1, c2, name1, name2, xunit_step, note, ticks1=True,
                name2_x=None):
    """Two channels on one time axis, each on its own scale, as the oscilloscope shows them."""
    body = _plot_axes(left, top2, pw, ph2, span, lo2, hi2, xunit_step, (hi2 - lo2) / 2, "s", "V")
    body += [line(left, top1 + ph1, left + pw, top1 + ph1, RULE, 1), line(left, top1, left, top1 + ph1)]
    for v in ((lo1, (lo1 + hi1) / 2, hi1) if ticks1 else ()):
        y = top1 + ph1 * (1 - (v - lo1) / (hi1 - lo1))
        body += [line(left - 5, y, left, y), text(left - 8, y + 4, eng(v, "V"), size=9.5, anchor="end")]
    for f, lo, hi, top, ph, col in ((f1, lo1, hi1, top1, ph1, c1), (f2, lo2, hi2, top2, ph2, c2)):
        pts = [(left + pw * k / 600, top + ph * (1 - (f(span * k / 600) - lo) / (hi - lo))) for k in range(601)]
        body.append(path(pts, col, 2))
    body += [text(left + 8, top1 + 12, name1, size=10, anchor="start", fill=c1), text(left + 8 if name2_x is None else name2_x, top2 + 12, name2, size=10, anchor="start", fill=c2),
             text(w / 2, 16, note, size=10, fill=MUTED)]
    return body


def switch_trace(ex):
    """practice/transistor-switch: the generator's square on channel 1 and the collector on channel 2, expected: the
    collector low while the base is driven, at the battery less the LED's drop at a tiny current while it is not."""
    parts = _parts_values()
    vs, low, sat = parts["bt-9v"]["value"], parts["led-red"]["forward_low"], parts["q-npn"]["saturation"]
    drive, f = 3.0, 1000.0
    span = 2 / f
    sq = lambda tt: drive if (tt * f) % 1 < 0.5 else 0.0
    col = lambda tt: sat if (tt * f) % 1 < 0.5 else vs - low
    w, h = 600, 330
    body = _two_traces(w, h, 70, 500, 30, 100, 160, 130, span, sq, 0, 4, col, 0, 9, BLUE, RED,
                       "channel 1: the generator's square", "channel 2: the collector", 0.25e-3,
                       "expected, from the circuit's numbers, not measured")
    body.append(text(70 + 250, h - 6, "time", size=10.5))
    return frame(w, h, body)


def rectifier_trace(ex):
    """practice/rectifier: the shape of the wave after R3 and C2, centred a little below zero, and the output: the
    half-wave peaks with the capacitor emptying through R1 between them. The ripple is worked from R1 and C1 at the
    faster frequency; the heights are left off, since the generator's level differs from board to board."""
    parts = _parts_values()
    tau = parts["r-100k"]["value"] * parts["c-100n"]["value"]
    f = 1000.0
    span = 3 / f
    shift = 0.1
    inp = lambda tt: math.sin(2 * math.pi * f * tt) - shift
    def out(tt):
        # the capacitor follows the input's top less the diode, then empties through R1 until the next top
        ph = (tt * f) % 1
        peak_t = 0.25
        if 0.2 <= ph <= 0.25:
            return (math.sin(2 * math.pi * ph) - shift) - 0.25
        since = (ph - peak_t) % 1
        return (1 - shift - 0.25) * math.exp(-since / (f * tau))
    w, h, left, top, pw, ph = 600, 290, 50, 34, 520, 210
    mid = top + ph / 2
    Y = lambda v: mid - v * ph / 2.4
    body = [line(left, mid, left + pw, mid, RULE, 1), line(left, top, left, top + ph)]
    body.append(path([(left + pw * k / 600, Y(inp(span * k / 600))) for k in range(601)], BLUE, 2))
    body.append(path([(left + pw * k / 600, Y(out(span * k / 600))) for k in range(601)], RED, 2.2))
    body += [text(left + 6, top + 10, "after R3 and C2", size=10, anchor="start", fill=BLUE),
             text(left + pw - 6, top + 10, "the output, with its ripple", size=10, anchor="end", fill=RED),
             text(left - 6, mid + 4, "0", size=9.5, anchor="end"),
             text(w / 2, 16, "the shape, expected: the ripple worked from R1 and C1, no heights", size=10, fill=MUTED),
             text(left + pw / 2, h - 6, "time", size=10.5)]
    return frame(w, h, body)


def opamp_trace(ex):
    """practice/opamp: channel 1's small sine and channel 2's, in phase and the gain times taller, on their own scales."""
    gain = 11.0
    f = 1000.0
    span = 2 / f
    a = 0.025
    w, h = 600, 330
    body = _two_traces(w, h, 70, 500, 30, 100, 160, 130, span, lambda tt: a * math.sin(2 * math.pi * f * tt), -0.04, 0.04,
                       lambda tt: gain * a * math.sin(2 * math.pi * f * tt), -0.4, 0.4, BLUE, RED,
                       "channel 1: the input", "channel 2: the output, in step with it", 0.25e-3,
                       "expected, from the circuit's numbers, not measured")
    body.append(text(70 + 250, h - 6, "time", size=10.5))
    return frame(w, h, body)


def relaxation_trace(ex):
    """practice/relaxation: the capacitor between its two levels, and the output beneath it, high while the capacitor
    rises and low while it falls; from the kit's values."""
    parts = _parts_values()
    vs, drop = parts["bt-9v"]["value"], parts["u-opamp"]["high_drop"]
    r, c = parts["r-100k"]["value"], parts["c-10n"]["value"]
    top = vs - drop
    upper, lower = (vs + top) / 3, vs / 3
    rise = r * c * math.log((top - lower) / (top - upper)); fall = r * c * math.log(upper / lower)
    period = rise + fall
    span = 2 * period
    def cap(tt):
        ph = tt % period
        return top - (top - lower) * math.exp(-ph / (r * c)) if ph < rise else upper * math.exp(-(ph - rise) / (r * c))
    outp = lambda tt: top if tt % period < rise else 0.0
    w, h = 600, 330
    body = _two_traces(w, h, 70, 500, 30, 100, 160, 130, span, cap, 0, 9, outp, 0, 9, BLUE, RED,
                       "the capacitor", "the output", 0.5e-3, "worked from the kit's values, not measured")
    body.append(text(70 + 250, h - 6, "time", size=10.5))
    return frame(w, h, body)


def oneshot_trace(ex):
    """practice/timer-oneshot: the capture after the button: the output high for 1.1 R C, the capacitor climbing to two
    thirds of the supply, then emptied at once; from the kit's values and the sheet's equation."""
    parts = _parts_values()
    vs, r, c = parts["bt-9v"]["value"], parts["r-47k"]["value"], parts["c-10u"]["value"]
    tw = 1.1 * r * c
    span = 1.0
    t0 = 0.25 * span
    cap = lambda tt: 0.0 if tt < t0 or tt > t0 + tw else vs * (1 - math.exp(-(tt - t0) / (r * c)))
    outp = lambda tt: vs - 1.7 if t0 <= tt <= t0 + tw else 0.0
    w, h = 600, 330
    x0 = 70 + 500 * t0 / span
    # The button's dashed line stands at x0: the capacitor's name sits to its right, clear of it.
    body = _two_traces(w, h, 70, 500, 30, 100, 160, 130, span, outp, 0, 9, cap, 0, 9, RED, BLUE,
                       "the output (no scale)", "the capacitor, up to two thirds", 0.1,
                       "expected, from the kit's values, not measured", ticks1=False, name2_x=x0 + 8)
    body += [line(x0, 30, x0, 290, MUTED, 1, "3 3"), text(x0 + 4, 148, "the button", size=9.5, anchor="start", fill=MUTED)]
    return frame(w, h + 14, body)


def tank_response(ex):
    """practice/tank: channel 2 as a share of channel 1 against frequency, the peak at the resonance and its width at
    71 % marked; worked from the kit's coil (with its wire), capacitor and R1."""
    parts = _parts_values()
    r1, l, wire, c = parts["r-1k"]["value"], parts["l-1m"]["value"], parts["l-1m"]["resistance"], parts["c-100n"]["value"]
    def share(f):
        w_ = 2j * math.pi * f
        both = 1 / (1 / (wire + w_ * l) + w_ * c)
        return abs(both / (r1 + both))
    res = 1 / (2 * math.pi * math.sqrt(l * c))
    lo, hi = res / 10, res * 10
    w, h, left, top, pw, ph = 600, 290, 70, 30, 500, 200
    X = lambda f: left + pw * math.log10(f / lo) / math.log10(hi / lo)
    peak = max(share(res * (0.5 + k / 2000)) for k in range(2000))
    Y = lambda s: top + ph * (1 - s / (peak * 1.1))
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    pts = [(X(lo * (hi / lo) ** (k / 600)), Y(share(lo * (hi / lo) ** (k / 600)))) for k in range(601)]
    body.append(path(pts, BLUE, 2.2))
    for f in (lo, res, hi):
        body += [line(X(f), top + ph, X(f), top + ph + 5), text(X(f), top + ph + 18, eng(f, "Hz", 2), size=9.5)]
    body += [line(left, Y(peak / math.sqrt(2)), left + pw, Y(peak / math.sqrt(2)), MUTED, 1, "4 3"),
             text(left + pw - 4, Y(peak / math.sqrt(2)) - 6, "71 % of the peak: the width", size=9.5, anchor="end", fill=MUTED),
             text(X(res), Y(peak) - 8, "the resonance", size=10)]
    body.append(text(left + pw / 2, h - 6, "frequency (a log scale)", size=10.5))
    body.append(vertical(18, top + ph / 2, "channel 2 / channel 1"))
    body.append(text(w / 2, 16, "worked from the kit's values, not measured", size=10, fill=MUTED))
    return frame(w, h, body)


def tank_ring(ex):
    """practice/tank: channel 2 just after a rising edge of a square through R1: the coil and the capacitor ring at
    their resonance and die away; worked by stepping the circuit's two equations from the kit's values."""
    parts = _parts_values()
    r1, l, wire, c = parts["r-1k"]["value"], parts["l-1m"]["value"], parts["l-1m"]["resistance"], parts["c-100n"]["value"]
    res = 1 / (2 * math.pi * math.sqrt(l * c))
    span = 8 / res
    dt = span / 4000
    def deriv(vc, il, vin=1.0):
        return ((vin - vc) / r1 - il) / c, (vc - wire * il) / l
    vc, il, pts = 0.0, 0.0, [(0.0, 0.0)]
    for k in range(1, 4001):  # fourth-order Runge-Kutta, so "worked by stepping" is as exact as the drawing needs
        a1 = deriv(vc, il); a2 = deriv(vc + a1[0] * dt / 2, il + a1[1] * dt / 2)
        a3 = deriv(vc + a2[0] * dt / 2, il + a2[1] * dt / 2); a4 = deriv(vc + a3[0] * dt, il + a3[1] * dt)
        vc += dt / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]); il += dt / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        pts.append((k * dt, vc))
    vmax = max(abs(v) for _, v in pts) * 1.15
    w, h, left, top, pw, ph = 600, 280, 50, 30, 520, 200
    mid = top + ph / 2
    body = [line(left, mid, left + pw, mid, RULE, 1), line(left, top, left, top + ph)]
    body.append(path([(left + pw * tt / span, mid - v / vmax * ph / 2) for tt, v in pts], RED, 2))
    body += [text(left + 6, top + 10, "channel 2, just after the edge", size=10, anchor="start", fill=RED),
             text(left - 6, mid + 4, "0", size=9.5, anchor="end"),
             text(left + pw / 2, h - 6, f"time: eight periods of the resonance, {eng(res, 'Hz', 2)}", size=10.5),
             text(w / 2, 16, "the shape, worked from the kit's values, not measured", size=10, fill=MUTED)]
    return frame(w, h, body)


def chip_cutaway(ex):
    w, h = 600, 230
    body = [f'<rect x="150" y="50" width="300" height="130" rx="8" fill="#2b2b2b" stroke="{INK}" stroke-width="1.2"/>',
            f'<rect x="250" y="90" width="100" height="50" fill="#7b8fa6" stroke="{INK}"/>',
            text(300, 120, "the die", size=11, fill="#ffffff")]
    for k in range(4):
        y = 70 + k * 30
        body.append(line(110, y, 150, y, "#c0c0c0", 6))
        body.append(line(450, y, 490, y, "#c0c0c0", 6))
        body.append(path([(250, 100 + k * 10), (170, y)], "#d4a017", 1.2))
        body.append(path([(350, 100 + k * 10), (430, y)], "#d4a017", 1.2))
    body += [text(300, 40, "a chip, its case cut open (drawn, not to scale)", size=10.5, fill=MUTED),
             text(110, 200, "the leads", size=10.5), text(300, 200, "bond wires from the die to the leads", size=10.5, fill="#a07a00"),
             text(490, 200, "the case", size=10.5)]
    return frame(w, h, body)


def package_kinds(ex):
    w, h = 720, 200
    body = []

    def dip(x, y, n=8):
        out = [f'<rect x="{x}" y="{y + 30}" width="90" height="50" rx="4" fill="#2b2b2b" stroke="{INK}"/>',
               f'<path d="M{x},{y + 48} a7,7 0 0 1 0,14" fill="#555"/>']
        for k in range(n // 2):
            out += [line(x + 12 + k * 22, y + 30, x + 12 + k * 22, y + 18, "#c0c0c0", 3),
                    line(x + 12 + k * 22, y + 80, x + 12 + k * 22, y + 92, "#c0c0c0", 3)]
        return out

    def soic(x, y):
        out = [f'<rect x="{x}" y="{y + 38}" width="60" height="34" rx="2" fill="#2b2b2b" stroke="{INK}"/>']
        for k in range(4):
            out += [line(x + 8 + k * 15, y + 38, x + 8 + k * 15, y + 30, "#c0c0c0", 2.5),
                    line(x + 8 + k * 15, y + 72, x + 8 + k * 15, y + 80, "#c0c0c0", 2.5)]
        return out

    def sot23(x, y):
        return [f'<rect x="{x}" y="{y + 45}" width="30" height="20" rx="2" fill="#2b2b2b" stroke="{INK}"/>',
                line(x + 7, y + 65, x + 7, y + 72, "#c0c0c0", 2.5), line(x + 23, y + 65, x + 23, y + 72, "#c0c0c0", 2.5),
                line(x + 15, y + 45, x + 15, y + 38, "#c0c0c0", 2.5)]

    def quad(x, y):
        out = [f'<rect x="{x + 10}" y="{y + 20}" width="70" height="70" fill="#2b2b2b" stroke="{INK}"/>',
               f'<circle cx="{x + 20}" cy="{y + 30}" r="3" fill="#888"/>']
        for k in range(6):
            o = 16 + k * 10
            out += [line(x + 10 + o, y + 20, x + 10 + o, y + 12, "#c0c0c0", 2), line(x + 10 + o, y + 90, x + 10 + o, y + 98, "#c0c0c0", 2),
                    line(x + 10, y + 20 + o, x + 2, y + 20 + o, "#c0c0c0", 2), line(x + 80, y + 20 + o, x + 88, y + 20 + o, "#c0c0c0", 2)]
        return out
    items = [(dip, 30, "DIP-8: through holes"), (soic, 180, "SOIC-8: on the surface"), (sot23, 300, "SOT-23"),
             (lambda x, y: _to92(x, y - 10, ["", "", ""]), 400, "TO-92"), (quad, 560, "leads on four sides")]
    for draw, x, name in items:
        body += draw(x, 30)
        body.append(text(x + 45, 175, name, size=10))
    body.append(text(w / 2, 18, "drawn, not to scale", size=10, fill=MUTED))
    return frame(w, h, body)


def pin_count(ex):
    w, h = 640, 330
    # The DIP-8 stands with its notch at the top, as chips/pins holds it and as the makers' pin drawings print it:
    # lead 1 left of the notch, 2 to 4 down the left side, 5 the lowest on the right, 8 right of the notch.
    bx, by, bw, bh = 120, 50, 90, 210
    body = [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#2b2b2b" stroke="{INK}"/>',
            f'<path d="M{bx + bw / 2 - 14},{by} a14,14 0 0 0 28,0" fill="#555"/>',
            f'<circle cx="{bx + 18}" cy="{by + 22}" r="5" fill="#888"/>']
    for k in range(4):
        y = by + 30 + k * 50
        body += [line(bx, y, bx - 20, y, "#c0c0c0", 4), text(bx - 28, y + 4, str(k + 1), size=12, weight=700, anchor="end"),
                 line(bx + bw, y, bx + bw + 20, y, "#c0c0c0", 4), text(bx + bw + 28, y + 4, str(8 - k), size=12, weight=700, anchor="start")]
    body += [path([(60, by + 20), (60, by + bh + 22), (bx + bw + 60, by + bh + 22), (bx + bw + 60, by + 20)], BLUE, 1.5),
             f'<path d="M{bx + bw + 60},{by + 14} l-4,8 h8 z" fill="{BLUE}"/>',
             text(bx + bw / 2, h - 22, "DIP-8 from above, notch at the top:", size=10),
             text(bx + bw / 2, h - 8, "lead 1 left of the notch, then anticlockwise", size=10)]
    x0, y0, s = 400, 70, 150
    body.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="#2b2b2b" stroke="{INK}"/>')
    body.append(f'<path d="M{x0},{y0 + 18} L{x0 + 18},{y0}" stroke="#ffffff" stroke-width="2"/>')
    body.append(f'<circle cx="{x0 + 22}" cy="{y0 + 22}" r="5" fill="#888"/>')
    for k in range(5):
        o = 25 + k * 25
        body += [line(x0, y0 + o, x0 - 12, y0 + o, "#c0c0c0", 3), line(x0 + o, y0 + s, x0 + o, y0 + s + 12, "#c0c0c0", 3),
                 line(x0 + s, y0 + s - o, x0 + s + 12, y0 + s - o, "#c0c0c0", 3), line(x0 + s - o, y0, x0 + s - o, y0 - 12, "#c0c0c0", 3)]
    body += [text(x0 - 18, y0 + 29, "1", size=11, weight=700, anchor="end"),
             text(x0 + 75, h - 22, "four sides: lead 1 at the marked corner,", size=10),
             text(x0 + 75, h - 8, "then anticlockwise", size=10)]
    return frame(w, h, body)


def io_kinds(ex):
    w, h = 720, 260
    body = []
    panels = ["push-pull output", "open-drain output with its pull-up", "input with a pull-down"]
    for k, name in enumerate(panels):
        x = 30 + k * 235
        body.append(f'<rect x="{x}" y="40" width="210" height="170" rx="6" fill="{WASH}" stroke="{RULE}"/>')
        body.append(text(x + 105, 232, name, size=10.5))
    # push-pull: two switches, one to the supply, one to ground, the output between
    x = 30
    body += [text(x + 40, 62, "+", size=13), line(x + 40, 66, x + 40, 90), line(x + 40, 90, x + 60, 110), line(x + 40, 115, x + 40, 125),
             line(x + 40, 125, x + 150, 125, INK, 1.5), text(x + 170, 129, "out", size=11, anchor="start"),
             line(x + 40, 125, x + 40, 140), line(x + 40, 140, x + 60, 160), line(x + 40, 165, x + 40, 190), text(x + 40, 205, "ground", size=9.5),
             text(x + 100, 100, "can pull up", size=9.5), text(x + 100, 160, "or pull down", size=9.5)]
    # open drain: resistor to supply, one switch to ground
    x = 265
    body += [text(x + 120, 62, "+", size=13), f'<rect x="{x + 112}" y="68" width="16" height="40" fill="none" stroke="{INK}"/>',
             text(x + 140, 92, "pull-up", size=9.5, anchor="start"), line(x + 120, 108, x + 120, 125),
             line(x + 40, 125, x + 190, 125, INK, 1.5), text(x + 190, 118, "out", size=11, anchor="end"),
             line(x + 40, 125, x + 40, 140), line(x + 40, 140, x + 60, 160), line(x + 40, 165, x + 40, 190), text(x + 40, 205, "ground", size=9.5),
             text(x + 70, 152, "only pulls down", size=9.5, anchor="start")]
    # input with pull-down
    x = 500
    body += [line(x + 20, 100, x + 120, 100, INK, 1.5), text(x + 20, 92, "in", size=11, anchor="start"),
             f'<path d="M{x + 120},85 l30,15 l-30,15 z" fill="none" stroke="{INK}"/>', text(x + 135, 130, "the chip", size=9.5),
             line(x + 70, 100, x + 70, 130), f'<rect x="{x + 62}" y="130" width="16" height="40" fill="none" stroke="{INK}"/>',
             text(x + 90, 155, "pull-down", size=9.5, anchor="start"), line(x + 70, 170, x + 70, 190), text(x + 70, 205, "ground", size=9.5)]
    body.append(text(w / 2, 22, "drawn as switches and resistors: what each does, not how it is built", size=10, fill=MUTED))
    return frame(w, h, body)


def datasheet_anatomy(ex):
    w, h = 560, 320
    rows = [("Title, part numbers, what the part is for", "#e3e8ee"), ("Pin table and package", "#eef3e6"),
            ("Absolute maximum ratings: never exceed", "#f6dcd8"), ("Recommended operating conditions: work here", "#fdf1d6"),
            ("Electrical characteristics: min, typical, max, under stated conditions", "#dbe7f5"),
            ("Typical curves", "#ece3f3"), ("Package drawing, dimensions", "#e8e8e8")]
    body = [f'<rect x="88" y="20" width="384" height="280" rx="4" fill="#ffffff" stroke="{INK}"/>']
    for k, (name, colour) in enumerate(rows):
        y = 32 + k * 38
        body.append(f'<rect x="100" y="{y}" width="360" height="30" fill="{colour}" stroke="{RULE}"/>')
        body.append(text(280, y + 19, name, size=9.5))
    body.append(text(w / 2, 314, "the parts of a data sheet, in the order most makers print them (our layout)", size=10, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({
    "pn-junction": pn_junction, "diode-pair": diode_pair, "diode-curve": diode_curve, "diode-kinds": diode_kinds,
    "led-pair": led_pair, "light-sensing-pair": light_sensing_pair, "bjt-pair": bjt_pair, "bjt-junctions": bjt_junctions,
    "fet-pair": fet_pair, "fet-switch": fet_switch, "chip-cutaway": chip_cutaway, "package-kinds": package_kinds,
    "pin-count": pin_count, "clip-lead-tip": clip_lead_tip, "coil-switch": coil_switch, "coil-switch-trace": coil_switch_trace,
    "cc-cv": cc_cv, "gain-waves": gain_waves, "coil-step": coil_step, "coil-step-trace": coil_step_trace,
    "converter-buck": converter_buck, "converter-boost": converter_boost, "rail-load": rail_load, "reverse-diode": reverse_diode,
    "comparator-levels": comparator_levels, "feedback-loop": feedback_loop, "attenuator": attenuator,
    "rc-clock": rc_clock, "crystal-oscillator": crystal_oscillator, "switch-trace": switch_trace, "rectifier-trace": rectifier_trace,
    "opamp-trace": opamp_trace, "relaxation-trace": relaxation_trace, "oneshot-trace": oneshot_trace, "tank-response": tank_response,
    "tank-ring": tank_ring, "timer-astable-wave": timer_astable_wave, "gate-count": gate_count, "ne555-block": ne555_block, "bjt-switch": bjt_switch, "regulator-pair": regulator_pair, "regulator-loop": regulator_loop, "io-kinds": io_kinds, "datasheet-anatomy": datasheet_anatomy,
})


# ---- practice second pass, writer 1 ------------------------------------------------------------------------------
# Expected traces of the practice sections, drawn from the circuits' own values (the parts' numbers, as
# circuits.values gives them) and the formulas their facts use (tools/circuits.py). A shape that is not data (a slow turn
# of the knob, a press held about a second) is said where it is drawn. Text is 10.5 or larger at the usual width of 600,
# so nothing prints under 8 pt.
PS = 10.5


def _values(ident):
    """The numbers of one circuit's parts (ohms, farads, volts), by reference, as its facts get them."""
    import circuits as cs
    data, parts, _, _ = cs.load()
    return cs.values(data[ident], parts)


def _yaxis(left, top, ph, ymin, ymax, ticks):
    """A vertical axis with the ticks given as (value, label)."""
    body = [line(left, top, left, top + ph)]
    for value, label in ticks:
        y = top + ph * (1 - (value - ymin) / (ymax - ymin))
        body += [line(left - 5, y, left, y), text(left - 8, y + 4, label, size=PS, anchor="end")]
    return body


def _xaxis(left, bottom, pw, xmax, ticks):
    """A horizontal axis with the ticks given as (value, label)."""
    body = [line(left, bottom, left + pw, bottom)]
    for value, label in ticks:
        x = left + pw * value / xmax
        body += [line(x, bottom, x, bottom + 5), text(x, bottom + 19, label, size=PS)]
    return body


def _pct(share):
    """A share as a whole percent, for the axes of these drawings."""
    return f"{round(share * 100)} %"


def _rc_square(times, t_ref, half, tau):
    """A 50 % square of 0 and 1 that rises at t_ref and every two halves after it, through one resistor into one
    capacitor, worked exactly: each half period starts where the last one ended and moves toward its level with tau.
    Returns (input, capacitor voltage) at each time asked for."""
    m_lo = math.floor((min(times) - t_ref) / half) - 12  # twelve halves of settling before the first one shown
    m_hi = math.floor((max(times) - t_ref) / half) + 1
    start, value = {}, 0.5
    for m in range(m_lo, m_hi + 1):
        level = 1.0 if m % 2 == 0 else 0.0
        t0 = t_ref + m * half
        start[m] = (t0, value, level)
        value = level + (value - level) * math.exp(-half / tau)
    out = []
    for t in times:
        t0, v0, level = start[math.floor((t - t_ref) / half)]
        out.append((level, level + (v0 - level) * math.exp(-(t - t0) / tau)))
    return out


def pot_roll_trace(ex):
    """practice/pot: the middle leg's voltage in Roll mode, as the knob goes from one end of its travel to the other and
    back. The top is pot_facts' top reading (the battery through R1 and the whole potentiometer); the bottom is 0 V.
    The sixteen seconds are a shape, a slow turn of the knob, not a figure of the parts."""
    import circuits as cs
    v = _values("pot")
    top = v["BT1"] * v["RV1"] / (v["R1"] + v["RV1"])
    span, w, h, left, pt, pw, ph = 16.0, 600, 320, 84, 30, 490, 220
    vmax = top * 1.1
    sweep = lambda t: top * (t / 8.0 if t <= 8.0 else (16.0 - t) / 8.0)
    y_top = pt + ph * (1 - top / vmax)
    body = _yaxis(left, pt, ph, 0, vmax, [(0, "0 V"), (top, cs.volts(top))])
    body.append(line(left, y_top, left + pw, y_top, MUTED, 1, "4 3"))
    body.append(path([(left + pw * k / 600, pt + ph * (1 - sweep(span * k / 600) / vmax)) for k in range(601)], BLUE, 2.2))
    body += [line(left, pt + ph, left + pw, pt + ph)] + [line(left + pw * k * 4.0 / span, pt + ph, left + pw * k * 4.0 / span, pt + ph + 5) for k in range(5)]
    body += [text(left + 8, y_top - 8, "the top reading, knob at the top", size=PS, anchor="start", fill=MUTED),
             text(left + pw / 2, pt + ph + 44, "time, knob turned slowly", size=PS),
             text(w / 2, h - 10, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def slow_rc_trace(ex):
    """practice/slow-rc: the capacitor's voltage in Roll mode: the battery's voltage until the button is pressed, the fall
    to pressed_voltage through R2 at the press, and the rise after the release toward the battery's voltage with
    tau = R1 x C1 (slow_rc_facts). The press at one second and the release at two are a shape, not data."""
    import circuits as cs
    v = _values("slow-rc")
    tau, vb = v["R1"] * v["C1"], v["BT1"]
    vp = vb * v["R2"] / (v["R1"] + v["R2"])
    tau_d = v["R2"] * v["C1"]
    press, release = 1.0, 2.0
    span = release + 5 * tau

    def cap(t):
        if t < press:
            return vb
        if t < release:
            return vp + (vb - vp) * math.exp(-(t - press) / tau_d)
        v_release = vp + (vb - vp) * math.exp(-(release - press) / tau_d)
        return vb - (vb - v_release) * math.exp(-(t - release) / tau)

    w, h, left, pt, pw, ph = 600, 320, 84, 30, 490, 220
    vmax = vb * 1.1
    t1, y1 = release + tau, vb * (1 - math.exp(-1))
    x1, y1p = left + pw * t1 / span, pt + ph * (1 - y1 / vmax)
    body = _yaxis(left, pt, ph, 0, vmax, [(0, "0 V"), (vb, cs.volts(vb))])
    body.append(path([(left + pw * k / 600, pt + ph * (1 - cap(span * k / 600) / vmax)) for k in range(601)], BLUE, 2.2))
    body += [line(x1, pt, x1, pt + ph, MUTED, 1, "4 3"), line(left, y1p, x1, y1p, MUTED, 1, "4 3"),
             text(x1 + 6, y1p + 14, "one time constant: " + cs.volts(y1), size=PS, anchor="start", fill=MUTED)]
    body += [text(left + pw * press / span + 6, pt + 14, "press", size=PS, anchor="start"), text(left + pw * release / span + 6, pt + 30, "release", size=PS, anchor="start")]
    body += _xaxis(left, pt + ph, pw, span, [(k * 10.0, eng(k * 10.0, "s")) for k in range(6)])
    body += [line(left + pw * m / span, pt + ph, left + pw * m / span, pt + ph + 6, INK, 1.2) for m in (press, release)]
    body += [text(left + pw / 2, pt + ph + 44, "time, in Roll mode", size=PS),
             text(w / 2, h - 10, "expected, from the circuit's numbers; the press is a shape, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def rc_step_charge(ex):
    """practice/rc-step: channel 2, the capacitor charging through R1 after the square's step, with one time constant
    (63 %) marked, and the rise from a tenth to nine tenths of its height: a short dashed line from the axis to each
    crossing, a mark dropped from each crossing to the time axis, and a bracket between the two marks labelled with the
    rise (2.2 tau, the rc_facts' rise). The heights are shares of the square's own height, since the generator's level
    differs from board to board."""
    import circuits as cs
    v = _values("rc-step")
    tau = v["R1"] * v["C1"]
    span = 5 * tau
    w, h, left, pt, pw, ph = 600, 340, 84, 30, 490, 220
    vmax = 1.1
    Y = lambda share: pt + ph * (1 - share / vmax)
    X = lambda t: left + pw * t / span
    body = _yaxis(left, pt, ph, 0, vmax, [(0, _pct(0)), (1, _pct(1))])
    body.append(path([(left + pw * k / 600, Y(1 - math.exp(-span * k / 600 / tau))) for k in range(601)], RED, 2.2))
    # one time constant: 63 %
    share63, x1 = 1 - math.exp(-1), X(tau)
    body += [line(left, Y(share63), x1, Y(share63), MUTED, 1, "4 3"), line(x1, pt, x1, pt + ph, MUTED, 1, "4 3"),
             ]
    # the rise: where the charge reaches a tenth and nine tenths, a mark from each down to the time axis
    xa, xb = X(-tau * math.log(0.9)), X(-tau * math.log(0.1))
    # The 63 % label stands right of the nine-tenths mark, at the height of its own level: between the two upright
    # lines it is longer than the room, and the mark ran through it.
    body.append(text(xb + 8, Y(share63) + 4, "one time constant: " + _pct(share63), size=PS, anchor="start", fill=MUTED))
    for share, x_mark in ((0.1, xa), (0.9, xb)):
        body += [line(left, Y(share), x_mark, Y(share), MUTED, 1, "2 3"), line(x_mark, Y(share), x_mark, pt + ph, MUTED, 1, "2 3")]
    body += [text(xa + 8, pt + ph - 8, "a tenth", size=PS, anchor="start", fill=MUTED),
             text(left + 8, Y(0.9) - 8, "nine tenths", size=PS, anchor="start", fill=MUTED)]
    # the bracket between the two marks, under the time axis, labelled with the rise (2.2 tau)
    by = pt + ph + 34
    body += [line(xa, by, xb, by, INK, 1), line(xa, by - 6, xa, by, INK, 1), line(xb, by - 6, xb, by, INK, 1),
             text((xa + xb) / 2, by + 16, "rise, " + eng(2.2 * tau, "s", 2), size=PS)]
    body += _xaxis(left, pt + ph, pw, span, [(k * tau, eng(k * tau, "s")) for k in range(6)])
    body += [text(left + pw / 2, pt + ph + 68, "time after the step", size=PS),
             text(w / 2, h - 8, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def rc_lowpass_xy(ex):
    """practice/rc-lowpass: the filter in XY, channel 1 across and channel 2 up, at a tenth of the cutoff and at the cutoff.
    Channel 2's height and lag are the filter's own: A = 1 / sqrt(1 + (f/fc)^2) and a lag of atan(f/fc), with
    fc = 1 / (2 pi R C) from the parts."""
    import circuits as cs
    v = _values("rc-lowpass")
    fc = 1 / (2 * math.pi * v["R1"] * v["C1"])
    w, h, r, cy = 600, 330, 96, 170
    panels = ((fc / 10, "a tenth of the cutoff, " + eng(fc / 10, "Hz", 2)), (fc, "the cutoff, " + eng(fc, "Hz", 2)))
    body = []
    for index, (f, title) in enumerate(panels):
        cx = 160 + index * 300
        amp = 1 / math.sqrt(1 + (f / fc) ** 2)
        lag = math.atan(f / fc)
        pts = [(cx + r * math.sin(2 * math.pi * k / 360), cy - r * amp * math.sin(2 * math.pi * k / 360 - lag)) for k in range(361)]
        body += [line(cx - r - 10, cy, cx + r + 10, cy, RULE, 1), line(cx, cy - r - 10, cx, cy + r + 10, RULE, 1),
                 path(pts, BLUE, 2.2), text(cx, cy - r - 24, title, size=PS, fill=INK),
                 text(cx, cy + r + 28, "channel 1, across", size=PS, fill=BLUE), vertical(cx - r - 18, cy, "channel 2, up")]
    body.append(text(w / 2, h - 10, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED))
    return frame(w, h, body)


def rc_lowpass_square(ex):
    """practice/rc-lowpass: one square wave through the filter at the frequency the section sets (rc_facts' square), channel 1
    the wave going in and channel 2 the capacitor's voltage: the corners rounded, worked exactly from R1 and C1."""
    v = _values("rc-lowpass")
    import circuits as cs
    tau = v["R1"] * v["C1"]
    f = cs.rc_facts(v)["square_hz"]  # the frequency the section sets, from rc_facts
    half = 1 / (2 * f)
    span = 4 * half
    times = [span * k / 600 for k in range(601)]
    samples = _rc_square(times, 0.0, half, tau)
    w, h, left, pw, ph = 600, 360, 84, 490, 100
    top1, top2 = 44, 190
    body = _yaxis(left, top1, ph, 0, 1.2, [(0, "low"), (1, "high")])
    body += _yaxis(left, top2, ph, 0, 1.2, [(0, "low"), (1, "high")])
    body.append(path([(left + pw * k / 600, top1 + ph * (1 - x / 1.2)) for k, (x, _) in enumerate(samples)], BLUE, 2.2))
    body.append(path([(left + pw * k / 600, top2 + ph * (1 - y / 1.2)) for k, (_, y) in enumerate(samples)], RED, 2.2))
    body += [text(left + 6, top1 - 10, "channel 1: the wave going in", size=PS, anchor="start", fill=BLUE),
             text(left + 6, top2 - 10, "channel 2: the capacitor", size=PS, anchor="start", fill=RED)]
    body += _xaxis(left, top2 + ph, pw, span, [(k * half, eng(k * half, "s")) for k in range(5)])
    body += [text(left + pw / 2, top2 + ph + 44, "time", size=PS),
             text(w / 2, h - 10, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def rc_highpass_bode(ex):
    """practice/rc-highpass: the gain against frequency, a Bode plot of a capacitor into a resistor with the output across
    the resistor: |H| = f / sqrt(f^2 + fc^2), with fc = 1 / (2 pi R C) from the parts, on a logarithmic frequency scale."""
    import circuits as cs
    v = _values("rc-highpass")
    fc = 1 / (2 * math.pi * v["R1"] * v["C1"])
    f0, f1 = fc / 100, fc * 100
    w, h, left, pt, pw, ph = 600, 320, 84, 28, 480, 220
    X = lambda f: left + pw * (math.log10(f) - math.log10(f0)) / (math.log10(f1) - math.log10(f0))
    Y = lambda share: pt + ph * (1 - share)
    body = [line(left, pt + ph, left + pw, pt + ph), line(left, pt, left, pt + ph), vertical(30, pt + ph / 2, "channel 2 as a share of channel 1")]
    for share in (0.0, 0.5, 1.0):
        body += [line(left - 5, Y(share), left, Y(share)), text(left - 8, Y(share) + 4, _pct(share), size=PS, anchor="end")]
    for f in (fc / 10, fc, fc * 10):
        body += [line(X(f), pt + ph, X(f), pt + ph + 5), text(X(f), pt + ph + 19, eng(f, "Hz", 2), size=PS)]
    body.append(path([(X(f), Y(f / math.sqrt(f * f + fc * fc))) for f in (f0 * (f1 / f0) ** (k / 400) for k in range(401))], BLUE, 2.2))
    body += [line(X(fc), pt, X(fc), pt + ph, MUTED, 1, "4 3"),
             text(X(fc) - 8, pt + 14, "the cutoff, " + eng(fc, "Hz", 2), size=PS, anchor="end", fill=MUTED),
             text(left + pw / 2, pt + ph + 44, "frequency, on a logarithmic scale", size=PS),
             text(w / 2, h - 10, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def rc_highpass_spike(ex):
    """practice/rc-highpass: channel 1 the square wave at a tenth of the cutoff, at the duty the section sets, and channel 2
    across the resistor: a spike at each edge that dies away in one time constant. The frequency is highpass_facts' (the
    cutoff's tenth to two figures); the span is the wide view the section's facts choose (time_per_division); the
    trigger point is at EDGES_PRETRIGGER of the span. Both panels have the same scale per volt: channel 2's is twice as tall."""
    import circuits as cs
    v = _values("rc-highpass")
    tau = v["R1"] * v["C1"]
    square = cs.highpass_facts(v)["square_hz"]  # highpass_facts' square wave, to two figures
    half = 1 / (2 * square)
    apart = cs.EDGES_DUTY / square
    after = (1 - cs.EDGES_PRETRIGGER) * cs.SCREEN_DIVISIONS
    wide = cs.time_per_division((apart + 5 * tau) / after)
    span = wide * cs.SCREEN_DIVISIONS
    t_ref = cs.EDGES_PRETRIGGER * span
    times = [span * k / 600 for k in range(601)]
    samples = _rc_square(times, t_ref, half, tau)
    w, h, left, pw, ph, ph2 = 600, 470, 84, 490, 100, 200
    top1, top2 = 44, 190
    body = _yaxis(left, top1, ph, 0, 1.2, [(0, "low"), (1, "high")])
    body += _yaxis(left, top2, ph2, -1.2, 1.2, [(0, "0")])
    body.append(path([(left + pw * k / 600, top1 + ph * (1 - x / 1.2)) for k, (x, _) in enumerate(samples)], BLUE, 2.2))
    body.append(path([(left + pw * k / 600, top2 + ph2 * (1 - ((x - y) + 1.2) / 2.4)) for k, (x, y) in enumerate(samples)], RED, 2.2))
    body += [text(left + 6, top1 - 10, "channel 1: the square wave", size=PS, anchor="start", fill=BLUE),
             text(left + 6, top2 - 10, "channel 2: across the resistor", size=PS, anchor="start", fill=RED)]
    body += _xaxis(left, top2 + ph2, pw, span, [(k * wide, eng(k * wide, "s", 2)) for k in range(0, cs.SCREEN_DIVISIONS + 1, 2)])
    body += [text(left + pw / 2, top2 + ph2 + 44, "time", size=PS),
             text(w / 2, h - 8, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


def rc_highpass_try(ex):
    """practice/rc-highpass: the try setting, a square at ten times the cutoff through the same filter: the edges sharp and
    the flat tops sloping toward zero, worked exactly from R1 and C1 (the frequency is highpass_facts' ten_times_hz). The
    time ticks fall on whole cycles, three figures each; both panels share one scale per volt."""
    import circuits as cs
    v = _values("rc-highpass")
    tau = v["R1"] * v["C1"]
    f = cs.highpass_facts(v)["ten_times_hz"]
    half = 1 / (2 * f)
    period = 1 / f
    span = 3 * period
    times = [span * k / 600 for k in range(601)]
    samples = _rc_square(times, 0.0, half, tau)
    w, h, left, pw, ph, ph2 = 600, 470, 84, 490, 100, 200
    top1, top2 = 44, 190
    body = _yaxis(left, top1, ph, 0, 1.2, [(0, "low"), (1, "high")])
    body += _yaxis(left, top2, ph2, -1.2, 1.2, [(0, "0")])
    body.append(path([(left + pw * k / 600, top1 + ph * (1 - x / 1.2)) for k, (x, _) in enumerate(samples)], BLUE, 2.2))
    body.append(path([(left + pw * k / 600, top2 + ph2 * (1 - ((x - y) + 1.2) / 2.4)) for k, (x, y) in enumerate(samples)], RED, 2.2))
    body += [text(left + 6, top1 - 10, "channel 1: the square wave", size=PS, anchor="start", fill=BLUE),
             text(left + 6, top2 - 10, "channel 2: across the resistor", size=PS, anchor="start", fill=RED)]
    body += _xaxis(left, top2 + ph2, pw, span, [(k * period, eng(k * period, "s", 3)) for k in range(4)])
    body += [text(left + pw / 2, top2 + ph2 + 44, "time", size=PS),
             text(w / 2, h - 8, "expected, from the circuit's numbers, not measured", size=PS, fill=MUTED)]
    return frame(w, h, body)


DRAWINGS.update({  # practice second pass, writer 1
    "pot-roll-trace": pot_roll_trace, "slow-rc-trace": slow_rc_trace, "rc-step-charge": rc_step_charge,
    "rc-lowpass-xy": rc_lowpass_xy, "rc-lowpass-square": rc_lowpass_square, "rc-highpass-bode": rc_highpass_bode,
    "rc-highpass-spike": rc_highpass_spike, "rc-highpass-try": rc_highpass_try,
})



def levels_bands(ex):
    """numbers/levels: the ATmega328P's inputs at its supply, on one voltage scale: below the low limit a pin reads low,
    above the high limit it reads high, and between the two the chip may read either way. The limits are the sheet's
    shares of the supply (examples levels-vil and q-vih); the scale runs from zero to the supply itself."""
    low, high = ex["levels-vil"], ex["q-vih"]
    supply = low["supply_value"]
    w, h, left, top, pw, bar = 600, 200, 60, 60, 480, 40
    x = lambda volts: left + pw * volts / supply
    lo_x, hi_x = x(low["level_value"]), x(high["level_value"])
    base = top + bar
    body = [
        f'<rect x="{left:.1f}" y="{top}" width="{lo_x - left:.1f}" height="{bar}" fill="{BLUE}" fill-opacity="0.22"/>',
        f'<rect x="{lo_x:.1f}" y="{top}" width="{hi_x - lo_x:.1f}" height="{bar}" fill="{WASH}" stroke="{RULE}"/>',
        f'<rect x="{hi_x:.1f}" y="{top}" width="{left + pw - hi_x:.1f}" height="{bar}" fill="{RED}" fill-opacity="0.22"/>',
        line(left, base + 8, left + pw, base + 8),
    ]
    for volts in (0.0, low["level_value"], high["level_value"], supply):
        body.append(line(x(volts), base + 8, x(volts), base + 14))
    body += [
        text((left + lo_x) / 2, top - 14, "reads low", size=PS, fill=BLUE),
        text((lo_x + hi_x) / 2, top - 14, "either way", size=PS, fill=MUTED),
        text((hi_x + left + pw) / 2, top - 14, "reads high", size=PS, fill=RED),
        text(left, base + 28, eng(0.0, "V"), size=PS),
        text(lo_x, base + 28, low["level"], size=PS),
        text(hi_x, base + 28, high["level"], size=PS),
        text(left + pw, base + 28, low["supply"], size=PS),
        text(w / 2, h - 8, "expected: the sheet's limits as shares of the supply, not measured", size=PS, fill=MUTED),
    ]
    return frame(w, h, body)


DRAWINGS.update({"levels-bands": levels_bands})  # numbers/levels


def nand_gate(ex):
    """numbers/logic: one gate of the 74HC00 as the sheet gives it: its symbol, its place among the chip's fourteen pins
    (the sheet's pin table, ds-hc00 pins, read as written), and its function table (the sheet's words on page 10)."""
    sheet = ex["ds-hc00"]
    pins = {name: int(number) for number, name in (item.split(" ", 1) for item in sheet["pins"].split(", "))}
    w, h, top, pitch = 600, 300, 36, 27
    left, right = 230, 370
    body = []
    # the chip: a fourteen-pin package, pin 1 at the top left and the count going down the left and up the right
    body.append(f'<rect x="{left}" y="{top}" width="{right - left}" height="{7 * pitch}" fill="{WASH}" stroke="{INK}" stroke-width="1.2"/>')
    body.append(f'<circle cx="{left + 6}" cy="{top + 6}" r="2.5" fill="{INK}"/>')
    gate = {"1A", "1B", "1Y", "VCC", "GND"}
    for k in range(7):
        y = top + pitch * k + pitch / 2
        left_pin, right_pin = k + 1, 14 - k
        body.append(line(left - 14, y, left, y, INK, 1.2))
        body.append(line(right, y, right + 14, y, INK, 1.2))
        ln = [n for n, num in pins.items() if num == left_pin][0]
        rn = [n for n, num in pins.items() if num == right_pin][0]
        body.append(text(left - 18, y + 4, str(left_pin), size=PS, anchor="end", fill=MUTED))
        body.append(text(right + 18, y + 4, str(right_pin), size=PS, anchor="start", fill=MUTED))
        body.append(text(left + 6, y + 4, ln, size=PS, anchor="start", fill=BLUE if ln in gate else INK, weight=600 if ln in gate else 400))
        body.append(text(right - 6, y + 4, rn, size=PS, anchor="end", fill=BLUE if rn in gate else INK, weight=600 if rn in gate else 400))
    body.append(text((left + right) / 2, top + 7 * pitch + 22, "the 74HC00: gate 1 and the power pins in blue", size=PS, fill=MUTED))
    # the symbol: a NAND gate, drawn from inputs A and B to the output Y with the inversion bubble
    x0, t, hgt = 60, 120, 60
    r, xc = hgt / 2, x0 + 30
    body.append(f'<path d="M {x0} {t} L {xc} {t} A {r} {r} 0 0 1 {xc} {t + hgt} L {x0} {t + hgt} Z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    body.append(f'<circle cx="{xc + r + 5}" cy="{t + r}" r="5" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    body.append(line(x0 - 26, t + r / 2, x0, t + r / 2, INK, 1.4))
    body.append(line(x0 - 26, t + 3 * r / 2, x0, t + 3 * r / 2, INK, 1.4))
    body.append(line(xc + r + 10, t + r, xc + r + 34, t + r, INK, 1.4))
    body.append(text(x0 - 30, t + r / 2 + 4, "A", size=PS, anchor="end"))
    body.append(text(x0 - 30, t + 3 * r / 2 + 4, "B", size=PS, anchor="end"))
    body.append(text(xc + r + 38, t + r + 4, "Y", size=PS, anchor="start"))
    body.append(text(x0 + 30, t + hgt + 26, "one gate, NAND", size=PS, fill=MUTED))
    # the function table, as the sheet's words give it
    tx, ty = 430, top + 16
    body.append(text(tx + 22, ty, "A", size=PS, weight=600))
    body.append(text(tx + 66, ty, "B", size=PS, weight=600))
    body.append(text(tx + 110, ty, "Y", size=PS, weight=600))
    body.append(line(tx, ty + 8, tx + 130, ty + 8, RULE, 1))
    for k, (a, b, y) in enumerate([("L", "L", "H"), ("L", "H", "H"), ("H", "L", "H"), ("H", "H", "L")]):
        yy = ty + 30 + 26 * k
        body += [text(tx + 22, yy, a, size=PS), text(tx + 66, yy, b, size=PS), text(tx + 110, yy, y, size=PS, weight=600)]
    body.append(text(tx + 65, ty + 30 + 26 * 4 + 10, "from the sheet's function table", size=PS, fill=MUTED))
    body.append(text(w / 2, h - 8, "drawn from the sheet's pin table and function table, not measured", size=PS, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({"nand-gate": nand_gate})  # numbers/logic


def placeholder(ident):
    w, h = 560, 120
    body = [f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" fill="{WASH}" stroke="{RED}" stroke-width="1.5" '
            f'stroke-dasharray="6 4"/>', text(w / 2, h / 2 + 5, f"Figure to come: {ident}", size=13, fill=RED)]
    return frame(w, h, body)


def catalogue():
    return yaml.safe_load((REPO / "course/figures.yml").read_text())["figures"]


def svg(ident, examples):
    """(svg, finished) for a figure of course/figures.yml."""
    if ident in DRAWINGS:
        return DRAWINGS[ident](examples), True
    return placeholder(ident), False


# ---- between voltages and numbers (the course senior) --------------------------------------------------------------
# Three drawings of the chapter's first sections. Text is 10.5 at the usual width of 600. What is a number of the instrument
# (a rate, a frequency, a step) is read through course.resolved(); the count of samples to a cycle in the first drawing is a
# drawing's choice and is said so in its docstring.

def _dot(x, y, r=3.6, colour=BLUE):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}"/>'


def sampling_dots(ex):
    """between/sampling: a wave, eight samples to a cycle (a drawing's choice, not the instrument's rate), the samples marked
    and joined by straight lines, as the picture joins them."""
    w, h, left, top, pw, ph = 600, 250, 40, 30, 520, 160
    cycles, per = 2.0, 8
    mid, amp = top + ph / 2, ph / 2 - 10
    fine = [(left + pw * k / 400, mid - amp * math.sin(2 * math.pi * cycles * k / 400)) for k in range(401)]
    marks = [(left + pw * k / (cycles * per), mid - amp * math.sin(2 * math.pi * k / per)) for k in range(int(cycles * per) + 1)]
    body = [line(left, mid, left + pw, mid, RULE, 1), path(fine, MUTED, 1.4), path(marks, BLUE, 2.2)]
    body += [_dot(x, y) for x, y in marks]
    body += [text(left + 4, top + ph + 22, "the wave", size=10.5, anchor="start", fill=MUTED),
             text(left + pw / 2, top + ph + 22, "the samples, joined by straight lines", size=10.5, fill=BLUE),
             text(left + pw, top + ph + 22, "time", size=10.5, anchor="end")]
    return frame(w, h, body)


def codes_staircase(ex):
    """between/to-number: a rising ramp and the staircase of codes the converter keeps of it: every step one code. Five steps is a
    drawing's choice, not a figure of the instrument (the firmware gives no value for one code)."""
    n = 5
    w, h, left, top, pw, ph = 600, 290, 90, 24, 400, 200
    stairs = []
    for k in range(n):
        x0, x1 = left + pw * k / n, left + pw * (k + 1) / n
        y = top + ph - ph * (k + 1) / (n + 1)
        stairs += [(x0, y), (x1, y)]
    ramp = [(left, top + ph - ph * 0.5 / (n + 1)), (left + pw, top + ph - ph * (n + 0.5) / (n + 1))]
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph), path(ramp, MUTED, 1.6), path(stairs, BLUE, 2.2)]
    for k in range(n):
        y = top + ph - ph * (k + 1) / (n + 1)
        body += [line(left - 5, y, left, y), text(left - 8, y + 4, "code" if k == 0 else f"code + {k}", size=10.5, anchor="end")]
    xb = left + pw + 14
    y1, y2 = top + ph - ph * 3 / (n + 1), top + ph - ph * 2 / (n + 1)
    body += [line(xb, y1, xb, y2, INK, 1.2), line(xb - 4, y1, xb + 4, y1), line(xb - 4, y2, xb + 4, y2),
             text(xb + 8, (y1 + y2) / 2 + 4, "one code", size=10.5, anchor="start")]
    body += [text(left + pw / 2, top + ph + 34, "time", size=10.5),
             text(w / 2, h - 8, "the straight line is the voltage; the staircase is what the converter keeps", size=10.5, fill=MUTED)]
    return frame(w, h, body)


def alias_wave(ex):
    """between/limits: a sine at the alias example's frequency, the moments at which it is taken at the rate of its slow time per
    division, and the slower wave through every mark: the sine less the nearest multiple of the rate."""
    e = course.resolved("alias-plan")
    rate, _ = course._plan(e, e["slow"])
    f = e["signal"]
    shown = abs(f - round(f / rate) * rate)
    gap = 1 / rate
    span = 5 * gap
    w, h, left, top, pw, ph = 600, 260, 40, 40, 520, 150
    mid, amp = top + ph / 2, ph / 2 - 8
    X = lambda t: left + pw * t / span
    Y = lambda value: mid - amp * value
    fast = [(X(span * k / 1200), Y(math.sin(2 * math.pi * f * span * k / 1200))) for k in range(1201)]
    slow = [(X(span * k / 600), Y(math.sin(2 * math.pi * (f - round(f / rate) * rate) * span * k / 600))) for k in range(601)]
    marks = [(X(k * gap), Y(math.sin(2 * math.pi * f * k * gap))) for k in range(6)]
    body = [line(left, mid, left + pw, mid, RULE, 1), path(fast, MUTED, 1.2), path(slow, RED, 2.2)] + [_dot(x, y) for x, y in marks]
    x0, x1, yb = X(0), X(gap), top + ph + 24
    body += [line(x0, yb, x1, yb, INK, 1.2), line(x0, yb - 4, x0, yb + 4), line(x1, yb - 4, x1, yb + 4),
             text((x0 + x1) / 2, yb + 18, "one sample period, " + eng(gap, "s"), size=10.5),
             text(left + pw, top - 12, "the sine, " + eng(f, "Hz"), size=10.5, anchor="end", fill=MUTED),
             text(left, top - 12, "the wave the samples draw, " + eng(shown, "Hz"), size=10.5, anchor="start", fill=RED),
             text(left + pw, top + ph + 42, "time", size=10.5, anchor="end")]
    return frame(w, h, body)


DRAWINGS.update({"sampling-dots": sampling_dots, "codes-staircase": codes_staircase, "alias-wave": alias_wave})

# ---- practice second pass, writer 2: the drawings of the practice sections. Their numbers come from the circuit
# values, from the circuit tool's own constants and facts (tools/circuits.py) or from the sketch, never typed here;
# a shape the data does not give is marked in a comment. Text is 10.5 or larger: the lead's rule at this width.
TEXT = 10.5


def _c():
    import circuits as c
    return c


def _circuit_values(ident):
    """The numbers of one circuit's parts, as tools/circuits.py reads them for its facts."""
    data = yaml.safe_load((REPO / "circuits/circuits.yml").read_text())["circuits"][ident]
    return _c().values({**data, "id": ident}, _parts_values())


def _pieces(pieces, idle):
    """A logic line from (start, end, level) pieces in seconds and volts; the idle level elsewhere."""
    def level(t):
        for start, end, value in pieces:
            if start <= t < end:
                return value
        return idle
    return level


def _wave(fn, span, left, pw, top, ph, lo, hi, colour, width=2.0, n=1200):
    pts = [(left + pw * k / n, top + ph * (1 - (fn(span * k / n) - lo) / (hi - lo))) for k in range(n + 1)]
    return path(pts, colour, width)


def _axes(left, top, pw, ph, span, step, lo, hi, marks, unit="s", xlabels=True, digits=2):
    body = [line(left, top + ph, left + pw, top + ph), line(left, top, left, top + ph)]
    if xlabels:
        k = 0
        while k * step <= span * (1 + 1e-9):
            x = left + pw * k * step / span
            body += [line(x, top + ph, x, top + ph + 5), text(x, top + ph + 21, eng(k * step, unit, digits), size=TEXT)]
            k += 1
    for value, label in marks:
        y = top + ph * (1 - (value - lo) / (hi - lo))
        body += [line(left - 5, y, left, y), text(left - 8, y + 4, label, size=TEXT, anchor="end")]
    return body


def _dashed(left, pw, top, ph, lo, hi, value, label, colour=MUTED):
    y = top + ph * (1 - (value - lo) / (hi - lo))
    return [line(left, y, left + pw, y, colour, 1, "4 3"),
            text(left + pw - 6, y - 6, label, size=TEXT, anchor="end", fill=colour)]


def _channel_name(left, top, name, colour):
    return text(left, top - 8, name, size=TEXT, anchor="start", fill=colour)


def pwm_climb(ex):
    """practice/pwm: channel 2 climbing from the low level towards the steady level, through R1 and C1 from the parts.
    Drawn between the levels, not in volts: the reader sets the levels, and the steady level is the low level plus the
    duty times the gap. A duty of one half is the section's example (a shape), so the steady level is halfway."""
    v = _circuit_values("pwm")
    tau = v["R1"] * v["C1"]
    duty = 0.5  # the section's example duty, a shape: the reader's own duty sets the steady level
    steady, trigger = duty, duty / 2  # shares of the gap: 0 is the low level, 1 the high level
    w, h, left, top, pw, ph = 600, 300, 100, 30, 460, 220
    f = lambda t: steady * (1 - math.exp(-t / tau))
    body = [_wave(f, 5 * tau, left, pw, top, ph, 0, 1, BLUE, 2.2)]
    body += _axes(left, top, pw, ph, 5 * tau, tau, 0, 1, [(0, "the low level"), (1, "the high level")])
    y = top + ph * (1 - steady)
    body += [line(left, y, left + pw, y, MUTED, 1, "4 3"),
             text(left + 6, y - 6, "steady level: low plus duty times the gap", size=TEXT, anchor="start", fill=MUTED)]
    body += _dashed(left, pw, top, ph, 0, 1, trigger, "trigger level", RED)
    body.append(text(w / 2, 16, "channel 2, the capacitor: expected, drawn from the circuit's numbers", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)

def pwm_wobble(ex):
    """practice/pwm: the square on channel 1 between its two levels, and channel 2 on its own scale: the steady level
    with its wobble, one period marked. The wobble is the share of the gap that pwm_facts prints (the quarter over the
    frequency times the time constant); the figure draws that share, not volts, since the reader sets the levels."""
    c = _c()
    v = _circuit_values("pwm")
    tau = v["R1"] * v["C1"]
    share = 0.25 / (c.PWM_HZ * tau)  # the ripple as a share of the gap, as pwm_facts works it out
    ripple_text = c.load()[0]["pwm"]["facts"]["ripple"]  # the same figure, as the section prints it
    steady = 0.5  # a duty of one half: the section's example, a shape
    period = 1 / c.PWM_HZ
    span = 3 * period
    square = lambda t: 1.0 if (t * c.PWM_HZ) % 1 < 0.5 else 0.0

    def wobble(t):
        ph_ = (t * c.PWM_HZ) % 1
        low, high = steady - share / 2, steady + share / 2
        return low + (high - low) * ((ph_ / 0.5) if ph_ < 0.5 else ((1 - ph_) / 0.5))

    w, h, left, pw = 600, 370, 100, 460
    top1, ph1, top2, ph2 = 40, 110, 190, 110
    body = [_channel_name(left, top1, "channel 1: the square, between its two levels", BLUE),
            _wave(square, span, left, pw, top1, ph1, 0, 1, BLUE)]
    body += _axes(left, top1, pw, ph1, span, None, 0, 1, [(0, "the low level"), (1, "the high level")], xlabels=False)
    body += [_channel_name(left, top2, f"channel 2, on its own scale: the wobble is {ripple_text} of the gap", RED),
             _wave(wobble, span, left, pw, top2, ph2, steady - share, steady + share, RED)]
    body += _axes(left, top2, pw, ph2, span, period, steady - share, steady + share, [(steady, "steady level")])
    x1, y = left + pw * period / span, top2 + ph2 + 40  # one period, marked under the lower picture
    body += [line(left, y, x1, y, INK, 1.2), line(left, y - 5, left, y + 5), line(x1, y - 5, x1, y + 5),
             text((left + x1) / 2, y + 17, f"one period, {eng(period, 's', 2)}", size=TEXT)]
    body.append(text(w / 2, 16, "expected, drawn from the circuit's numbers, not measured", size=TEXT, fill=MUTED))
    return frame(w, h, body)

def bounce_press(ex):
    """practice/bounce: one press, the node falling from the battery's voltage to nothing through several bounces.
    The battery's voltage is the parts' value; the bounce times are the drawing's illustration, not data."""
    high = _circuit_values("bounce")["BT1"]
    # Illustration: the contact closes and opens a few times over a few milliseconds (no bounce time is in the data).
    closed = [(1.0e-3, 1.4e-3), (1.7e-3, 1.9e-3), (2.3e-3, 2.6e-3), (3.0e-3, 3.2e-3)]
    pieces = [(0.0, 1.0e-3, high)]
    for index, (start, end) in enumerate(closed):
        pieces.append((start, end, 0.0))
        if index + 1 < len(closed):
            pieces.append((end, closed[index + 1][0], high))
    span = 6e-3
    level = _pieces(pieces, 0.0)
    w, h, left, top, pw, ph = 600, 290, 70, 30, 490, 220
    body = [_wave(level, span, left, pw, top, ph, 0, high, BLUE, 2.2, n=2400)]
    body += _axes(left, top, pw, ph, span, 1e-3, 0, high, [(0, "0 V"), (high, eng(high, "V"))])
    body += _dashed(left, pw, top, ph, 0, high, high, "high level")
    body.append(text(w / 2, 16, "the node, expected, illustrated: the bounce times are a drawing's, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


def bounce_smooth(ex):
    """practice/bounce: the node after the button is let go: one slow rise from the low level to the high one, with
    the capacitor's time constant from the parts; the rise from a tenth to nine tenths of the way is marked."""
    v = _circuit_values("bounce")
    tau, high = v["R1"] * v["C1"], v["BT1"]
    rise = tau * math.log(9)  # from a tenth to nine tenths of the way: the section's "in about" time
    span = 4.5 * tau
    f = lambda t: high * (1 - math.exp(-t / tau))
    w, h, left, top, pw, ph = 600, 350, 70, 30, 490, 220
    body = [_wave(f, span, left, pw, top, ph, 0, high, BLUE, 2.2)]
    body += _axes(left, top, pw, ph, span, tau, 0, high, [(0, "0 V"), (high, eng(high, "V"))])
    for value, label in ((0.1 * high, "a tenth"), (0.9 * high, "nine tenths")):
        body += _dashed(left, pw, top, ph, 0, high, value, label)
    x0, x1 = left + pw * (tau * math.log(10 / 9)) / span, left + pw * (tau * math.log(10)) / span
    y = top + ph + 58
    body += [line(x0, y, x1, y, INK, 1.2), line(x0, y - 5, x0, y + 5), line(x1, y - 5, x1, y + 5),
             text((x0 + x1) / 2, y + 17, f"the rise, {eng(rise, 's', 2)}", size=TEXT)]
    body.append(text(w / 2, 16, "expected, drawn from the circuit's numbers, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


def serial_uart_wave(ex):
    """practice/serial: one burst of the sketch's word on the TX line, as the board sends it: the whole burst on the
    screen, and its first byte zoomed, each bit marked. Rate and bytes come from the UART facts."""
    c = _c()
    facts = c.serial_uart_facts({})
    real = float(facts["uart_real"])  # the rate the board really sends, as the facts round it
    data = [int(b, 16) for b in facts["uart_bytes"].split()]
    bit = 1 / real
    span = c.SCREEN_DIVISIONS * c.UART_DIVISION
    start = c.BURST_PRETRIGGER * span  # the burst starts at the trigger point
    pieces, t = [], start
    for byte in data:
        for value in [0] + [(byte >> k) & 1 for k in range(8)] + [1]:  # start bit, eight bits low first, stop bit
            pieces.append((t, t + bit, c.BOARD_VOLTS * value))
            t += bit
    level = _pieces(pieces, c.BOARD_VOLTS)
    w, h = 600, 420
    left, pw = 70, 490
    top1, ph1 = 60, 110
    body = [_channel_name(left, top1, "channel 1: the TX line, the whole burst", BLUE),
            _wave(level, span, left, pw, top1, ph1, 0, c.BOARD_VOLTS, BLUE, 2.0, n=2400)]
    body += _axes(left, top1, pw, ph1, span, c.UART_DIVISION * 2, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    # the bytes, each labelled: the sketch's text and its line endings
    labels = list(facts["uart_text"]) + ["CR", "LF"]
    for index, label in enumerate(labels):
        mid = start + index * 10 * bit + 5 * bit
        body.append(text(left + pw * mid / span, top1 - 24, label, size=TEXT))
    # the first byte zoomed: its ten bits, each one marked
    top2, ph2 = 230, 110
    zoom = 10 * bit + 4 * bit
    body += [_channel_name(left, top2, "the first byte, zoomed: start bit, eight data bits, stop bit", BLUE),
             _wave(lambda t: level(start + t), zoom, left, pw, top2, ph2, 0, c.BOARD_VOLTS, BLUE, 2.0, n=1200)]
    body += _axes(left, top2, pw, ph2, zoom, bit * 5, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    names = ["start"] + [str(k) for k in range(8)] + ["stop"]
    for index, name in enumerate(names):
        x = left + pw * (index + 0.5) * bit / zoom
        body.append(text(x, top2 + ph2 + 40, name, size=TEXT))
    body.append(text(w / 2, h - 4, "expected, drawn from the sketch's message and the baud rate, not measured", size=TEXT, fill=MUTED))
    return frame(w, h, body)


def i2c_calls(ex):
    """practice/serial-i2c: one I2C call on the data and clock lines, the first address byte (its bits MSB first, the
    write bit last), the ninth bit the answer: high, a NAK, since no device answered; then the stop condition."""
    c = _c()
    period = 1 / c.number("serial_i2c", "CLOCK_HZ")  # one clock period
    address = c.number("serial_i2c", "FIRST_ADDRESS") << 1  # the address byte: seven bits and the write bit (0)
    bits = [(address >> (7 - k)) & 1 for k in range(8)] + [1]  # the ninth bit, the answer: high is a NAK
    top_v = c.BOARD_VOLTS
    span = 13 * period  # past the stop condition
    t0 = period  # the start condition: the data line falls while the clock is high
    sda = [(0.0, t0, top_v), (t0, t0 + period / 2, 0.0)]
    for k, value in enumerate(bits):
        start = t0 + period / 2 + k * period
        sda.append((start, start + period, top_v * value))
    stop = t0 + period / 2 + 9 * period  # the master pulls the data low, then lets it rise while the clock is high
    sda += [(stop, stop + period, 0.0), (stop + period, span, top_v)]
    scl = [(0.0, t0 + period / 2, top_v)]
    for k in range(9):
        start = t0 + period / 2 + k * period
        scl += [(start, start + period / 2, 0.0), (start + period / 2, start + period, top_v)]
    scl += [(stop, stop + period / 2, 0.0), (stop + period / 2, span, top_v)]
    w, h, left, pw = 600, 340, 70, 490
    top1, ph1, top2, ph2 = 46, 110, 190, 110
    body = [_channel_name(left, top1, "channel 1: the data line", BLUE),
            _wave(_pieces(sda, top_v), span, left, pw, top1, ph1, 0, top_v, BLUE, 2.0, n=2400)]
    body += _axes(left, top1, pw, ph1, span, None, 0, top_v, [(0, "0 V"), (top_v, eng(top_v, "V"))], xlabels=False)
    body += [_channel_name(left, top2, "channel 2: the clock line", RED),
             _wave(_pieces(scl, top_v), span, left, pw, top2, ph2, 0, top_v, RED, 2.0, n=2400)]
    body += _axes(left, top2, pw, ph2, span, 20e-6, 0, top_v, [(0, "0 V"), (top_v, eng(top_v, "V"))])
    for k, value in enumerate(bits):  # each bit marked in its window: the address bits, then the answer (a NAK)
        centre = t0 + period / 2 + k * period + period / 2
        body.append(text(left + pw * centre / span, top1 + ph1 - 8, "NAK" if k == 8 else str(value), size=TEXT))
    body.append(text(w / 2, 16, "expected, drawn from the sketch's calls, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


def spi_bytes(ex):
    """practice/serial-spi: the three bytes on the data line and the clock line, the clock idle low, the data changing
    while it is low and read on each rise; the pause between the bytes is marked. The picture is the bytes' own
    window, since the whole screen would show each clock pulse too small; clock and pause are the sketch's."""
    import re
    c = _c()
    period = 1 / c.number("serial_spi", "CLOCK_HZ")
    pause = c.number("serial_spi", "BYTE_PAUSE_US") * 1e-6
    message = [int(b, 16) for b in re.findall(r"0x([0-9A-Fa-f]+)", c.constant("serial_spi", "MESSAGE"))]
    first = c.BURST_PRETRIGGER * c.SCREEN_DIVISIONS * c.SPI_DIVISION  # the first byte starts at the trigger point
    lead = 20e-6
    span = 3 * 8 * period + 2 * pause + 2 * lead  # the three bytes, with a margin either side
    origin = first - lead
    t, mosi, sck, pause_marks = first, [], [], []
    for index, byte in enumerate(message):
        for k in range(8):
            value = (byte >> (7 - k)) & 1
            start = t + k * period
            mosi.append((start, start + period, c.BOARD_VOLTS * value))
            sck += [(start, start + period / 2, 0.0), (start + period / 2, start + period, c.BOARD_VOLTS)]
        if index < len(message) - 1:
            pause_marks.append((t + 8 * period, t + 8 * period + pause))
        t += 8 * period + pause
    w, h = 600, 390
    left, pw = 70, 490
    top1, ph1, top2, ph2 = 46, 110, 190, 110
    data, clock = _pieces(mosi, 0.0), _pieces(sck, 0.0)
    body = [_channel_name(left, top1, "channel 1: the data line, MOSI", BLUE),
            _wave(lambda tt: data(origin + tt), span, left, pw, top1, ph1, 0, c.BOARD_VOLTS, BLUE, 2.0, n=2400)]
    body += _axes(left, top1, pw, ph1, span, 50e-6, 0, c.BOARD_VOLTS,
                  [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))], xlabels=False)
    body += [_channel_name(left, top2, "channel 2: the clock line", RED),
             _wave(lambda tt: clock(origin + tt), span, left, pw, top2, ph2, 0, c.BOARD_VOLTS, RED, 2.0, n=2400)]
    body += _axes(left, top2, pw, ph2, span, 50e-6, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    for a, b in pause_marks:
        x0, x1 = left + pw * (a - origin) / span, left + pw * (b - origin) / span
        y = top2 + ph2 + 42
        body += [line(x0, y, x1, y, INK, 1.2), line(x0, y - 5, x0, y + 5), line(x1, y - 5, x1, y + 5),
                 text((x0 + x1) / 2, y + 17, f"pause, {eng(pause, 's', 2)}", size=TEXT)]
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    body.append(text(w / 2, 16, "expected, drawn from the sketch's message and clock, not measured", size=TEXT, fill=MUTED))
    return frame(w, h, body)

def glitch_runt(ex):
    """practice/glitch: a full pulse (both pins high) and a runt (one pin high, through the divider's R1 and R2),
    one after the other on one time axis; the trigger's two levels marked. The widths and the period are the sketch's."""
    c = _c()
    v = _circuit_values("glitch")
    width, period = c.number("glitch", "NORMAL_US") * 1e-6, c.number("glitch", "PERIOD_US") * 1e-6
    runt = c.BOARD_VOLTS * v["R2"] / (v["R1"] + v["R2"])
    # the trigger levels: a fifth and four fifths of the board's 5 V, as glitch_facts sets them
    low_level, high_level = 0.2 * c.BOARD_VOLTS, 0.8 * c.BOARD_VOLTS
    span = 2 * period
    pieces = [(0.0, width, c.BOARD_VOLTS), (period, period + width, runt)]
    w, h, left, top, pw, ph = 600, 300, 70, 30, 490, 220
    body = [_wave(_pieces(pieces, 0.0), span, left, pw, top, ph, 0, c.BOARD_VOLTS, BLUE, 2.2, n=2400)]
    body += _axes(left, top, pw, ph, span, period / 2, 0, c.BOARD_VOLTS,
                  [(0, "0 V"), (low_level, eng(low_level, "V")), (high_level, eng(high_level, "V")), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    body += _dashed(left, pw, top, ph, 0, c.BOARD_VOLTS, low_level, "trigger low level")
    body += _dashed(left, pw, top, ph, 0, c.BOARD_VOLTS, high_level, "trigger high level")
    body.append(text(left + pw * width / span + 6, top + 14, "full pulse", size=TEXT, anchor="start", fill=BLUE))
    body.append(text(left + pw * (period + width / 2) / span, top + ph * (1 - runt / c.BOARD_VOLTS) - 8, "runt", size=TEXT, fill=RED))
    body.append(text(w / 2, 16, "expected, drawn from the circuit's numbers, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


def glitch_short(ex):
    """practice/glitch: the short pulse and a normal pulse, both full height, on one time axis, with the upper width
    limit (half the normal width, glitch_facts) marked from the short pulse's leading edge."""
    c = _c()
    normal, short = c.number("glitch", "NORMAL_US") * 1e-6, c.number("glitch", "SHORT_US") * 1e-6
    period = c.number("glitch", "PERIOD_US") * 1e-6
    limit = normal / 2  # "shorter than": between the short pulse and the normal one, as glitch_facts sets it
    span = 2 * period
    pieces = [(0.0, short, c.BOARD_VOLTS), (period, period + normal, c.BOARD_VOLTS)]
    w, h, left, top, pw, ph = 600, 300, 70, 30, 490, 220
    body = [_wave(_pieces(pieces, 0.0), span, left, pw, top, ph, 0, 6.0, BLUE, 2.2, n=2400)]
    body += _axes(left, top, pw, ph, span, period / 2, 0, 6.0,
                  [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    y = top + ph * (1 - 5.6 / 6.0)
    x0, x1 = left, left + pw * limit / span
    body += [line(x0, y, x1, y, INK, 1.2), line(x0, y - 5, x0, y + 5), line(x1, y - 5, x1, y + 5),
             text(x1 + 6, y + 4, f"upper limit, {eng(limit, 's', 2)}", size=TEXT, anchor="start")]
    body.append(text(left + pw * short / span + 6, top + ph * (1 - c.BOARD_VOLTS / 6.0) - 6, "short", size=TEXT, anchor="start", fill=BLUE))
    body.append(text(left + pw * (period + normal / 2) / span, top + ph * (1 - c.BOARD_VOLTS / 6.0) - 8, "normal", size=TEXT, fill=BLUE))
    body.append(text(w / 2, 16, "expected, drawn from the circuit's numbers, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


def ir_leader(ex):
    """practice/infrared: one NEC frame on the receiver's output (low during each burst): the leader, a low burst then a
    high space, and the first eight bits of an example address. A zero's space is one burst long, a one's three (the
    frame's own timing in tools/circuits.py). The example bits are a drawing's, not the reader's remote's. The lower
    picture is the first bit, zoomed, with its burst and its space marked."""
    c = _c()
    example = [1, 0, 1, 1, 0, 0, 0, 0]  # example bits (a drawing's choice); the reader's own key differs
    pieces, t = [(0.0, c.LEADER_LOW, 0.0), (c.LEADER_LOW, c.LEADER_LOW + c.LEADER_HIGH, c.BOARD_VOLTS)], c.LEADER_LOW + c.LEADER_HIGH
    first = t
    for value in example:
        pieces.append((t, t + c.BIT_BURST, 0.0))
        space = (3 if value else 1) * c.BIT_BURST
        pieces.append((t + c.BIT_BURST, t + c.BIT_BURST + space, c.BOARD_VOLTS))
        t += c.BIT_BURST + space
    level = _pieces(pieces, c.BOARD_VOLTS)
    span = t + 1e-3
    w, h, left, pw = 600, 450, 70, 490
    top, ph = 36, 130
    body = [_wave(level, span, left, pw, top, ph, 0, c.BOARD_VOLTS, BLUE, 2.0, n=3000)]
    body += _axes(left, top, pw, ph, span, 5e-3, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    body.append(text(left + pw * c.LEADER_LOW / 2 / span, top - 10, f"leader low, {eng(c.LEADER_LOW, 's', 2)}", size=TEXT))
    body.append(text(left + pw * (c.LEADER_LOW + c.LEADER_HIGH / 2) / span, top - 10, f"leader high, {eng(c.LEADER_HIGH, 's', 2)}", size=TEXT))
    zoom = 5 * c.BIT_BURST  # the first bit, and the start of the next
    top2, ph2 = 250, 110
    body.append(_channel_name(left, top2, "the first bit, zoomed", BLUE))
    body.append(_wave(lambda tt: level(first + tt), zoom, left, pw, top2, ph2, 0, c.BOARD_VOLTS, BLUE, 2.0, n=1200))
    body += _axes(left, top2, pw, ph2, zoom, c.BIT_BURST, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))], digits=3)
    burst_end = c.BIT_BURST
    space_end = c.BIT_BURST + (3 if example[0] else 1) * c.BIT_BURST
    y = top2 + ph2 + 44  # the brackets sit under the first bit's own low burst and high space
    for a, b in ((0, burst_end), (burst_end, space_end)):
        x0, x1 = left + pw * a / zoom, left + pw * b / zoom
        body += [line(x0, y, x1, y, INK, 1.2), line(x0, y - 5, x0, y + 5), line(x1, y - 5, x1, y + 5)]
    body.append(text(left + pw * (burst_end / 2) / zoom, y + 18, "burst", size=TEXT))
    body.append(text(left + pw * ((burst_end + space_end) / 2) / zoom, y + 18, "space, three bursts long for a one", size=TEXT))
    body.append(text(w / 2, 16, "expected, drawn from the NEC timing, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)

def ir_rows(ex):
    """practice/infrared: the decoder's rows for one key held, on a time line: a whole frame, then repeat rows with no
    bytes, one each about every 108 to 110 ms (the two data sheets' times, circuits' REPEAT_EARLY and REPEAT_LATE). Each
    repeat box is labelled repeat, and no bytes sits under it."""
    c = _c()
    frame_s = c.LEADER_LOW + c.LEADER_HIGH + 16 * 2 * c.BIT_BURST + 16 * 4 * c.BIT_BURST + c.BIT_BURST  # as infrared_facts
    repeat_s = c.LEADER_LOW + c.REPEAT_HIGH + c.BIT_BURST
    span = 250e-3
    w, h, left, pw = 600, 280, 60, 500
    y_bar = 100
    body = [line(left, y_bar + 40, left + pw, y_bar + 40, INK, 1.2)]
    k = 0
    while k * 50e-3 <= span + 1e-9:
        x = left + pw * k * 50e-3 / span
        body += [line(x, y_bar + 40, x, y_bar + 45), text(x, y_bar + 61, eng(k * 50e-3, "s", 2), size=TEXT)]
        k += 1
    w_frame = pw * frame_s / span
    body.append(f'<rect x="{left:.1f}" y="{y_bar - 18:.1f}" width="{w_frame:.1f}" height="36" fill="{WASH}" stroke="{BLUE}" stroke-width="1.5"/>')
    body.append(text(left + w_frame / 2, y_bar + 4, "address, command", size=TEXT, fill=BLUE))
    body.append(text(left, y_bar - 30, "a whole frame, in hex", size=TEXT, anchor="start", fill=BLUE))
    for start in (c.REPEAT_EARLY, 2 * c.REPEAT_EARLY):
        x = left + pw * start / span
        w_rep = pw * repeat_s / span
        body.append(f'<rect x="{x:.1f}" y="{y_bar - 18:.1f}" width="{w_rep:.1f}" height="36" fill="none" stroke="{INK}" stroke-width="1.5"/>')
        body.append(text(x + w_rep / 2, y_bar - 26, "repeat", size=TEXT))
        body.append(text(x + w_rep / 2, y_bar + 34, "no bytes", size=TEXT))
    x_end = left + pw * c.REPEAT_LATE / span
    yb = y_bar + 80
    body += [line(left, yb, x_end, yb, INK, 1.2), line(left, yb - 5, left, yb + 5), line(x_end, yb - 5, x_end, yb + 5),
             text((left + x_end) / 2, yb + 17, f"one period, {eng(c.REPEAT_EARLY, 's')} to {eng(c.REPEAT_LATE, 's')}", size=TEXT)]
    body.append(text(w / 2, 16, "expected, drawn from the NEC format, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)

def onewire_sensor(ex):
    """practice/onewire: the sensor from the front, its flat face towards the reader, its three legs named left to
    right: GND, data and supply. A drawing, not to scale."""
    w, h = 600, 250
    cx, top, bw, bh = 300, 30, 130, 120
    r = bw / 2
    body = [f'<path d="M {cx - r:.1f},{top + bh:.1f} L {cx - r:.1f},{top + r:.1f} A {r:.1f},{r:.1f} 0 0 1 {cx + r:.1f},{top + r:.1f} '
            f'L {cx + r:.1f},{top + bh:.1f} Z" fill="{WASH}" stroke="{INK}" stroke-width="1.6"/>']
    for x, name in ((cx - 40, "GND"), (cx, "data"), (cx + 40, "supply")):
        body += [line(x, top + bh, x, top + bh + 50, INK, 3.0), text(x, top + bh + 72, name, size=TEXT)]
    body.append(text(w / 2, 16, "the front, flat face towards the reader: not to scale", size=TEXT, fill=MUTED))
    return frame(w, h, body)

def onewire_reset(ex):
    """practice/onewire: one exchange on the data line: the reset (the library holds the line low for the decoder's
    minimum), the sensor's presence answer (latest start and longest low from the decoder's limits), then the command
    bytes in the library's write slots (CC, then the convert command). Slot length is the library's."""
    c = _c()
    v = _circuit_values("onewire")
    facts = c.onewire_facts(v)
    reset = c.decoder_seconds("onewire", "ResetLowMinNs")
    answer_start = c.decoder_seconds("onewire", "PresenceHighMaxNs")  # latest start, after the release
    answer_len = c.decoder_seconds("onewire", "PresenceLowMaxNs")  # longest low
    slot = c.ONEWIRE_BIT
    command = [int(facts["skip"], 16), c.number("onewire", "CONVERT_COMMAND")]
    pieces = [(0.0, reset, 0.0)]
    pieces.append((reset + answer_start, reset + answer_start + answer_len, 0.0))  # the sensor's answer
    t = c.ONEWIRE_RESET
    slot_starts = []
    for byte in command:
        slot_starts.append(t)
        for k in range(8):
            bit = (byte >> k) & 1
            # a slot's low part: a one is short, a zero is long (a drawing's shape, not a timing from the data)
            low = 0.1 * slot if bit else 0.9 * slot
            pieces.append((t, t + low, 0.0))
            t += slot
    span = t + 0.05e-3
    w, h, left, top, pw, ph = 600, 340, 70, 70, 490, 180
    body = [_wave(_pieces(pieces, c.BOARD_VOLTS), span, left, pw, top, ph, 0, c.BOARD_VOLTS, BLUE, 2.0, n=3000)]
    body += _axes(left, top, pw, ph, span, 0.5e-3, 0, c.BOARD_VOLTS, [(0, "0 V"), (c.BOARD_VOLTS, eng(c.BOARD_VOLTS, "V"))])
    x0, x1 = left, left + pw * reset / span
    body += [line(x0, top - 14, x1, top - 14, INK, 1.2), line(x0, top - 19, x0, top - 9), line(x1, top - 19, x1, top - 9),
             text((x0 + x1) / 2, top - 22, f"reset, {eng(reset, 's', 2)}", size=TEXT)]
    xa0, xa1 = left + pw * (reset + answer_start) / span, left + pw * (reset + answer_start + answer_len) / span
    body += [line(xa0, top - 14, xa1, top - 14, RED, 1.2), line(xa0, top - 19, xa0, top - 9), line(xa1, top - 19, xa1, top - 9),
             text(xa0, top - 34, f"the sensor's answer: latest start {eng(answer_start, 's', 2)}, longest low {eng(answer_len, 's', 2)}", size=TEXT, anchor="start", fill=RED)]
    for index, byte in enumerate(command):
        xs = left + pw * slot_starts[index] / span
        xe = left + pw * (slot_starts[index] + 8 * slot) / span
        body.append(text((xs + xe) / 2, top + ph + 42, f"{byte:02X}", size=TEXT))
    body.append(text(left + pw * (c.ONEWIRE_RESET + 4 * slot) / span, top + ph + 62, "the command bytes, in the library's write slots", size=TEXT))
    body.append(text(w / 2, 16, "expected, drawn from the library's timing, not measured", size=TEXT, fill=MUTED))
    body.append(text(left + pw / 2, h - 4, "time", size=TEXT))
    return frame(w, h, body)


# practice second pass, writer 2: the thirteen drawings of the practice sections (one block, so that writer 1's does not collide)
DRAWINGS.update({
    "pwm-climb": pwm_climb, "pwm-wobble": pwm_wobble, "bounce-press": bounce_press, "bounce-smooth": bounce_smooth,
    "serial-uart-wave": serial_uart_wave, "i2c-calls": i2c_calls, "spi-bytes": spi_bytes, "glitch-runt": glitch_runt,
    "glitch-short": glitch_short, "ir-leader": ir_leader, "ir-rows": ir_rows, "onewire-sensor": onewire_sensor,
    "onewire-reset": onewire_reset,
})


def meter_counts(ex):
    """between/meter: one range as a bar from zero to its full scale, the counts running across it, and beneath it ten
    counts magnified, the first marked as one step of the last digit. No number is drawn: the figure is the same on
    both boards, and the sizes are in the text (examples meter-706s and meter-703s)."""
    w, h, left, pw, bar_top = 600, 216, 40, 520, 50
    body = [f'<rect x="{left}" y="{bar_top}" width="{pw}" height="26" fill="{WASH}" stroke="{RULE}"/>']
    body += [  # a plain bar, not divided: the counts are too many to draw, so the bar is not to scale
        text(left, bar_top - 10, "zero", size=PS, anchor="start", fill=MUTED),
        text(left + pw, bar_top - 10, "full scale of the range", size=PS, anchor="end", fill=MUTED),
        text(left + pw / 2, bar_top + 46, "not to scale: the counts run across the whole range, too many to draw", size=PS, fill=MUTED),
    ]
    cell, zx, zy = 26, left + 10, 132
    for k in range(10):
        body.append(f'<rect x="{zx + k * cell:.1f}" y="{zy}" width="{cell}" height="28" fill="{BLUE if k == 0 else WASH}"'
                    f' fill-opacity="{0.22 if k == 0 else 1}" stroke="{RULE}"/>')
    body += [
        line(zx, zy - 8, zx + cell, zy - 8, BLUE, 1.6),
        text(zx + cell / 2, zy - 14, "one step", size=PS, fill=BLUE),
        text(zx, zy + 48, "ten counts, magnified: one count is one step of the last digit", size=PS, anchor="start", fill=INK),
        text(w / 2, h - 8, "expected: the steps as the counts make them, drawn, not measured", size=PS, fill=MUTED),
    ]
    return frame(w, h, body)


def pulses_duties(ex):
    """between/pulses: two square waves, each with three cycles, a short high part above and a long one below, and a
    dashed line at each one's average: the low level plus the duty times the gap. The two shares are the section's
    example, a shape, not a reading; the averages are the shares of the gap."""
    w, h, left, period, cycles = 600, 260, 70, 120, 3
    body = []
    for row, (share, label, colour) in enumerate(((0.25, "a short high part", BLUE), (0.75, "a long high part", RED))):
        hi, lo = 40 + row * 110, 100 + row * 110
        pts = []
        for k in range(cycles):
            x0 = left + k * period
            pts += [(x0, lo), (x0, hi), (x0 + share * period, hi), (x0 + share * period, lo)]
        pts.append((left + cycles * period, lo))
        avg = lo - share * (lo - hi)
        body += [
            text(left, hi - 10, label, size=PS, anchor="start", fill=colour),
            path(pts, colour, 1.8),
            line(left, avg, left + cycles * period, avg, INK, 1.0, dash="4 3"),
            text(left + cycles * period + 8, avg + 4, "average", size=PS, anchor="start", fill=MUTED),
        ]
    body.append(text(w / 2, h - 8, "expected: a shape, drawn, not measured; each average is the low level plus the duty times the gap", size=PS, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({"meter-counts": meter_counts, "pulses-duties": pulses_duties})  # between/meter, between/pulses


def fuse_speed(ex):
    """parts/fuse-speed: the series' opening times against the multiple of the rating, the sheet's points only (table 8.4,
    the 500 mA to 3.15 A column), read from the data's own words. A range is a bar with its words above it; a limit is a
    tick with its words beside it, on the side with room. Time runs on a logarithmic scale from one millisecond to ten
    thousand seconds. The four multiples are spaced evenly: the sheet gives four points, not a curve, so their spacing is
    not a scale. Every label is 10.5 or larger."""
    import re
    sheet = ex["ds-reomax-bfc"]
    seconds = {"ms": 0.001, "s": 1.0, "minutes": 60.0, "minute": 60.0}
    w, h, left, right, top, bottom = 600, 330, 120, 560, 30, 270

    def y(t):
        return top + (bottom - top) * (4 - math.log10(t)) / 7

    def x(k):  # the k-th of the four multiples, evenly spaced
        return left + (right - left) * (k + 0.5) / 4

    body = []
    for t, label in ((0.001, "1 ms"), (0.01, "10 ms"), (0.1, "100 ms"), (1.0, "1 s"), (10.0, "10 s"), (100.0, "100 s"),
                     (1000.0, "1000 s"), (10000.0, "10000 s")):
        body.append(line(left, y(t), right, y(t), RULE, 0.8))
        body.append(text(left - 8, y(t) + 4, label, size=PS, anchor="end", fill=MUTED))
    body += [line(left, top, left, bottom, INK, 1.0), line(left, bottom, right, bottom, INK, 1.0)]
    for k, key in enumerate(("210", "275", "400", "1000")):
        words = sheet[f"open_{key}"]
        label = sheet[f"multiple_{key}"]
        values = [float(n) * seconds[u] for n, u in re.findall(r"(\d+(?:\.\d+)?)\s*(ms|s|minutes?)\b", words)]
        xk = x(k)
        body += [line(xk, bottom, xk, bottom + 5, INK, 1.0), text(xk, bottom + 18, label, size=PS, fill=MUTED)]
        if " to " in words:
            low, high = min(values), max(values)
            body += [line(xk, y(high), xk, y(low), BLUE, 6), text(xk, y(high) - 9, words, size=PS, fill=BLUE)]
        else:
            t = values[0]
            side, anchor = (10, "start") if k < 2 else (-10, "end")
            body += [line(xk - 7, y(t), xk + 7, y(t), INK, 2.2),
                     text(xk + side, y(t) + 4, words, size=PS, anchor=anchor)]
    body += [text(left + (right - left) / 2, h - 8, "the current as a multiple of the rating", size=PS, fill=MUTED),
             vertical(22, (top + bottom) / 2, "opening time, log scale", size=PS)]
    return frame(w, h, body)


DRAWINGS.update({"fuse-speed": fuse_speed})  # parts/fuse-speed


def keeping_pages(ex):
    """numbers/keeping: one page of the NOR flash, written a byte at a time (the written bytes marked, the rest erased, all ones),
    beside the update layout's sector of the processor's flash, one block erased all at once to all ones. The sizes are the
    firmware's keys (nor_page_bytes, update_sector_bytes); the sector is not divided, since the data gives no write unit for it.
    The NOR flash's own erase block (nor_erase_bytes) is given in the text, and it is not drawn. Drawn, not seen."""
    fw = ex["firmware"]
    page, sector = int(fw["nor_page_bytes"]), int(fw["update_sector_bytes"])
    w, h, cells, cell, gap, left, top = 600, 372, 16, 11, 2, 40, 60
    grid = cells * (cell + gap)
    written = 96  # a shape: how far the page has been written, not a measure
    body = []
    for k in range(page):
        r, c = divmod(k, cells)
        x, y = left + c * (cell + gap), top + r * (cell + gap)
        fill = INK if k < written else WASH
        body.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}" stroke="{RULE}" stroke-width="0.6"/>')
    body += [
        text(left + grid / 2, top - 14, f"one NOR page: {page} bytes", size=PS, fill=INK),
        text(left + grid / 2, top + grid + 16, "written bytes dark; erased bytes are all ones", size=PS, fill=MUTED),
    ]
    sx, sw = 380, 70
    body.append(f'<rect x="{sx}" y="{top}" width="{sw}" height="{grid}" fill="{WASH}" stroke="{RULE}" stroke-width="0.6"/>')
    body += [
        text(sx + sw / 2, top - 14, f"update sector: {sector} bytes", size=PS, fill=INK),
        text(sx + sw / 2, top + grid + 16, "erased at once,", size=PS, fill=MUTED),
        text(sx + sw / 2, top + grid + 32, "to all ones", size=PS, fill=MUTED),
        text(w / 2, h - 34, f"The NOR flash is erased in blocks of {int(fw['nor_erase_bytes'])} bytes, which are not drawn;", size=PS, fill=MUTED),
        text(w / 2, h - 18, "the sector on the right is the processor's flash, in the update layout.", size=PS, fill=MUTED),
    ]
    return frame(w, h, body)


def solder_joint(ex):
    """building/soldering: a through-hole joint in section: the lead through its hole in a copper pad on the board, and the solder
    wetting both as a fillet. The two alloys' melting points are printed from the makers' sheets (ds-sn63pb37, ds-sac305).
    Drawn, not seen; the drawing is a shape, not a measure."""
    tin = ex["ds-sn63pb37"]["melting"]
    lead_free = ex["ds-sac305"]["melting"]
    w, h = 600, 340
    copper, solder, lead_metal, board = "#b87333", "#c9ced6", "#7d8794", "#dfe6ec"
    body = [
        text(40, 24, f"Sn63Pb37 melts at {tin}", size=PS, anchor="start", fill=INK),
        text(40, 42, f"SAC305 melts at {lead_free}", size=PS, anchor="start", fill=INK),
        f'<rect x="90" y="236" width="420" height="40" fill="{board}" stroke="{RULE}"/>',
        f'<rect x="150" y="222" width="300" height="14" fill="{copper}" stroke="{INK}" stroke-width="0.8"/>',
        f'<rect x="292" y="60" width="16" height="216" fill="{lead_metal}"/>',
    ]
    # the fillet: from the pad's edge up to the lead on each side, with concave sides (a wetted joint's surface curves inward)
    fillet = "M232,222 Q270,222 292,170 L308,170 Q330,222 368,222 Z"
    body.append(f'<path d="{fillet}" fill="{solder}" stroke="{INK}" stroke-width="1.0"/>')
    body += [
        line(252, 114, 292, 118, INK, 0.8),
        text(248, 110, "the lead", size=PS, anchor="end", fill=INK),
        line(146, 220, 150, 226, INK, 0.8),
        text(140, 214, "copper pad", size=PS, anchor="end", fill=INK),
        line(372, 196, 352, 200, INK, 0.8),
        text(378, 192, "solder, wetting both", size=PS, anchor="start", fill=INK),
        text(516, 262, "board", size=PS, anchor="start", fill=MUTED),
        text(w / 2, h - 34, "Drawn, not seen: a joint in section as it should look once the solder has wetted", size=PS, fill=MUTED),
        text(w / 2, h - 18, "both the lead and the pad. Not a photograph.", size=PS, fill=MUTED),
    ]
    return frame(w, h, body)


DRAWINGS.update({"keeping-pages": keeping_pages, "solder-joint": solder_joint})  # numbers/keeping, building/soldering


# ---- edition E, writer 2: numbers/binary, numbers/buses, numbers/program, between/to-voltage (one block) ----

def numbers_binary_byte(ex):
    """numbers/binary: the first byte the UART sketch sends as the eight levels it leaves the board in, least significant
    first, each cell with its weight, and the same byte under them in bits, decimal and hexadecimal (ex["uart-byte"])."""
    e = ex["uart-byte"]
    bits = e["bits"].replace(" ", "")  # most significant first, as a number is written
    sent = bits[::-1]                  # the order on the wire: least significant first
    w, h, left, top, pw = 600, 260, 80, 40, 440
    cw = pw / 8
    hi, lo = top + 24, top + 104
    points = []
    for i, bit in enumerate(sent):
        y = hi if bit == "1" else lo
        points += [(left + i * cw, y), (left + (i + 1) * cw, y)]
    body = [line(left, hi, left + pw, hi, colour=RULE, width=0.8, dash="4 3"),
            line(left, lo, left + pw, lo, colour=RULE, width=0.8, dash="4 3"), path(points, colour=BLUE, width=2.4)]
    for i, bit in enumerate(sent):
        cx = left + (i + 0.5) * cw
        body.append(text(cx, (hi if bit == "1" else lo) - 8, bit, size=TEXT, fill=INK))
        body.append(text(cx, lo + 34, f"{2 ** i}", size=TEXT, fill=INK))
    body.append(text(left - 8, hi + 4, "high", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left - 8, lo + 4, "low", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left, lo + 56, "time runs left to right: least significant bit first", size=TEXT, anchor="start", fill=MUTED))
    body.append(text(w / 2, lo + 84, f"{bits[:4]} {bits[4:]} in bits = {e['dec']} in decimal = {e['hex']} in hexadecimal",
                     size=TEXT, fill=INK))
    return frame(w, h, body)


def numbers_buses_frame(ex):
    """numbers/buses: the serial side, one byte of the UART line as its frame is read: the line high, a low start bit, the
    eight data bits least significant first, a high stop bit, and the line high again (ex["uart-byte"], ex["uart-bit-set"])."""
    e, t = ex["uart-byte"], ex["uart-bit-set"]
    data = e["sent"].replace(" ", "")  # least significant first, as it leaves the board
    cells = [("start", "0")] + [(str(2 ** i), bit) for i, bit in enumerate(data)] + [("stop", "1")]
    w, h, left, top, pw = 600, 230, 70, 46, 480
    cw = pw / len(cells)
    hi, lo = top + 22, top + 100
    points = [(left, hi)]
    for i, (_, bit) in enumerate(cells):
        y = hi if bit == "1" else lo
        points += [(left + i * cw, y), (left + (i + 1) * cw, y)]
    points.append((left + pw + 30, hi))
    body = [line(left, hi, left + pw, hi, colour=RULE, width=0.8, dash="4 3"),
            line(left, lo, left + pw, lo, colour=RULE, width=0.8, dash="4 3"), path(points, colour=BLUE, width=2.4)]
    for i, (name, bit) in enumerate(cells):
        cx = left + (i + 0.5) * cw
        body.append(text(cx, (hi if bit == "1" else lo) - 8, bit, size=TEXT, fill=INK))
        body.append(text(cx, lo + 34, name, size=TEXT, fill=INK))
    body.append(text(left - 8, hi + 4, "high", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left - 8, lo + 4, "low", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left, lo + 62, f"one byte of ten bits: {t['byte']} at {t['rate']} bits a second, {t['bit']} a bit",
                     size=TEXT, anchor="start", fill=INK))
    return frame(w, h, body)


def numbers_buses_lines(ex):
    """numbers/buses: the parallel side, the instrument's own display bus: the processor and the display joined by one line
    for each of the display's leads the firmware sets (ex["firmware"]); a pixel's bits from its three colour counts. What
    each lead carries is not drawn: neither the firmware nor the board file says."""
    f = ex["firmware"]
    leads = int(f["display_leads"])
    colours = [int(f["display_bits_red"]), int(f["display_bits_green"]), int(f["display_bits_blue"])]
    w, h = 600, 230
    by, bh = 74, 112
    body = [text(w / 2, 22, "the display's bus: one line for each lead, in parallel", size=TEXT, fill=MUTED)]
    body.append(text(w / 2, by - 12, f"{leads} leads", size=TEXT, fill=INK))
    for k in range(leads):
        y = by + 12 + k * (bh - 24) / (leads - 1)
        body.append(line(170, y, 430, y, colour=BLUE, width=1.4))
    body.append(frame_box(40, by, 130, bh, "processor"))
    body.append(frame_box(430, by, 130, bh, "display"))
    body.append(text(w / 2, by + bh + 30, f"a pixel: {colours[0]} + {colours[1]} + {colours[2]} = {sum(colours)} bits of colour",
                     size=TEXT, fill=INK))
    return frame(w, h, body)


def frame_box(x, y, width, height, label):
    """A plain box with its name inside, for the block drawings of edition E."""
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{WASH}" stroke="{INK}" stroke-width="1.2"/>'
            + text(x + width / 2, y + height / 2 + 4, label, size=TEXT, fill=INK))


def numbers_program_loop(ex):
    """numbers/program: the loop of program_loop as its steps, and the same loop as the numbers it holds: the two levels as
    1 and 0, and the wait as the two bytes of its constant (ex["program-half"]), with the period the two waits make."""
    n, p = ex["program-half"], ex["program-period"]
    w, h = 600, 280
    steps = ["1  set pin D9 high", f"2  wait {p['half']}", "3  set pin D9 low", f"4  wait {p['half']}", "then back to step 1"]
    body = [text(40, 34, "the loop as steps", size=TEXT, anchor="start", fill=MUTED)]
    for k, label in enumerate(steps):
        body.append(frame_box(40, 46 + k * 42, 250, 30, label))
    body.append(text(330, 34, "the same loop as numbers", size=TEXT, anchor="start", fill=MUTED))
    rows = {0: ["D9 high: 1"], 1: [f"wait: {n['dec']} = {n['hex']} in hexadecimal", f"= {n['bits']} in bits (two bytes)"],
            2: ["D9 low: 0"], 3: [f"wait: {n['dec']} = {n['hex']} in hexadecimal", f"= {n['bits']} in bits (two bytes)"]}
    for k, lines in rows.items():  # each row beside its step box, centred on it
        centre = 46 + k * 42 + 15
        for j, label in enumerate(lines):
            y = centre + 4 - (len(lines) - 1) * 7 + j * 14
            body.append(text(330, y, label, size=TEXT, anchor="start", fill=INK))
    body.append(text(w / 2, h - 16, f"the period is two waits: {p['period']}, a frequency of {p['freq']}, plus the loop's own time",
                     size=TEXT, fill=INK))
    return frame(w, h, body)


def between_to_voltage_steps(ex):
    """between/to-voltage: twelve of the ZT-706S module's points at the middle of its sine's range, where the steps are
    steepest (the points either side of the middle), each held as a stair over the smooth sine behind them. The count and
    the codes are the module's (ModuleWave::samples, Sine, the top byte 255); the scale shows the codes around the middle."""
    from math import pi, sin
    s = ex["module-sine"]
    n = int(s["points"])
    shown = list(range(-6, 6))  # twelve points, six either side of the middle
    w, h, left, top, pw, ph = 600, 300, 70, 40, 480, 190
    lo, hi = 95, 160

    def y_of(code):
        return top + ph * (1 - (code - lo) / (hi - lo))

    def code_at(theta):
        return 255 * (1 + sin(theta)) / 2

    cw = pw / len(shown)
    stairs = []
    for k, i in enumerate(shown):
        y = y_of(round(code_at(2 * pi * i / n)))
        stairs += [(left + k * cw, y), (left + (k + 1) * cw, y)]
    smooth = [(left + pw * t / 120, y_of(code_at(2 * pi * (-6 + 12 * t / 120) / n))) for t in range(121)]
    body = [line(left, top, left + pw, top, colour=RULE, width=0.8, dash="4 3"),
            line(left, top + ph, left + pw, top + ph, colour=RULE, width=0.8, dash="4 3"),
            path(smooth, colour=RULE, width=5.0), path(stairs, colour=BLUE, width=1.6)]
    for k, i in enumerate(shown):
        body.append(text(left + (k + 0.5) * cw, top + ph + 16, f"{i}", size=TEXT, fill=MUTED))
    body.append(text(left - 8, top + 4, f"{hi}", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left - 8, top + ph + 4, f"{lo}", size=TEXT, anchor="end", fill=MUTED))
    body.append(text(left, top + ph + 44, f"points numbered from the middle (0); each held {s['step']}", size=TEXT,
                     anchor="start", fill=INK))
    body.append(text(left, top + ph + 62, "code, on a scale that shows only the middle; grey: the smooth sine", size=TEXT,
                     anchor="start", fill=MUTED))
    body.append(text(w / 2, 22, f"twelve of the {n} points, at the middle of the range where the steps are steepest",
                     size=TEXT, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({  # edition E, writer 2
    "between-to-voltage-steps": between_to_voltage_steps,
    "numbers-binary-byte": numbers_binary_byte,
    "numbers-buses-frame": numbers_buses_frame, "numbers-buses-lines": numbers_buses_lines,
    "numbers-program-loop": numbers_program_loop,
})


# ---- edition F (the course senior): numbers/moving ------------------------------------------------------------

def moving_lanes(ex):
    """numbers/moving: twelve samples in time order (a drawing's choice), each coloured by the stream that copies it, and the
    streams' own rows of memory below: lane i takes samples i, i + lanes, i + 2 lanes, ... (capture_lanes.hpp: lane i stores the
    transfers 4n + i). The number of lanes is the firmware's, ex["dma-plan"]."""
    lanes = int(ex["dma-plan"]["lanes"])
    shown = 3 * lanes  # three samples to a lane: a drawing's choice
    colours = [INK, BLUE, RED, MUTED, "#2e7d4f", "#8a5a00"][:lanes]
    w, left, box, gap = 600, 128, 33, 4
    top, row = 52, 40
    h = top + row * (lanes + 1) + 26
    body = [text(left - 12, top + 16, "samples in time order", size=TEXT, anchor="end", fill=MUTED)]

    def cell(x, y, n):
        c = colours[n % lanes]
        return (f'<rect x="{x}" y="{y}" width="{box}" height="26" fill="{WASH}" stroke="{c}" stroke-width="1.6"/>'
                + text(x + box / 2, y + 18, str(n), size=TEXT, fill=c))
    for n in range(shown):
        body.append(cell(left + n * (box + gap), top, n))
    for lane in range(lanes):
        y = top + row * (lane + 1) + 6
        body.append(text(left - 12, y + 18, f"stream {lane}'s memory", size=TEXT, anchor="end", fill=colours[lane]))
        for k in range(shown // lanes):
            body.append(cell(left + k * (box + gap), y, lane + k * lanes))
    body.append(line(left, top - 14, left + shown * (box + gap) - gap, top - 14, MUTED, 1))
    body.append(text(left + shown * (box + gap) - gap, top - 20, "time", size=TEXT, anchor="end", fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({"moving-lanes": moving_lanes})


def faults_shares(ex):
    """building/faults: the supply of the divider shared between its two parts, as two stacked bars: both resistors 10 kΩ, and
    the top one a 1 MΩ (fault-ok, fault-top). A bar is the whole supply; each part's share is its resistance over the two, and
    its label is the volts worked from the parts (divider_out)."""
    w, h, bar, top, ph = 600, 290, 120, 40, 190
    cases = [(ex["fault-ok"], 130), (ex["fault-top"], 340)]
    body = []
    for case, x in cases:
        bottom_share = 1 / float(case["ratio"])
        cut = top + ph * (1 - bottom_share)  # the boundary between the top part (R1) and the bottom part (R2)
        body.append(f'<rect x="{x}" y="{top}" width="{bar}" height="{cut - top:.1f}" fill="{WASH}" stroke="{BLUE}" stroke-width="1.6"/>')
        body.append(f'<rect x="{x}" y="{cut:.1f}" width="{bar}" height="{top + ph - cut:.1f}" fill="{WASH}" stroke="{RED}" stroke-width="1.6"/>')
        body.append(text(x + bar / 2, min(top + 20, (top + cut) / 2 + 4), f"R1, {case['top_ohms']}: {case['top_volts']}", size=TEXT, fill=BLUE))
        if bottom_share > 0.1:
            body.append(text(x + bar / 2, (cut + top + ph) / 2 + 4, f"R2, {case['bottom_ohms']}: {case['out_volts']}", size=TEXT, fill=RED))
        else:  # a sliver: the label stands beside the bar
            body.append(text(x + bar + 10, top + ph - 2, f"R2, {case['bottom_ohms']}: {case['out_volts']}", size=TEXT, anchor="start", fill=RED))
        body.append(text(x + bar / 2, top + ph + 24, f"the {case['volts']} supply, shared", size=TEXT, fill=MUTED))
    body.append(text(w / 2, 22, "the supply is the sum of the parts' voltages; a larger resistance takes a larger share", size=TEXT, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({"faults-shares": faults_shares})


# ---- edition F, writer 2: numbers/starting (one block) ----

def numbers_starting_timeline(ex):
    """numbers/starting: the Uno's loader's wait from the release of the reset, on one time line: the chip's start-up delay,
    the loader's start flashes (the LED starts low and changes at each of its toggles, one timer period apart), the
    watchdog's time-out in which the loader waits for a host, the watchdog reset and its delay, and the sketch's first edge
    (ex["loader-wait"]: the delays and the times the sheets give, worked from the loader's source)."""
    w = ex["loader-wait"]
    delay, flash = float(w["raw_delay"]), float(w["raw_flash"])
    watchdog, total = float(w["raw_watchdog"]), float(w["raw_total"])
    W, H, left, pw = 600, 290, 150, 420
    tmin, tmax = -0.12, total * 1.04

    def x(t):
        return left + pw * (t - tmin) / (tmax - tmin)

    loader_start = delay
    flashes_end = delay + 6 * flash
    reset_at = flashes_end + watchdog
    body = [text(left, 22, "from the release of the reset", size=TEXT, anchor="start", fill=MUTED)]
    rows = {"reset": 62, "chip delay": 100, "LED": 138, "waits for a host": 176, "sketch": 230}
    for name, y in rows.items():
        body.append(text(left - 12, y + 4, name, size=TEXT, anchor="end", fill=INK))
    body.append(path([(x(tmin), 70), (x(0), 70), (x(0), 54), (x(tmax), 54)], colour=BLUE, width=2.0))
    body.append(line(x(0), 100, x(delay), 100, colour=MUTED, width=5))
    body.append(line(x(reset_at), 100, x(total), 100, colour=MUTED, width=5))
    levels = [(loader_start, 146)]
    for k in range(1, 7):
        levels.append((loader_start + k * flash, 128 if k % 2 == 1 else 146))
    pts = [(x(tmin), 146), (x(loader_start), 146)]
    for k in range(1, 7):
        t_k = loader_start + k * flash
        y_prev = pts[-1][1]
        y_new = 128 if k % 2 == 1 else 146
        pts += [(x(t_k), y_prev), (x(t_k), y_new)]
    pts.append((x(tmax), pts[-1][1]))
    body.append(path(pts, colour=BLUE, width=2.0))
    body.append(line(x(flashes_end), 176, x(reset_at), 176, colour=BLUE, width=5))
    body.append(text((x(flashes_end) + x(reset_at)) / 2, 166, "watchdog, " + w["watchdog"], size=TEXT, fill=INK))
    body.append(path([(x(total), 240), (x(total), 224), (x(tmax), 224)], colour=BLUE, width=2.0))
    for t, label, y in ((0, "release", 34), (loader_start, w["delay"], 268), (flashes_end, f"{flashes_end * 1000:.0f} ms", 268), (total, w["total"], 268)):
        body.append(line(x(t), 40, x(t), 252, colour=RULE, width=0.8, dash="4 3"))
        body.append(text(x(t), y, label, size=TEXT, fill=INK))
    return frame(W, H, body)


def numbers_usb_roles(ex):
    """numbers/usb-roles: one socket, two roles. A host (the computer) supplies the power on the cable and starts every
    transfer; a device answers. A power bank puts power on the cable and starts nothing. No figures: the drawing says what
    each line carries, and the sections give the numbers."""
    w, h = 640, 260
    body = [text(w / 2, 22, "the host starts every transfer; the device answers", size=TEXT, fill=MUTED)]
    body.append(frame_box(40, 60, 170, 70, "host: the computer"))
    body.append(frame_box(390, 60, 170, 70, "device: board or instrument"))
    body.append(frame_box(390, 170, 170, 52, "power bank: power only"))
    body.append(line(210, 80, 390, 80, colour=BLUE, width=2.4))
    body.append(text(300, 72, "power (VBUS)", size=TEXT, fill=INK))
    body.append(line(210, 102, 390, 102, colour=INK, width=1.4))
    body.append(text(300, 118, "transfer request, from the host", size=TEXT, fill=INK))
    body.append(line(390, 130, 210, 130, colour=INK, width=1.4, dash="5 3"))
    body.append(text(300, 146, "answer, from the device", size=TEXT, fill=MUTED))
    body.append(line(475, 170, 475, 130, colour=BLUE, width=2.4))
    body.append(text(483, 152, "power only: no transfer", size=TEXT, anchor="start", fill=MUTED))
    body.append(text(w / 2, 246, "the data lines carry the request and the answer",
                     size=TEXT, fill=MUTED))
    return frame(w, h, body)


DRAWINGS.update({  # edition F, writer 2
    "numbers-starting-timeline": numbers_starting_timeline,
    "numbers-usb-roles": numbers_usb_roles,
})


if __name__ == "__main__":
    parts = yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]
    examples = course.load(parts)
    figures = catalogue()
    out = REPO / "build/figures"
    out.mkdir(parents=True, exist_ok=True)
    for ident in figures:
        drawing, done = svg(ident, examples)
        if "--list" in sys.argv:
            print(("drawn    " if done else "to draw  ") + ident)
            continue
        (out / f"{ident}.svg").write_text(drawing)
    for ident in DRAWINGS:
        if ident not in figures:
            raise SystemExit(f"figures: {ident} is drawn but has no entry (alt) in course/figures.yml")
