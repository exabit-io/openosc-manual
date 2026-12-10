#!/usr/bin/env python3
"""Formulas: written as mathematics in the source, set as drawings in the page.

A formula stands in a section between dollar signs, in TeX's notation for mathematics:

    The current that arrives through R3 leaves through R4:

    $$\\frac{V_A - V_B}{R_3} = \\frac{V_B}{R_4}$$

    so the power is $P = I^2 R$.

Two dollar signs put the formula on a line of its own (an equation a reader works with); one keeps it in the
sentence (a symbol, a short expression). Pandoc hands each on as a span of class `math`, and `set_formulas()` puts a
drawing in its place: fractions as fractions, subscripts as subscripts, in the web edition and in both PDFs alike.
No script runs in the page, and nothing is fetched: the drawing holds the outlines of its own characters.

The drawing is sized in em and sits on the baseline of the text around it, so it follows the size of that text. It
takes the colour of the text. Its accessible name is the formula as it was written.

A value from the data goes into a formula through the filter `tex`: `{{ x.volts | tex }}` turns "4.7 kΩ" into
`4.7\\,\\mathrm{k\\Omega}`, the number, a thin space and the unit upright, as a formula sets a quantity.

The typesetter is ziamath (pure Python, the same author's as schemdraw), with the STIX Two Math face it carries.

  python3 tools/maths.py '\\frac{a}{b}' out.svg     # one formula as a file, to look at
"""
import html
import re
import sys
import xml.etree.ElementTree as ET

SIZE = 20.0  # the drawing's own units to one em: the page scales the drawing to its text
SVG = "http://www.w3.org/2000/svg"
SPAN = re.compile(r'<span class="math (inline|display)">\\([(\[])(.*?)\\[)\]]</span>', re.S)
_set = {}


def _typesetter():
    try:
        import ziamath
    except ImportError:
        raise SystemExit("maths: ziamath is not installed: pip install ziamath==0.12 latex2mathml==3.81.1")
    ziamath.config.svg2 = False     # outlines in place, no <symbol id=...>: an id may not come twice in one page
    ziamath.config.precision = 2
    return ziamath


def drawing(tex, display=False):
    """The formula as an <svg> element in text, sized in em, its baseline on the line's."""
    key = (tex, display)
    if key not in _set:
        ziamath = _typesetter()
        try:
            math = ziamath.Math.fromlatex(tex, size=SIZE, color="currentColor", inline=not display)
            svg = math.svgxml()
        except Exception as error:  # the typesetter's own errors name no formula
            raise SystemExit(f"maths: this formula cannot be set: {tex!r} ({type(error).__name__}: {error})")
        left, top, width, height = (float(value) for value in svg.get("viewBox").split())
        if width <= 2.5 or height <= 2.5:
            raise SystemExit(f"maths: this formula sets to nothing: {tex!r}")
        below = top + height    # the part of the drawing under the baseline, which is y = 0
        svg.set("width", f"{width / SIZE:.3f}em")
        svg.set("height", f"{height / SIZE:.3f}em")
        svg.set("style", f"vertical-align: {-below / SIZE:.3f}em")
        svg.set("role", "img")
        svg.set("aria-label", tex)
        ET.register_namespace("", SVG)
        _set[key] = ET.tostring(svg, encoding="unicode")
    return _set[key]


def set_formulas(page):
    """(the page with a drawing for every formula, how many there were)."""
    count = 0

    def one(match):
        nonlocal count
        count += 1
        kind = match.group(1)
        tex = " ".join(html.unescape(match.group(3)).split())
        return f'<span class="math {kind}">{drawing(tex, display=kind == "display")}</span>'
    page = SPAN.sub(one, page)
    left = re.search(r'<span class="math[^>]*>\s*\\[(\[]', page)
    if left:
        raise SystemExit(f"maths: a formula was not set: {page[left.start():left.start() + 120]!r}")
    return page, count


def placed(tex, x, y, size, anchor="start", colour="currentColor"):
    """For a tool that draws: (the formula as an <svg> element to put inside a drawing, its width, its height), in the
    drawing's own units, with `size` units to the em and the formula's baseline at (x, y). `anchor` says which point
    of the formula x names: its start, its middle or its end."""
    ziamath = _typesetter()
    try:
        svg = ziamath.Math.fromlatex(tex, size=size, color=colour, inline=True).svgxml()
    except Exception as error:
        raise SystemExit(f"maths: this formula cannot be set: {tex!r} ({type(error).__name__}: {error})")
    left, top, width, height = (float(value) for value in svg.get("viewBox").split())
    shift = {"start": 0.0, "middle": width / 2, "end": width}[anchor]
    svg.set("x", f"{x - shift:.2f}")
    svg.set("y", f"{y + top:.2f}")
    svg.set("width", f"{width:.2f}")
    svg.set("height", f"{height:.2f}")
    svg.set("role", "img")
    svg.set("aria-label", tex)
    ET.register_namespace("", SVG)
    return ET.tostring(svg, encoding="unicode"), width, height


UNITS = {"Ω": r"\Omega ", "µ": r"\mu ", "μ": r"\mu ", "²": "^2", "³": "^3", "·": r"\cdot "}
QUANTITY = re.compile(r"^([+\-−±]?\d[\d.,]*)\s*(\S.*)?$")


def tex(value):
    """A quantity from the data in a formula's notation: "4.7 kΩ" gives 4.7\\,\\mathrm{k\\Omega}. A value that is not a
    number with a unit stops the build: a formula must not hold a phrase."""
    text = " ".join(str(value).replace("\u00a0", " ").replace("\u202f", " ").split())
    match = QUANTITY.match(text)
    if not match:
        raise SystemExit(f"maths: {value!r} is not a number with a unit, so it cannot stand in a formula: "
                         "give the formula a key that holds the bare quantity")
    number = match.group(1).replace("−", "-")
    unit = (match.group(2) or "").strip()
    if not unit:
        return number
    if not re.fullmatch(r"[A-Za-zΩµμ°%²³/·]+", unit):
        raise SystemExit(f"maths: the unit of {value!r} is not one this tool knows how to set: {unit!r}")
    if unit == "%":
        return number + r"\,\%"
    degree = unit.startswith("°")
    letters = "".join(UNITS.get(character, character) for character in unit.lstrip("°")).strip()
    return number + r"\," + (r"{}^{\circ}" if degree else "") + (r"\mathrm{" + letters + "}" if letters else "")


def main(arguments):
    if len(arguments) != 2:
        print(__doc__)
        return 2
    text = drawing(arguments[0], display=True)
    with open(arguments[1], "w") as out:
        out.write(text.replace("currentColor", "#1c2430"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
