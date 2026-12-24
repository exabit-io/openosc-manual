#!/usr/bin/env python3
"""The OpenOSC firmware checkout the manual is built against.

  OPENOSC_ROOT=/path/to/OpenOSC   use that checkout as it is
  otherwise                       clone the release pinned in openosc.lock into ./openosc and apply patches/

  python3 tools/openosc.py                # prepare the checkout and print its path, version and commit
  python3 tools/openosc.py --pin v0.24.0  # point openosc.lock at another tag (then rebuild and run tools/release.py)
  python3 tools/openosc.py --latest       # the newest release tag of the repository, and whether the lock is behind

openosc.lock names the release the manual is built against: the tag, its commit, the wiki's commit at the
time of pinning and the names of the release's files. openosc.accepted.json names the release the text was
last brought into line with; tools/release.py lists what lies between the two.

patches/ holds changes the manual needs that OpenOSC has not merged yet. A patch that is already in the
checkout is skipped, so the file can stay until the pinned release contains it.
"""
import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.request

REPO = Path(__file__).resolve().parents[1]
LOCK = REPO / "openosc.lock"
ACCEPTED = REPO / "openosc.accepted.json"


def git(path, *arguments, check=True):
    return subprocess.run(["git", "-C", str(path), *arguments], check=check, capture_output=True, text=True)


def apply_patches(path):
    """patches/ is one stack, applied in order to the release as it was cloned. A patch may change lines that an
    earlier one added, so the patches cannot be recognised one by one once they are all in: the checkout
    remembers which stack it carries (the patch files and the difference they made), and anything else is put
    back to the release and patched again."""
    patches = sorted((REPO / "patches").glob("*.patch"))
    stamp = (path / git(path, "rev-parse", "--git-dir").stdout.strip() / "openosc-manual-patches").resolve()

    def state():
        digest = hashlib.sha256()
        for patch in patches:
            digest.update(patch.name.encode() + b"\0" + patch.read_bytes())
        digest.update(git(path, "diff").stdout.encode())
        return digest.hexdigest()

    if stamp.exists() and stamp.read_text().strip() == state():
        return
    git(path, "checkout", "--quiet", ".")
    for patch in patches:
        if git(path, "apply", "--reverse", "--check", str(patch), check=False).returncode == 0:
            continue  # The release already has it: merged upstream.
        if git(path, "apply", "--check", str(patch), check=False).returncode != 0:
            raise SystemExit(f"openosc: {patch.relative_to(REPO)} does not apply to {path}: update or remove it")
        git(path, "apply", str(patch))
    stamp.write_text(state() + "\n")


def lock():
    return json.loads(LOCK.read_text())


def accepted():
    return json.loads(ACCEPTED.read_text())


def have(path, repository, commit):
    """Make `commit` readable in the checkout at `path`: a shallow fetch of that one commit when it is not there."""
    if git(path, "cat-file", "-e", f"{commit}^{{commit}}", check=False).returncode != 0:
        git(path, "fetch", "--quiet", "--depth", "1", repository, commit)


def wiki_repository():
    return re.sub(r"(\.git)?$", ".wiki.git", lock()["repository"], count=1)


@cache
def wiki():
    """A clone of the project's wiki, the main source of the manual's facts: OPENOSC_WIKI, or ./openosc-wiki.
    Its files are the pages of the commit that openosc.lock pins. Some tools read a page as a file and cite it by
    line (tools/blocks.py, tools/scpi.py, tools/wireless.py), and the wiki moves between a pin and a build: a
    clone left on its newest commit would have them read pages the manual was not written against. Our own clone
    is put on the pinned commit. A clone given by OPENOSC_WIKI is used as it is, like OPENOSC_ROOT, and the tools
    stop if it is on another commit. To read a page of another commit: `git show <commit>:<Page>.md`."""
    given = os.environ.get("OPENOSC_WIKI")
    path = Path(given).resolve() if given else REPO / "openosc-wiki"
    if not (path / ".git").exists():
        subprocess.run(["git", "clone", "--quiet", wiki_repository(), str(path)], check=True)
    for commit in {lock().get("wiki"), accepted().get("wiki") if ACCEPTED.exists() else None} - {None}:
        if git(path, "cat-file", "-e", f"{commit}^{{commit}}", check=False).returncode != 0:
            git(path, "fetch", "--quiet", "origin")
    pinned = lock().get("wiki")
    here = git(path, "rev-parse", "HEAD").stdout.strip()
    if pinned and here != pinned:
        if given:
            raise SystemExit(f"openosc: OPENOSC_WIKI ({path}) is on {here[:10]}, and openosc.lock pins the wiki at "
                             f"{pinned[:10]}: check that commit out there, or unset OPENOSC_WIKI")
        git(path, "checkout", "--quiet", "--detach", pinned)
    return path


def numbers(tag):
    """v0.23.19 -> (0, 23, 19); None for a tag that is not a release."""
    match = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)", tag)
    return tuple(map(int, match.groups())) if match else None


def tags():
    """Every release tag of the repository, oldest first, with the commit each one points at."""
    listing = subprocess.run(["git", "ls-remote", "--tags", lock()["repository"]], check=True, capture_output=True,
                             text=True).stdout.split()
    commits = dict(zip(listing[1::2], listing[0::2]))
    found = {}
    for ref, commit in commits.items():
        tag = ref[len("refs/tags/"):].removesuffix("^{}")
        if numbers(tag):
            found[tag] = commits.get(f"refs/tags/{tag}^{{}}", commit)  # An annotated tag: the commit, not the tag object.
    return dict(sorted(found.items(), key=lambda item: numbers(item[0])))


def github(path):
    """A public GitHub API document about the firmware's repository, or None when it cannot be had."""
    name = re.match(r"https://github\.com/([^/]+/[^/]+?)(\.git)?$", lock()["repository"])
    if not name:
        return None
    request = urllib.request.Request(f"https://api.github.com/repos/{name.group(1)}/{path}",
                                     headers={"User-Agent": "openosc-manual-tools", "Accept": "application/vnd.github+json"})
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")  # CI: a higher request limit.
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as reply:
            return json.load(reply)
    except OSError as error:
        print(f"openosc: {request.full_url}: {error}", file=sys.stderr)
        return None


@cache
def root():
    """The firmware checkout: OPENOSC_ROOT, or ./openosc at the commit of openosc.lock with patches applied."""
    given = os.environ.get("OPENOSC_ROOT")
    if given:
        path = Path(given).resolve()
        if "--board" not in (path / "scripts/emulator.py").read_text():
            raise SystemExit(f"openosc: {path} has no scripts/emulator.py --board: apply patches/ to it")
        return path
    pinned = lock()
    path = REPO / "openosc"
    if not (path / ".git").exists():
        subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "--quiet", "--depth", "1", "--branch", pinned["ref"],
                        pinned["repository"],
                        str(path)], check=True)
    if git(path, "rev-parse", "HEAD").stdout.strip() != pinned["commit"]:
        git(path, "checkout", "--quiet", ".")  # Drop applied patches before moving to another release.
        git(path, "fetch", "--quiet", "--depth", "1", "origin", "tag", pinned["ref"])
        git(path, "checkout", "--quiet", "--detach", pinned["commit"])
    if git(path, "rev-parse", "HEAD").stdout.strip() != pinned["commit"]:
        raise SystemExit(f"openosc: {pinned['ref']} is not {pinned['commit']}: openosc.lock is out of date")
    apply_patches(path)
    return path


def version():
    return (root() / "VERSION").read_text().strip()


def pin(ref):
    """Point openosc.lock at a release: its commit, the wiki as it is now, the names of the release's files,
    and whether its author published it as a pre-release."""
    known = tags()
    if ref not in known:
        raise SystemExit(f"openosc: no release tag {ref} in {lock()['repository']}")
    entry = lock()
    entry.update(ref=ref, commit=known[ref])
    entry["wiki"] = subprocess.run(["git", "ls-remote", wiki_repository(), "HEAD"], check=True, capture_output=True,
                                   text=True).stdout.split()[0]
    release = github(f"releases/tags/{ref}")
    if release is None:
        raise SystemExit(f"openosc: could not read the files of release {ref} from GitHub; nothing was changed")
    entry["files"] = sorted(asset["name"] for asset in release["assets"])
    entry["prerelease"] = bool(release.get("prerelease"))  # as its author published it: the manual says so
    LOCK.write_text(json.dumps(entry, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pin", metavar="TAG")
    parser.add_argument("--latest", action="store_true", help="name the newest release; exit status 1 when the lock is older")
    arguments = parser.parse_args()
    if arguments.latest:
        newest = list(tags())[-1]
        behind = numbers(newest) > numbers(lock()["ref"])
        print(f"openosc: newest release {newest}, openosc.lock has {lock()['ref']}" + (": behind" if behind else ""))
        sys.exit(1 if behind else 0)
    if arguments.pin:
        pin(arguments.pin)
    print(f"openosc: {root()}  version {version()}  commit {git(root(), 'rev-parse', '--short', 'HEAD').stdout.strip()}")
