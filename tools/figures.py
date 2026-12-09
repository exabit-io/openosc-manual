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
    w, h, left, top, pw, ph = 560, 300, 70, 24, 450, 210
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
    body.append(text(x1 - 8, y1 - 8, f"{share} after one time constant", size=10, anchor="end", fill=MUTED))
    body.append(text(left + pw / 2, h - 6,
                     f"time, in time constants (τ = R × C; for {tau['ohms']} and {tau['farads']}, τ = {tau['tau']})",
                     size=10.5))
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
    body.append(text(left + pw - 8, top + ph * 0.30, f"{a['current']} through {a['ohms']}: {a['volts']}", size=10,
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
    body.append(text(x(reading) + 10, y - 10, "a reading", size=10, anchor="start", fill=RED))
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
    height = 170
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
    body.append(text(left + pw * 0.45, top + ph * 0.45, f"{a['ohms']}: twice the current, four times the heat", size=10,
                     anchor="end", fill=MUTED))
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
    body.append(text(w - 10, 18, f"duty = width ÷ period: {x['duty']} here; the average is {x['average']} for a high of {x['high']}",
                     size=10.5, anchor="end"))
    return frame(w, h, body)


DRAWINGS.update({
    "series-pair": series_pair, "parallel-pair": parallel_pair, "kvl-loop": kvl_loop, "kcl-joint": kcl_joint,
    "ladder-two-node": ladder_two_node, "loaded-divider": loaded_divider_fig, "thevenin-equivalent": thevenin_equivalent,
    "source-load": source_load_fig, "current-flow": current_flow, "power-curve": power_curve, "dc-ac": dc_ac,
    "wave-numbers": wave_numbers, "pulse-numbers": pulse_numbers,
})


def superposition_fig(ex):
    """The senior's circuit: the battery through R1 to node N, R3 from N to ground; the generator through C1 and R2
    to N; channel 1 on GEN, channel 2 on N, the meter across R3."""
    def build(d, elm, c):
        t = _kit_texts(BT1="bt-9v", R1="r-10k", R2="r-10k", R3="r-10k", C1="c-100n")
        source = c.cell(d, elm, t, "up", 6, plus="end")
        d += elm.Line().right().length(1)
        d += elm.Resistor().right().label(c.label(t, "R1"))
        d += (n := elm.Dot().label("N", "top"))
        d += elm.Resistor().down().length(6).label(c.label(t, "R3"), "bottom")
        d += (g := elm.Dot())
        d += elm.Line().left().tox(source.start)
        d += elm.Ground().at(g.center)
        d += elm.Resistor().at(n.center).right().label(c.label(t, "R2"))
        d += elm.Capacitor().right().label(c.label(t, "C1"))
        d += (gen := elm.Dot(open=True).color(c.GEN).label("GEN\n(channel 1)", "right", color=c.GEN))
        d += elm.Line().at(n.center).up().length(1.5)
        c.tap(d, elm, "CH2, and the\nmeter's red lead", "top", c.CH2)
        d += elm.Line().at(g.center).right().length(6)
        d += elm.Dot(open=True).label("ground clips, GEN ground,\nthe meter's black lead", "right")
    return _schematic(build)[0]


DRAWINGS["superposition"] = superposition_fig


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
