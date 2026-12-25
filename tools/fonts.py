#!/usr/bin/env python3
"""Fetch the manual's fonts into build/fonts, pinned by commit and SHA-256 (fonts.lock.json).

Atkinson Hyperlegible Next and Atkinson Hyperlegible Mono, Braille Institute of America, SIL Open Font
License 1.1. The font files are not kept in this repository; each font repository's OFL.txt is fetched with
them and shipped beside the fonts in the HTML build.

  python3 tools/fonts.py                 # download what is missing and verify everything
  python3 tools/fonts.py --update-lock   # re-pin the hashes after changing COMMITS or FILES
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

REPO = Path(__file__).resolve().parents[1]
FONTS = REPO / "build/fonts"
LOCK = REPO / "fonts.lock.json"
COMMITS = {
    "googlefonts/atkinson-hyperlegible-next": "7925f50f649b3813257faf2f4c0b381011f434f1",
    "googlefonts/atkinson-hyperlegible-next-mono": "154d50362016cc3e873eb21d242cd0772384c8f9",
}
# Static instances: WeasyPrint picks them by family, weight and style from manual.css.
FILES = {
    "googlefonts/atkinson-hyperlegible-next": [
        "fonts/ttf/AtkinsonHyperlegibleNext-Regular.ttf", "fonts/ttf/AtkinsonHyperlegibleNext-Italic.ttf",
        "fonts/ttf/AtkinsonHyperlegibleNext-SemiBold.ttf", "fonts/ttf/AtkinsonHyperlegibleNext-SemiBoldItalic.ttf",
        "fonts/ttf/AtkinsonHyperlegibleNext-Bold.ttf", "fonts/ttf/AtkinsonHyperlegibleNext-BoldItalic.ttf",
        "fonts/ttf/AtkinsonHyperlegibleNext-ExtraBold.ttf", "OFL.txt"],
    "googlefonts/atkinson-hyperlegible-next-mono": [
        "fonts/ttf/AtkinsonHyperlegibleMono-Regular.ttf", "fonts/ttf/AtkinsonHyperlegibleMono-SemiBold.ttf",
        "OFL.txt"],
}


def local_name(repository, path):
    name = Path(path).name
    return f"OFL-{repository.split('/')[1]}.txt" if name == "OFL.txt" else name


def fetch(url, tries=6):
    """One file's bytes. The host now and then answers 503 or drops the connection: wait and ask again.
    What arrives is checked against fonts.lock.json by the caller, so a retry can bring nothing wrong in."""
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if attempt == tries or (error.code < 500 and error.code != 429):
                raise
            why = f"HTTP {error.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            if attempt == tries:
                raise
            why = str(getattr(error, "reason", error))
        wait = 5 * attempt
        print(f"fonts: {url.rsplit('/', 1)[1]}: {why}; try {attempt + 1} of {tries} in {wait} s", file=sys.stderr)
        time.sleep(wait)


def ensure(update_lock=False):
    """Return the font directory with every pinned file present and verified."""
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    FONTS.mkdir(parents=True, exist_ok=True)
    seen = {}
    for repository, paths in FILES.items():
        for path in paths:
            name = local_name(repository, path)
            target = FONTS / name
            if not target.exists():
                url = f"https://raw.githubusercontent.com/{repository}/{COMMITS[repository]}/{path}"
                data = fetch(url)
                partial = target.with_suffix(target.suffix + ".part")
                partial.write_bytes(data)
                partial.replace(target)
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            seen[name] = digest
            if not update_lock and lock.get(name) != digest:
                target.unlink()
                raise SystemExit(f"fonts: {name} does not match fonts.lock.json (removed; run again, "
                                 "or --update-lock after reviewing the change)")
    if update_lock:
        LOCK.write_text(json.dumps(seen, indent=2, sort_keys=True) + "\n")
    return FONTS


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--update-lock", action="store_true")
    directory = ensure(parser.parse_args().update_lock)
    print(f"fonts: {len(list(directory.glob('*.ttf')))} font files verified in {directory.relative_to(REPO)}")
