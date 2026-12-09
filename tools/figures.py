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
