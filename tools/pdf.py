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

A page number printed in a reference ("page 304", and the numbers of the contents) comes from CSS
(`target-counter`), and WeasyPrint can leave one a page behind: it lays the book out, fills the numbers in,
and when a filled-in number moves a heading over a page break, a reference laid out earlier keeps the old
number. One sentence that grows by a line can move a chapter to the next page and leave every number after
it one short. So every printed number is compared with the page its target is on. A number that is wrong is
written into a small stylesheet for that one target and the book is laid out again, until every number is
right; if that does not settle, the wrong numbers are reported like everything else. However many are wrong
in a layout, the next one corrects them: what stops the build at once is a page whose own printed number is
not its place in the book, because the comparison rests on that.

The PDF is written tagged: headings, lists, tables and the text that stands for each picture are marked in
it, so that a screen reader can read the book in order and find its way by the headings. Files named with
--attach are stored inside the PDF, where a PDF program lists them as attachments: the sketches of the
practice part, for a reader who has the PDF and nothing else.

The PDF is written in every case, so the page can be looked at. Exit status 3 when something is found.
It reads private attributes of WeasyPrint's layout (`Page._page_box`), which is why the build pins the
WeasyPrint version.
"""
import argparse
import datetime
import json
import re
import sys

from weasyprint import CSS, HTML, Attachment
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


def own_pages(document):
    """Sections made to be printed as one sheet (`page: own` in manual.yml, the class own-page) that run onto
    a second page."""
    seen = {}

    def walk(box, number):
        element = getattr(box, "element", None)
        if element is not None and "own-page" in (element.get("class") or "").split():
            seen.setdefault(element.get("id") or "", set()).add(number)
            return
        for child in getattr(box, "children", ()):
            walk(child, number)

    for number, page in enumerate(document.pages, 1):
        walk(page._page_box, number)
    return [{"page": max(pages), "section": section, "problem": "a section made for one page runs onto another",
             "text": f"pages {min(pages)} to {max(pages)}"} for section, pages in seen.items() if len(pages) > 1]


NUMBER = re.compile(r"(\d+)\)?\s*$")
ROUNDS = 6  # layouts at most, to get every printed page number right (one is enough since the numbers have digits of one width)


def printed(box, number, contents, found):
    """Collects the page numbers that references print: {the link's element: [page it is printed on, in the
    contents?, target, text]}. A reference broken over two lines is two boxes of one element."""
    element = getattr(box, "element", None)
    if element is not None and element.get("id") == "TOC":
        contents = True
    if getattr(box, "element_tag", "") == "a::after" and element is not None and (element.get("href") or "").startswith("#"):
        if contents or "xref" in (element.get("class") or "").split():
            entry = found.setdefault(id(element), [number, contents, element.get("href")[1:], ""])
            entry[3] += "".join(leaf.text for leaf in box.descendants() if isinstance(leaf, boxes.TextBox))
        return
    for child in getattr(box, "children", ()):
        printed(child, number, contents, found)


def first_content(box, names, number, where):
    """The page on which each element with an id first shows something: its first piece of text or its first
    picture. `names` are the ids of the elements around this box that have shown nothing yet."""
    element = getattr(box, "element", None)
    name = element.get("id") if element is not None else None
    if name and name not in where and name not in names:
        names = names + [name]
    if names and ((isinstance(box, boxes.TextBox) and box.text.strip()) or isinstance(box, boxes.ReplacedBox)):
        for name in names:
            where.setdefault(name, number)
        return
    for child in getattr(box, "children", ()):
        first_content(child, [name for name in names if name not in where], number, where)


def references(document):
    """(how many page numbers are printed, the wrong ones). A wrong one is {"page", "target", "contents",
    "printed", "target_page"}.

    A target's page is the page where a reader finds it: the page of its first text or picture. WeasyPrint's own
    list of anchors gives the page where the target's box begins, and a section whose heading did not fit at the
    foot of a page begins there with nothing in it: its heading, and the number a reader needs, are on the next
    page. The anchors are used only for a target that shows nothing at all (an empty mark set by place())."""
    where, begins, found = {}, {}, {}
    for number, page in enumerate(document.pages, 1):
        for name in page.anchors:
            begins.setdefault(name, number)
        first_content(page._page_box, [], number, where)
        printed(page._page_box, number, False, found)
    for name, number in begins.items():
        where.setdefault(name, number)
    wrong = []
    for number, contents, target, text in found.values():
        said = NUMBER.search(text)
        if target not in where or not said:
            wrong.append({"page": number, "target": target, "contents": contents, "printed": text.strip(), "target_page": where.get(target)})
        elif int(said.group(1)) != where[target]:
            wrong.append({"page": number, "target": target, "contents": contents, "printed": int(said.group(1)), "target_page": where[target]})
    return len(found), wrong


def numbering(document):
    """The first sheet whose printed page number is not its place in the book, as (sheet, number printed), or None.
    The numbers are in the page margins. The check of the references compares a printed number with the sheet its
    target is on, so the two have to be the same thing."""
    for number, page in enumerate(document.pages, 1):
        for box in page._page_box.children:
            if isinstance(box, boxes.MarginBox):
                text = "".join(leaf.text for leaf in box.descendants() if isinstance(leaf, boxes.TextBox)).strip()
                if text.isdigit() and int(text) != number:
                    return number, text
    return None


def corrections(wrong, fixed):
    """A stylesheet that prints the right number for each target whose number came out wrong. It is handed
    to WeasyPrint beside the page's own stylesheets, where a rule only wins with `!important`."""
    for item in wrong:
        if item["target_page"] is not None:
            fixed[(item["target"], item["contents"])] = item["target_page"]
    rules = []
    for (target, contents), number in sorted(fixed.items()):
        if contents:
            rules.append(f'nav#TOC a[href="#{target}"]::after {{ content: leader(".") "{number}" !important; }}')
        else:
            rules.append(f'a.xref[href="#{target}"]::after {{ content: " (page {number})" !important; }}')
    return "@media print {\n" + "\n".join(rules) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("html")
    parser.add_argument("pdf")
    parser.add_argument("--stylesheet", action="append", default=[])
    parser.add_argument("--report", help="write what was found to this JSON file")
    parser.add_argument("--attach", action="append", default=[], metavar="FILE=NAME=DESCRIPTION",
                        help="store this file inside the PDF under this name, with this description")
    parser.add_argument("--date", type=int, help="the time of the attachments, in seconds since 1970 (the build's own time)")
    arguments = parser.parse_args()
    stylesheets = [CSS(filename=name) for name in arguments.stylesheet]
    fixed, history = {}, []
    for layout in range(1, ROUNDS + 1):
        extra = [CSS(string=corrections([], fixed))] if fixed else []
        document = HTML(filename=arguments.html).render(stylesheets=stylesheets + extra)
        count, wrong = references(document)
        odd = numbering(document)
        if odd:
            sys.exit(f"pdf: sheet {odd[0]} carries the page number {odd[1]}: the pages are no longer numbered from 1 at the "
                     "first sheet, and the check of the printed page numbers rests on that: read references() in tools/pdf.py")
        if count and not any(item["target_page"] is not None for item in wrong) and wrong:
            sys.exit(f"pdf: {len(wrong)} of {count} page references have no target or no number, first {wrong[0]}: "
                     "WeasyPrint's boxes changed, or a link points nowhere: read references() in tools/pdf.py")
        history.append(wrong)
        if not wrong:
            break
        corrections(wrong, fixed)
    stamp = datetime.datetime.fromtimestamp(arguments.date, datetime.timezone.utc) if arguments.date is not None else None
    attachments = []
    for item in arguments.attach:
        filename, name, description = item.split("=", 2)
        attachments.append(Attachment(filename=filename, name=name, description=description, created=stamp, modified=stamp,
                                      relationship="Supplement"))
    document.write_pdf(arguments.pdf, pdf_tags=True, attachments=attachments or None)
    found, broken = outside(document), breaks(document) + own_pages(document)
    if arguments.report:
        with open(arguments.report, "w") as report:
            json.dump({"pages": len(document.pages), "outside": found, "breaks": broken,
                       "references": {"printed": count, "layouts": len(history), "corrected": history[:-1] if not wrong else history,
                                      "wrong": wrong}}, report, indent=1, ensure_ascii=False)
            report.write("\n")
    pages = {}
    for item in found:
        pages.setdefault((item["page"], item["section"]), []).append(item["text"])
    for (page, section), texts in sorted(pages.items()):
        print(f"  page {page}, #{section}: {len(texts)} piece(s) outside the page, first: {texts[0]!r}")
    for item in broken:
        print(f"  page {item['page']}, #{item['section']}: {item['problem']}: {item['text']!r}")
    if len(history) > 1:
        targets = sorted({item["target"] for round in history for item in round})
        print(f"  {count} printed page numbers checked; {len(targets)} target(s) needed their number set by hand in "
              f"{len(history)} layouts: {', '.join(targets)[:200]}")
    for item in wrong:
        print(f"  page {item['page']}: a reference to #{item['target']} prints {item['printed']!r}, and its target is on "
              f"page {item['target_page']}")
    return 3 if found or broken or wrong else 0


if __name__ == "__main__":
    sys.exit(main())
