{#! sources: wiki:Mod-Battery-Charger (the project's page, which calls itself work in progress); wiki:Hardware-Mods; board:inside (charger: marking 4086B, where, photograph 4031; ZT-706S only); src:include/openosc/power/battery.hpp:30-31 (FullMv 4200, TopMv 4120); web:Micro One (Nanjing Micro One Electronics), the list of its Li-ion charger parts, https://www.microne.com.cn/en/li-ion-battery-charger, read 2026-12-09 by editor-4 (ME4086A at 4.2 V; no ME4086B) !#}
We have not made this change on any instrument, and we have not measured a charger on any board. What follows is the
project's own page on the change, in our words, and what the page leaves open.

{% if board.inside is defined %}
The place of the charger on the {{ board.label }} we opened is given below.
{% else %}
We have not opened a {{ board.label }}, and the project's page does not say on which boards the change was tried. So this
section gives what the page says, and no step on the board of a {{ board.label }}.
{% endif +%}

### Why the change is made

A lithium cell has a highest voltage it is specified for. The cell in the instrument is a lithium cell of the 18650 size, the
size code printed on it. A cell specified for 4.20 V must not be charged past 4.20 V. The project's page says that the charger
on some boards is set to 4.35 V, and that a cell specified for 4.20 V needs a charger whose regulation voltage matches it. The
regulation voltage is the voltage at which the charger stops pushing charge into the cell.

The instrument's own battery display agrees with 4.20 V. The firmware counts 4.20 V as full (`battery.hpp:30`, FullMv 4200),
and it shows 100 % from 4120 mV, which its source describes as a full cell a few minutes off the charger, under load
(`battery.hpp:31`, TopMv). So a charger that stops
at 4.35 V charges the cell past the voltage the display counts as full.

### The two versions of the charger part

The project's page names two single-cell charger parts of one maker, Micro One: the ME4086BSPG (ME4086B), with a charge
voltage of 4.35 V, and the ME4086ASPG (ME4086A), with 4.20 V. It lists both in the same package, ESOP-8: eight leads and a metal pad under the body, the exposed pad, that is soldered to the board to carry heat away. It
names the maker's data sheet for the pins. The 4.20 V part is the one the page proposes in place of the 4.35 V part. The maker's own list of its charger parts, as we read it on 9 December 2026, names the ME4086A at 4.2 V and no ME4086B: which part is fitted, and what it charges to, is settled on the board and not by the list.

{% if board.inside is defined %}
{{ photo("part-charger", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", battery side, near the cell: the part printed 4086B and 2503, with eight leads, four on each long side. Beside it are a coil printed 4R7 and parts printed SS34, A5SHB, A2SHB and S4.") }}

On our board the charger is the part marked 4086B. It sits to the left of the cell, above the part marked 4R7. We read only the
marking. The marking does not tell us which of the two versions it is, or whether it is either of them. The page says that the
fitted part is to be confirmed on the board, and that is still the case. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says how a reader finds out what their board
charges to.
{% else %}
The page says that the fitted part is to be confirmed on the board. This chapter does not give the charger's place on a ZT-703S,
because we have not opened one.
{% endif +%}

### What the change is, as the project gives it

- The part is replaced by one that stops at 4.20 V, in the same package. The page asks that the package and the pinout be
  confirmed on the board; it does not say that the new part has the same pinout as the old one.
- The firmware needs no change: the battery display already counts 4.20 V as full.
- Before the instrument is used normally, the charge voltage and the charge current are checked against the limits in the
  cell's own data sheet.

The page says of the rework: "Board-specific rework and validation steps are still pending." We have no steps for any board
that the page would give us, so this chapter gives none. What is known is the part's package, and that its pinout has to be
confirmed on the board before any part is changed.

### Hazards, and how the work is done

- **The cell comes out first.** A soldering iron held near a lithium cell can heat it, and a solder bridge between two pins of a
  small package can short the cell's supply to ground. Take the cell out before the iron is switched on, and put it where nothing
  metal can reach it.{% if board.inside is defined %} The steps for the cell are in {{ ref("opening/cell", "Replace the cell") }}.{% endif +%}
- **Check the pinout before the iron is used.** The page says to confirm the fitted part, the package and the pinout on the board.
  Do that with the cell out and the board on the bench. The package is small enough that a wrong pin is easy to make.
- **The exposed pad.** This is general practice for such a package, not a step from the project's page. The pad under the
  body is soldered too, and a soldering iron cannot reach it, so the part comes off with hot air, or with the board heated
  from below, and the new one goes on the same way. Hot air also loosens the small parts around the charger and softens
  plastic: keep the air on the part, and keep the cell, its holder and the case far away.
- **The old part is disposed of as electronic waste,** not put in household waste.

### Check afterwards

The page asks for one check: the charge voltage and current against the limits in the cell's own data sheet. The charge
voltage can be checked with a second meter and nothing else. Put the cell back, close the case, and charge with the USB
cable until the battery display stops showing {{ says("CHG") }}: that is the charger's own word that the charge has
ended. Take the cable out, {% if board.inside is defined %}open the case, take the cell out{% else %}take the battery out as the
manufacturer's manual describes{% endif %} and read it at once on the second meter's DC volts. A cell from a charger that
stops at 4.20 V reads a little under 4.20 V, and one from a charger that stops at 4.35 V reads clearly more than 4.20 V.
{% if board.inside is defined %}We take a reading above {{ board.inside.cell.charger_kind_threshold }} to mean the higher kind:
that is our own dividing line between the two charge voltages, not a figure from a source.{% endif %} We have not made
this reading after a change, so we give no reading of ours to compare.{% if board.inside is defined %} The same reading, step by step, is in
{{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}.{% endif %} Check the second meter first on a
source whose value you know, such as a new 1.5 V cell, which reads a little above 1.5 V, so that a wrong reading is not
taken for a wrong charger.

We have not fitted a charger of either version.
