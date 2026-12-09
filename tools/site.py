#!/usr/bin/env python3
"""The web edition: the newest edition of every board's manual as one small site (GitHub Pages).

  python3 tools/build.py --all --release --formats html
  python3 tools/site.py site          # writes site/: index.html, and <board>/index.html with what that page needs
  python3 tools/site.py --published   # prints published=true or published=false (for the workflow)

The site shows the edition that this tree builds and nothing older: the manual follows OpenOSC release by
release, and only its newest edition is kept up. The workflow "Publish the web edition" runs this when main
moves, and deploys only an edition that has its date in editions.yml (an edition without a date is not
published, so it is not shown either).
"""
import argparse
import html
from pathlib import Path
import shutil
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import edition as editions  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
BESIDE = ("assets", "fonts", "photos", "shots")     # what a manual's web page loads from beside itself

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OpenOSC user manuals</title>
<style>
  body {{ font: 1.05rem/1.55 system-ui, sans-serif; color: #10151d; background: #fff; margin: 0; }}
  main {{ max-width: 40rem; margin: 0 auto; padding: 2.5rem 1.25rem 4rem; }}
  h1 {{ font-size: 1.9rem; line-height: 1.2; margin: 0 0 .4rem; border-top: .3rem solid #f5c518; padding-top: 1rem; }}
  .edition {{ font-weight: 600; margin: 0 0 1.5rem; }}
  ul.manuals {{ list-style: none; padding: 0; margin: 1.5rem 0; }}
  ul.manuals li {{ margin: .6rem 0; }}
  ul.manuals a {{ display: block; padding: .9rem 1.1rem; border: .12rem solid #10151d; border-radius: .4rem;
                 color: inherit; text-decoration: none; font-weight: 700; font-size: 1.15rem; }}
  ul.manuals a:hover, ul.manuals a:focus {{ background: #fdf3c4; }}
  ul.manuals small {{ display: block; font-weight: 400; font-size: .95rem; }}
  a {{ color: #0b4f9e; }}
  .small {{ font-size: .93rem; color: #3b4452; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background: #10151d; color: #eef1f5; }}
    ul.manuals a {{ border-color: #eef1f5; }}
    ul.manuals a:hover, ul.manuals a:focus {{ background: #2a3340; }}
    a {{ color: #8fc1ff; }} .small {{ color: #b8c0cc; }}
  }}
</style>
</head>
<body>
<main>
<h1>OpenOSC user manuals</h1>
<p class="edition">Edition {edition}, for OpenOSC {upstream}{dated}. This is the newest edition.</p>
<p>User manuals for the ZOYI ZT-703S and ZT-706S running
<a href="https://github.com/bve/OpenOSC">OpenOSC</a>, the open-source firmware by bve. They assume no earlier
knowledge and start at the first key press. The ZT-706S manual goes on to the inside of the instrument, for people
who repair or modify one, and as the first step for people who want to contribute to OpenOSC. Choose your
instrument:</p>
<ul class="manuals">
{manuals}
</ul>
<p>To print it or to read it without a connection, take the PDF, A4 or US Letter:
<a href="{release}">the files of edition {edition}</a>. The practice sketches are there too.</p>
<p>This site always shows the newest edition, and only that one is kept up: the manual follows OpenOSC release by
release. Found a mistake? <a href="{issues}">Report it</a>, with the edition and the section.</p>
<p class="small">The manuals are independent of ZOYI and of the OpenOSC project, and come without warranty: read
&ldquo;Before you use this manual&rdquo; at the start of each one. Copyright &copy; {year} Exabit, Inc., under
the GNU General Public License, version 3 only. <a href="{source}">Source</a>.</p>
</main>
</body>
</html>
"""


def boards():
    found = [yaml.safe_load(path.read_text(encoding="utf-8")) for path in sorted((REPO / "boards").glob("*.yml"))]
    return sorted(found, key=lambda board: board["label"], reverse=True)


def build(target):
    edition = editions.current()
    repository = yaml.safe_load((REPO / "manual.yml").read_text(encoding="utf-8"))["publication"]["repository"]
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    rows = []
    for board in boards():
        built = REPO / "build" / board["id"]
        page = built / f"OpenOSC-Manual-{board['name']}-v{edition['version']}.html"
        if not page.is_file():
            raise SystemExit(f"site: {page.relative_to(REPO)} is not built: python3 tools/build.py --all --release --formats html")
        home = target / board["id"]
        home.mkdir()
        shutil.copyfile(page, home / "index.html")
        for name in BESIDE:
            if (built / name).is_dir():
                shutil.copytree(built / name, home / name)
        rows.append(f'<li><a href="{board["id"]}/">{html.escape(board["label"])}'
                    f'<small>Read the manual for the {html.escape(board["label"])} online</small></a></li>')
    date = edition["date"]
    (target / "index.html").write_text(PAGE.format(
        edition=edition["version"], upstream=edition["upstream"],
        dated=f", published {date}" if date else "", manuals="\n".join(rows),
        release=f"https://github.com/{repository}/releases/tag/{editions.tag(edition)}",
        issues=f"https://github.com/{repository}/issues", source=f"https://github.com/{repository}",
        year=str(date)[:4] if date else ""), encoding="utf-8")
    (target / ".nojekyll").write_text("")       # the files are served as they are
    size = sum(path.stat().st_size for path in target.rglob("*") if path.is_file())
    print(f"site: {target} holds edition {edition['version']} for {len(rows)} boards, {size // 1024} KiB")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", nargs="?", help="the folder to write the site into")
    parser.add_argument("--published", action="store_true", help="print published=true when the edition has its date")
    arguments = parser.parse_args()
    if arguments.published:
        edition = editions.current()
        print(f"published={'true' if edition['listed'] and edition['date'] else 'false'}")
        return
    if not arguments.target:
        parser.error("name the folder to write the site into")
    build(REPO / arguments.target if not Path(arguments.target).is_absolute() else Path(arguments.target))


if __name__ == "__main__":
    main()
