{#! sources: wiki:Mod-Battery-Charger (the project's page, which calls itself work in progress); wiki:Hardware-Mods; board:inside (charger: marking 4086B, where, photograph 4031; ZT-706S only); src:include/openosc/power/battery.hpp:30-31 (FullMv 4200, TopMv 4120); web:Micro One (Nanjing Micro One Electronics), the list of its Li-ion charger parts, https://www.microne.com.cn/en/li-ion-battery-charger, read 2026-12-09 by editor-4 (ME4086A at 4.2 V; no ME4086B); web:Micro One (Microne), "ME4086, 24V Input Voltage Switch Mode Battery Charger", version V03, a distributor's copy at onwaytech.com reached through the wiki's link, read 2026-12-10 by senior-b (page 2: the typical circuit for ME4086A/B; page 4: the pin assignment and the charge current; page 6: the charge voltage ranges); zoyi:battery charging (ZT-706S and ZT-703S manuals, page 29, PDF p33) !#}
{% if board.inside is defined %}This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.{% else %}This is work on the board, for a change you have decided to make. Work on a board out of curiosity can upset the instrument's calibration, and a slip can add a fault that was not there.{% endif +%}

This is the work of {{ ref("mods/charger", "A charger that stops at 4.2 V") }}: the change itself and the check afterwards. We have not made it on any instrument.

### Hazards, and how the work is done

- **The cell comes out first.** A soldering iron held near a lithium cell can heat it, and a solder bridge between two pins of a
  small package can short the cell's supply to ground. Take the cell out before the iron is switched on, and put it where nothing
  metal can reach it.{% if board.inside is defined %} The steps for the cell are in {{ ref("opening/cell", "Replace the cell") }}.{% endif +%}
- **The USB cable is out, and stays out.** A cable to a computer's USB port charges the cell too (the manufacturer's manual,
  page 29), so it feeds the charger part as well. Take it out before the iron or the hot air is on the board, and keep it out
  until the work is done and the case is closed.
- **Have the lead table before the iron is used.** The page says to confirm the fitted part, the package and the pinout on the board. The maker's sheet for the part (Micro One, "ME4086", version V03, a distributor's copy reached through the wiki's link, read on 10 December 2026) gives one pin assignment for both versions (page 4) and one typical circuit for both (page 2); we do not print them.{% if board.inside is defined %} What our board joins to each pin has not been traced.{% endif +%}
  Before you start, have that sheet, with its pin table and package drawing, and the cell's own data sheet. Do the checks with the cell out and the board on the bench. The package is small enough that a wrong pin is easy to make. This book gives no method yet for matching the old part's pins to the new part's, and we have not tried one, so start the work only with the pin table in hand.
- **The exposed pad.** This is general practice for such a package, not a step from the project's page. The pad under the
  body is soldered too, and a soldering iron cannot reach it, so the part comes off with hot air, or with the board heated
  from below, and the new one goes on the same way. Hot air also loosens the small parts around the charger and softens
  plastic: keep the air on the part, and keep the cell, its holder and the case far away.
- **The old part is disposed of as electronic waste,** not put in household waste.

### Check afterwards

The page asks for one check: the charge voltage and current against the limits in the cell's own data sheet. The charge
voltage can be checked with a second meter and nothing else. We give no check of the current: {{ ref("mods/charger", "A charger that stops at 4.2 V") }} says why. Put the cell back, close the case, and charge with the USB
cable until the indicator no longer shows charging. In Volts or Percent the text {{ says("CHG") }} goes; with the icon, the plus sign goes and the bars come back. The firmware reads the charger's own status line, and the indicator stops showing charging when that line goes high. Take the cable out, {% if board.inside is defined %}open the case, take the cell out{% else %}take the battery out as the
manufacturer's manual describes{% endif %} and read it at once on the second meter's DC volts. A cell from a charger that
stops at 4.20 V reads a little under 4.20 V, and one from a charger that stops at 4.35 V reads clearly more than 4.20 V.
{% if board.inside is defined %}We take a reading above {{ board.inside.cell.charger_kind_threshold }} to mean the higher kind:
that is our own dividing line between the two charge voltages, not a figure from a source; it lies between the two ranges on page 6 of the maker's sheet. A reading at or below it does not show the lower kind: the charge may have ended early, or the cell may have rested.{% endif %} We have not made
this reading after a change, so we give no reading of ours to compare.{% if board.inside is defined %} The same reading, step by step, is in
{{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}.{% endif %} Check the second meter first on a
source whose value you know, such as a new alkaline 1.5 V cell, which reads a little above 1.5 V, so that a wrong reading is not
taken for a wrong charger.

We have not fitted a charger of either version.
