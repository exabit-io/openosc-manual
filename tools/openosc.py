#!/usr/bin/env python3
"""The OpenOSC firmware checkout the manual is built against.

  OPENOSC_ROOT=/path/to/OpenOSC   use that checkout as it is
  otherwise                       clone the release pinned in openosc.lock into ./openosc and apply patches/

  python3 tools/openosc.py                # prepare the checkout and print its path, version and commit
  python3 tools/openosc.py --pin v0.24.0  # point openosc.lock at another tag (then rebuild and read the work list)

patches/ holds changes the manual needs that OpenOSC has not merged yet. A patch that is already in the
checkout is skipped, so the file can stay until the pinned release contains it.
"""
import argparse
from functools import cache
import json
import os
from pathlib import Path
import subprocess

REPO = Path(__file__).resolve().parents[1]
LOCK = REPO / "openosc.lock"


def git(path, *arguments, check=True):
    return subprocess.run(["git", "-C", str(path), *arguments], check=check, capture_output=True, text=True)


def apply_patches(path):
    for patch in sorted((REPO / "patches").glob("*.patch")):
        if git(path, "apply", "--reverse", "--check", str(patch), check=False).returncode == 0:
            continue  # Already there: merged upstream, or applied by an earlier run.
        if git(path, "apply", "--check", str(patch), check=False).returncode != 0:
            raise SystemExit(f"openosc: {patch.relative_to(REPO)} does not apply to {path}: update or remove it")
        git(path, "apply", str(patch))


@cache
def root():
    """The firmware checkout: OPENOSC_ROOT, or ./openosc at the commit of openosc.lock with patches applied."""
    given = os.environ.get("OPENOSC_ROOT")
    if given:
        path = Path(given).resolve()
        if "--board" not in (path / "scripts/emulator.py").read_text():
            raise SystemExit(f"openosc: {path} has no scripts/emulator.py --board: apply patches/ to it")
        return path
    lock = json.loads(LOCK.read_text())
    path = REPO / "openosc"
    if not (path / ".git").exists():
        subprocess.run(["git", "-c", "advice.detachedHead=false", "clone", "--quiet", "--depth", "1", "--branch", lock["ref"],
                        lock["repository"],
                        str(path)], check=True)
    if git(path, "rev-parse", "HEAD").stdout.strip() != lock["commit"]:
        git(path, "checkout", "--quiet", ".")  # Drop applied patches before moving to another release.
        git(path, "fetch", "--quiet", "--depth", "1", "origin", "tag", lock["ref"])
        git(path, "checkout", "--quiet", "--detach", lock["commit"])
    if git(path, "rev-parse", "HEAD").stdout.strip() != lock["commit"]:
        raise SystemExit(f"openosc: {lock['ref']} is not {lock['commit']}: openosc.lock is out of date")
    apply_patches(path)
    return path


def version():
    return (root() / "VERSION").read_text().strip()


def pin(ref):
    lock = json.loads(LOCK.read_text())
    listing = subprocess.run(["git", "ls-remote", lock["repository"], f"refs/tags/{ref}^{{}}", f"refs/tags/{ref}"],
                             check=True, capture_output=True, text=True).stdout.split()
    if not listing:
        raise SystemExit(f"openosc: no tag {ref} in {lock['repository']}")
    # An annotated tag is listed twice: the tag object, and `<ref>^{}` with the commit it points at.
    commits = dict(zip(listing[1::2], listing[0::2]))
    lock.update(ref=ref, commit=commits.get(f"refs/tags/{ref}^{{}}", commits[f"refs/tags/{ref}"]))
    LOCK.write_text(json.dumps(lock, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pin", metavar="TAG")
    arguments = parser.parse_args()
    if arguments.pin:
        pin(arguments.pin)
    print(f"openosc: {root()}  version {version()}  commit {git(root(), 'rev-parse', '--short', 'HEAD').stdout.strip()}")
