# Writing the manual as a team

How the first full draft of both manuals was written by a team of AI agents in December 2026, kept
so that the next large round (a new firmware release, a new board, the ZT703S pass) can run the same
way. Read [AUTHORING.md](AUTHORING.md) first: everything there applies to every writer. This file
adds what a team needs on top: who does what, how work moves, and the rulings and style decisions
that came out of the first round.

## Roles

| Role | Does | Does not |
| --- | --- | --- |
| Project lead | Owns the pipeline (`tools/`, `boards/*.yml`, `patches/`), decides questions of fact and safety the sources leave open, reviews each finished part, pushes it and opens the pull request | Write sections |
| Lead editor | Splits the work list, writes the rulings, integrates approved chapters, is the only one who edits `manual.yml` `open:` lines and `shots.yml` across chapters, runs the full builds, commits | Push or open pull requests |
| Senior editors | Write the hardest and the safety chapters, review other writers line by line | Commit |
| Editors | Write most sections, fix what review finds | Commit |

A person merges every pull request.

## Workspaces

Each writer works in their own git worktree with its own copy of the firmware checkout and its own
`build/`, so parallel builds never collide:

```sh
git worktree add -b write/<writer> .worktrees/<writer> <draft branch>
cp -a openosc .worktrees/<writer>/openosc && cp -a build .worktrees/<writer>/build
```

Writers never commit, push, stash or touch another worktree. Each builds HTML only, pinned to its own
CPU cores, and runs the section check on both boards:

```sh
taskset -c <cores> python3 tools/build.py --board zt706s --formats html
taskset -c <cores> python3 tools/build.py --board zt703s --formats html
python3 tools/check.py <files> && python3 tools/check.py --board zt703s <files>
```

## How a chapter moves

1. **Write.** One chapter at a time, every file starting with its sources line. Then the writer
   sends a DONE message to its reviewer and the lead editor with: files, `check.py` result on both
   boards, shots added, screens it could not picture, screen text not in the catalogue (with the shot
   that shows it), `open:` lines added, terms explained in boxes, and anything it could not verify.
2. **Review.** A different writer checks every statement against the file's sources line, the
   firmware source and the screenshots, and sends numbered fixes: file, the wrong text, the source
   that contradicts it (file:line), the fix. The writer verifies each fix at the cited line before
   applying it, and pushes back with evidence when it disagrees.
3. **Approve.** The reviewer sends the lead editor `APPROVED <writer> <chapter>`.
4. **Integrate.** The lead editor copies the chapter into the draft tree, merges only that chapter's
   block of `manual.yml` and only the shots its files use, runs `check.py` and both HTML builds, and
   commits one commit per chapter: `Write <chapter id>`.
5. **Part review.** When every chapter of a part is on the draft, the project lead reviews the part
   and opens its pull request.

Review was the bottleneck, not writing. Move writing away from whoever reviews most, and let the
lead editor take reviews (or delegate a source check) when a senior's queue is long.

## Questions the sources do not settle

Nobody resolves these by judgment. The writer stops, writes around the gap, and sends the lead editor
the exact wording and where each version appears (page, file:line). Questions of fact or safety go on
to the project lead, who decides; the decision is written down as a ruling and applies to every file.

## Standing rulings

- **The marking beside a jack is its limit.** A measuring range is not a rating. Never print a "use up
  to" figure higher than the marking, and never pick between the manufacturer's own conflicting
  figures: print the marking and tell the reader to obey the marking on their own instrument. Only
  `safety/limits` prints the input limits; every other section links to it.
- Safety text keeps the source's words. Where a source is quoted for a caution, quote it exactly.
- A caution shown on more boards than its source covers is never the unsafe direction; a figure
  borrowed from the other model's manual is never allowed.
- The manufacturer's manual describes the factory firmware: use it for hardware facts, limits and
  safety, never for what OpenOSC shows on screen.
- When the wiki and the firmware source disagree, the source wins. The firmware's probe ratio starts
  at 1:1.
- A statement of general knowledge that a beginner needs (the IEC 61010 measurement categories, an RC
  cutoff formula) may be used when the project lead or lead editor approves it, named in the sources
  line as "stated generally".
- Concept diagrams are welcome where a brief asks for one picture of an idea: schematic, in
  `assets/`, with no invented screen detail.
- Two shot ids may not show the same picture: before adding a shot, look for an existing one.

## Style sheet

- "Division", never "square", for the grid unit: "volts per division", "time per division" (V/div and
  time/div in tables and screen text). Never "time base" in prose.
- The generator jack is the "signal generator output port".
- "Probe ratio" for the setting (1:1, 10:1 …); "X1"/"X10" for the switch on the probe.
- "Zoom & Pan" is the feature's name; verbs stay lower-case.
- "Panel" for what MENU or ANALYZE opens; "menu" for Settings and its pages.
- "The instrument" in prose; "the meter" only for the multimeter function; never "the device".
- "The manufacturer's manual", never a bare "the manual".
- British spelling in prose, except "analog", which follows the firmware.
- No text about the manual's own sources ("the sources do not say"): write what the manufacturer or
  OpenOSC says, or leave the fact out and record the gap in `open:`.
- The first mention on a page of a feature taught elsewhere links to it with `ref()`.
- Settings rows give the row's own facts and link to the chapter that teaches the task.
- Every procedure can be followed on its own: repeating "black lead in COM, red lead in V" as a step
  is right.
- Durations in words in prose ("about two seconds"), as symbols in tables ("2 s").
- Explain a term once, in a box, where it first appears in reading order; within a part, later
  mentions link to it. The glossary links each term to that box.
