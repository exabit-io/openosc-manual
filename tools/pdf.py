#!/usr/bin/env python3
"""Render the print page to a PDF and report everything that sticks out of a page.

  python tools/pdf.py print.html manual.pdf --stylesheet page-a4.css --report layout-a4.json

tools/build.py runs this with the Python that WeasyPrint is installed for (the interpreter named in the
first line of the `weasyprint` command), because it needs WeasyPrint as a library: after the layout it
walks the boxes of every page and compares each piece of text and each picture with the page's content
area. A table whose words cannot wrap, a long path, a picture that is too wide: all of them end up
beyond the right edge, where a PDF viewer simply cuts them off. Nobody reads 200 pages after every
build, so the build has to notice.

Two more things a reader trips over are looked for on every page: a heading left alone at the foot of a
page with its text on the next one, and a table row cut in two by a page break.

The PDF is written in every case, so the page can be looked at. Exit status 3 when something is found.
It reads private attributes of WeasyPrint's layout (`Page._page_box`), which is why the build pins the
WeasyPrint version.
"""
import argparse
import json
import sys

from weasyprint import CSS, HTML
from weasyprint.formatting_structure import boxes

TOLERANCE = 1.0  # CSS pixels (1/96 inch): rounding, and the overhang of an italic letter


def walk(box, section, found, page, limits):
    """Depth first through the boxes of one page, remembering the nearest element with an id."""
    element = getattr(box, "element", None)
    if element is not None and element.get("id"):
        section = element.get("id")
    left, top, right, bottom = limits
    if isinstance(box, boxes.TextBox):
        x, y, width, height, what = box.position_x, box.position_y, box.width, box.height, box.text.strip()
    elif isinstance(box, boxes.ReplacedBox):
        x, y, width, height, what = box.border_box_x(), box.border_box_y(), box.border_width(), box.border_height(), "(picture)"
    else:
        x = None
    if x is not None and what:
        over = max(x + width - right, left - x)
        under = y + height - bottom
        if over > TOLERANCE or under > TOLERANCE:
            found.append({"page": page, "section": section or "", "text": what[:60],
                          "beyond_side_px": round(max(over, 0), 1), "beyond_bottom_px": round(max(under, 0), 1)})
    for child in getattr(box, "children", ()):
        walk(child, section, found, page, limits)


def outside(document):
    found = []
    for number, page in enumerate(document.pages, 1):
        page_box = page._page_box
        left, top = page_box.content_box_x(), page_box.content_box_y()
        limits = (left, top, left + page_box.width, top + page_box.height)
        for child in page_box.children:
            if not isinstance(child, boxes.MarginBox):  # Running heads and page numbers live in the margins.
                walk(child, None, found, number, limits)
    return found


HEADINGS = ("h1", "h2", "h3", "h4", "h5", "h6")


def flow(box, state, leaves, rows):
    """The page's running text in reading order: every piece of text or picture with the heading it is part
    of (or None), and the table rows of the page. `state` is (nearest id, heading element, inside a repeated
    table header)."""
    section, heading, repeated = state
    element = getattr(box, "element", None)
    if element is not None and element.get("id"):
        section = element.get("id")
    if getattr(box, "element_tag", None) in HEADINGS and element is not None:
        heading = element
    if isinstance(box, boxes.TableRowGroupBox) and (box.is_header or box.is_footer):
        repeated = True
    if isinstance(box, boxes.TableRowBox) and element is not None and not repeated:
        rows.append((element, section))
    if (isinstance(box, boxes.TextBox) and box.text.strip()) or isinstance(box, boxes.ReplacedBox):
        leaves.append((heading, section, box.text.strip() if isinstance(box, boxes.TextBox) else "(picture)"))
    for child in getattr(box, "children", ()):
        flow(child, (section, heading, repeated), leaves, rows)


def breaks(document):
    """Headings stranded at the foot of a page, and table rows that continue on the next page."""
    found, earlier = [], {}
    for number, page in enumerate(document.pages, 1):
        leaves, rows = [], []
        for child in page._page_box.children:
            if not isinstance(child, (boxes.MarginBox, boxes.FootnoteAreaBox)):
                flow(child, (None, None, False), leaves, rows)
        if leaves and leaves[-1][0] is not None and "part" not in (leaves[-1][0].get("class") or "").split():
            heading, section, _ = leaves[-1]
            found.append({"page": number, "section": section or "", "problem": "a heading is the last thing on the page",
                          "text": " ".join("".join(heading.itertext()).split())[:60]})
        for element, section in rows:
            if earlier.get(id(element), number) != number:
                found.append({"page": number, "section": section or "", "problem": "a table row continues from the page before",
                              "text": " ".join("".join(element.itertext()).split())[:60]})
            earlier[id(element)] = number
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("html")
    parser.add_argument("pdf")
    parser.add_argument("--stylesheet", action="append", default=[])
    parser.add_argument("--report", help="write what was found to this JSON file")
    arguments = parser.parse_args()
    document = HTML(filename=arguments.html).render(stylesheets=[CSS(filename=name) for name in arguments.stylesheet])
    document.write_pdf(arguments.pdf)
    found, broken = outside(document), breaks(document)
    if arguments.report:
        with open(arguments.report, "w") as report:
            json.dump({"pages": len(document.pages), "outside": found, "breaks": broken}, report, indent=1,
                      ensure_ascii=False)
            report.write("\n")
    pages = {}
    for item in found:
        pages.setdefault((item["page"], item["section"]), []).append(item["text"])
    for (page, section), texts in sorted(pages.items()):
        print(f"  page {page}, #{section}: {len(texts)} piece(s) outside the page, first: {texts[0]!r}")
    for item in broken:
        print(f"  page {item['page']}, #{item['section']}: {item['problem']}: {item['text']!r}")
    return 3 if found or broken else 0


if __name__ == "__main__":
    sys.exit(main())
