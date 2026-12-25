#!/usr/bin/env python3
"""Where did a cited line of the firmware's source go between two releases?

The board files cite the firmware by file and line (`src/platform/input.cpp:15-17, 36`), and the manual prints those
cites. A release moves lines. For every such cite in the given files, each cited line is followed through the diff
of the two releases: a line that did not change gets its new number; a line that changed or went is listed, and
someone reads it, because then what the cite was for may have changed too.

  python3 tools/cites.py v0.23.20 v0.24.3 boards/zt706s.yml boards/zt703s.yml            # what moved, what to read
  python3 tools/cites.py v0.23.20 v0.24.3 boards/zt706s.yml boards/zt703s.yml --apply    # and write the new numbers

Run it when the lock moves (DESIGN.md, "When OpenOSC publishes a release"), with the accepted release as the old
one. Comment lines of a file are left alone. A cite in a chapter's own sentence is written in other words
("line 24", "lines 36 to 40") and is the section editor's to check.
"""
import difflib, re, subprocess, sys
from pathlib import Path
FW = str(Path(__file__).resolve().parents[1] / "openosc")
CITE = re.compile(r"((?:src|include|scripts|locales|docs)/[\w./-]+\.(?:cpp|hpp|h|c|py|json|md|ini)|platformio\.ini):(\d+(?:\s*(?:-|to)\s*\d+)?(?:,\s*\d+(?:\s*(?:-|to)\s*\d+)?)*)")
def show(tag, path):
    r = subprocess.run(["git", "-C", FW, "show", f"{tag}:{path}"], capture_output=True, text=True)
    return r.stdout.split("\n") if r.returncode == 0 else None
cache = {}
def mapping(path):
    if path not in cache:
        a, b = show(OLD, path), show(NEW, path)
        if a is None or b is None: cache[path] = (None, a, b)
        else:
            m = {}
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                if tag == "equal":
                    for k in range(i2 - i1): m[i1 + k + 1] = j1 + k + 1
            cache[path] = (m, a, b)
    return cache[path]
def remap(path, spec):
    m, a, b = mapping(path)
    if m is None: return None, f"{path}: not in {'the old' if a is None else 'the new'} release"
    out, trouble = [], []
    for part in re.split(r",\s*", spec):
        nums = [int(n) for n in re.findall(r"\d+", part)]
        new = [m.get(n) for n in nums]
        if None in new:
            gone = [n for n, x in zip(nums, new) if x is None]
            trouble.append(f"{path}:{part}: line(s) {gone} changed or went: {a[gone[0]-1].strip()[:90]!r}")
            out.append(part); continue
        if len(nums) == 2 and new[1] - new[0] != nums[1] - nums[0]:
            trouble.append(f"{path}:{part}: the range is {new[0]}-{new[1]} now, another length")
        sep = re.search(r"\s*(-|to)\s*", part)
        out.append(f"{new[0]}{sep.group(0)}{new[1]}" if len(nums) == 2 else str(new[0]))
    return ", ".join(out), trouble
apply = "--apply" in sys.argv
words = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(words) < 3:
    sys.exit(__doc__)
OLD, NEW, files = words[0], words[1], words[2:]
total = moved = same = 0; problems = []
for f in files:
    text = Path(f).read_text(); lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.lstrip().startswith("#"): continue
        def one(match):
            global total, moved, same
            total += 1
            new, trouble = remap(match.group(1), match.group(2))
            if isinstance(trouble, str): problems.append(f"{f}:{i+1}: {trouble}"); return match.group(0)
            for t in trouble: problems.append(f"{f}:{i+1}: {t}")
            if trouble: return match.group(0)
            if new == match.group(2): same += 1; return match.group(0)
            moved += 1
            return f"{match.group(1)}:{new}"
        lines[i] = CITE.sub(one, line)
    if apply: Path(f).write_text("\n".join(lines))
print(f"{total} cites: {same} unchanged, {moved} moved, {len(problems)} to read")
for p in problems[:60]: print("  ", p[:230])
