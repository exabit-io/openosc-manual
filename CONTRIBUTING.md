# Contributing to the OpenOSC user manuals

Thank you for helping. These manuals are independent of ZOYI and of the OpenOSC project; a problem with the
firmware itself belongs at [OpenOSC](https://github.com/bve/OpenOSC).

## The most useful contribution is a report

Open an [issue](https://github.com/exabit-io/openosc-manual/issues) and name the edition (it is on the cover
and on page 2) and the page. Especially welcome:

- **A step that did not match your instrument.** Say what the screen showed, and which firmware it runs
  (Settings, Device, About).
- **Something the manual marks as not seen on an instrument, and you have seen.** A screenshot that the
  instrument saved itself (hold HOLD for a second) is the best evidence.
- **A wrong number, a wrong key, a sentence that left you stuck.**

## Before you open a pull request

- Read [AUTHORING.md](AUTHORING.md). In short: every number comes from data (`boards/*.yml`, the firmware,
  `tools/circuits.py`), never from memory; every text of the screen is written through `says()`; what was seen
  once is written as seen once; the manual never says that something is safe.
- Nothing of a manufacturer's goes into this repository: no manual, no picture, no scan. Cite it by page.
- One change per pull request, and say how you checked it.

## Contribution licensing

The manuals are published under the GNU General Public License, version 3 only (GPL-3.0-only, [LICENSE](LICENSE)), with the
notice on page 2 of every edition.

Exabit, Inc. publishes the manuals and wants to stay free to publish them in other forms, a printed book for
example, and on other terms later, without having to find and ask everyone who once sent an improvement. So a
contribution is accepted on these terms:

1. You keep the copyright in your contribution.
2. You grant Exabit, Inc. and its affiliates a perpetual, worldwide, non-exclusive, royalty-free, irrevocable
   licence to use, copy, change, publish and distribute your contribution, in any form and any medium, and to
   license it to others on any terms.
3. You confirm that the contribution is your own work, or that you have the right to submit it on these
   terms, and you name any part of it that comes from someone else.
4. Your contribution is published as part of the manuals, under the manuals' licence, like the rest of them.

Tick the box in the pull request's description. A pull request without it cannot be merged. Wording that you
suggest in an issue is accepted on the same terms.
