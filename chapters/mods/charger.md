{#! sources: wiki:Mod-Battery-Charger (the project's page, which calls itself work in progress); wiki:Hardware-Mods; board:inside (charger: marking 4086B, where, photograph 4031; ZT-706S only); src:include/openosc/power/battery.hpp:30-31 (FullMv 4200, TopMv 4120); web:Micro One (Nanjing Micro One Electronics), the list of its Li-ion charger parts, https://www.microne.com.cn/en/li-ion-battery-charger, read 2026-12-09 by editor-4 (ME4086A at 4.2 V; no ME4086B); web:Micro One (Microne), "ME4086, 24V Input Voltage Switch Mode Battery Charger", version V03, a distributor's copy at onwaytech.com reached through the wiki's link, read 2026-12-10 by senior-b (page 2: the typical circuit for ME4086A/B; page 3: ME4086BSPG at 4.35 V; page 4: the pin assignment; page 6: the charge voltage ranges; page 12: the states of CHRG) !#}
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
size code printed on it. A cell specified for 4.20 V must not be charged past 4.20 V. The project's page says that the change
applies to boards with a charger set to 4.35 V, and that a cell specified for 4.20 V needs a charger whose regulation voltage matches it. The
regulation voltage is the voltage at which the charger stops pushing charge into the cell.

The instrument's own battery display agrees with 4.20 V. The firmware counts 4.20 V as full (`battery.hpp:30`, FullMv 4200),
and it shows 100 % from 4120 mV, which its source describes as a full cell a few minutes off the charger, under load
(`battery.hpp:31`, TopMv). So a charger that stops
at 4.35 V charges the cell past the voltage the display counts as full.

### The two versions of the charger part

The project's page names two single-cell charger parts of one maker, Micro One: the ME4086BSPG (ME4086B), with a charge
voltage of 4.35 V, and the ME4086ASPG (ME4086A), with 4.20 V. It lists both in the same package, ESOP-8: eight leads and a metal pad under the body, the exposed pad, that is soldered to the board to carry heat away. It
names the maker's data sheet for the pins. The 4.20 V part is the one the page proposes in place of the 4.35 V part. The maker's own list of its charger parts, as we read it on 9 December 2026, names the ME4086A at 4.2 V and no ME4086B. The maker's sheet that the page's own link reaches (Micro One, "ME4086", version V03, a distributor's copy, read on 10 December 2026) lists both: ME4086ASPG at 4.2 V and ME4086BSPG at 4.35 V, one cell, ESOP-8 (page 3), with charge voltages of 4.158 V to 4.242 V and 4.307 V to 4.393 V (page 6). Which part is fitted, and what it charges to, is settled on the board and not by either.

{% if board.inside is defined %}
{{ photo("part-charger", "A photograph of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", battery side, near the cell: the part printed 4086B and 2503, with eight leads, four on each long side. Beside it are a coil printed 4R7 and parts printed SS34, A5SHB, A2SHB and S4.") }}

On our board a part marked 4086B sits to the left of the cell, above the part marked 4R7. We read only that marking. The project's page names a part, ME4086B, that charges to 4.35 V, and the sheet names it too (pages 3 and 6), though the maker's own list of its charger parts has none. The marking 4086B fits the B version in the sheet's selection guide (page 3), and we have not confirmed that our part is that one. The page says that the fitted part is to be confirmed on the board, and that is still the case. How a reader finds out what their board charges to is in {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}.
{% else %}
The page says that the fitted part is to be confirmed on the board. This chapter does not give the charger's place on a ZT-703S,
because we have not opened one.
{% endif +%}

### What the change is, as the project gives it

- The part is replaced by one that stops at 4.20 V, in the same package. The page asks that the package and the pinout be
  confirmed on the board; it does not say that the new part has the same pinout as the old one. The sheet shows one pin assignment for both versions (page 4) and one typical circuit for both
  (page 2).{% if board.inside is defined %} What our board joins to each pin has not been traced.{% endif +%}
- The firmware needs no change: the battery display already counts 4.20 V as full.
- Before the instrument is used normally, the charge voltage and the charge current are checked against the limits in the
  cell's own data sheet. We give no check of the current: the sheet sets it by an outside resistor, as 100 mV divided by its
  value (page 4){% if board.inside is defined %}, and we have not found ours{% endif %}.

The page says of the rework: "Board-specific rework and validation steps are still pending." We have no steps for any board
that the page would give us, so this chapter gives no steps made for one board. What is known is the part's package, and that its pinout has to be
confirmed on the board before any part is changed.

How such work is done on any board, its hazards and the check afterwards are in {{ ref("mods/charger-work", "Change the charger part, and check it") }}.
