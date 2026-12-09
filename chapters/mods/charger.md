{#! sources: wiki:Mod-Battery-Charger (the project's page, which calls itself work in progress); wiki:Hardware-Mods; board:inside (charger: marking 4086B, where, photograph 4031; ZT-706S only); src:include/openosc/power/battery.hpp:30-31 (FullMv 4200, TopMv 4120) !#}
{#! open: photograph 4031, the battery side with the part marked 4086B and the part marked 4R7 beside it, for the place of the charger on our board (lead editor, R27). !#}
We have not made this change on any instrument, and we have not measured a charger on any board. What follows is the
project's own page on the change, in our words, and what the page leaves open.

{% if board.inside is defined %}
Our board is the ZT-706S. The place of the charger on it is given below.
{% else %}
We have not opened a ZT-703S. The project's page does not say which boards the change was tested on, and this chapter does not
say so either. Where a step depends on our own board, it is left out.
{% endif +%}

## Why the change is made

A lithium cell has a highest voltage it is specified for. The cell in the instrument is a lithium cell of the 18650 size, the
size code printed on it. A cell specified for 4.20 V must not be charged past 4.20 V. The project's page says that the charger
on some boards is set to 4.35 V, and that a cell specified for 4.20 V needs a charger whose regulation voltage matches it. The
regulation voltage is the voltage at which the charger stops pushing charge into the cell.

The instrument's own battery display agrees with 4.20 V. The firmware counts 4.20 V as full (`battery.hpp:30`, FullMv 4200),
and it counts a cell that has just come off the charger as 100 % at 4120 mV (`battery.hpp:31`, TopMv). So a charger that stops
at 4.35 V puts more into the cell than the display's own full mark.

## The two versions of the charger part

The project's page names two single-cell charger parts, one with a charge voltage of 4.35 V and one with 4.20 V. The page lists
both in the same package, an exposed-pad package with eight leads called ESOP-8. The page gives the part numbers and links the
maker's data sheet, which lists the pins. We give the specification here and not the numbers: what matters for the job is the
charge voltage and the package.

{% if board.inside is defined %}
On our board the charger is the part marked 4086B. It sits to the left of the cell, above the part marked 4R7. We read only the
marking. The marking does not tell us which of the two versions it is, or whether it is either of them. The page says that the
fitted part is to be confirmed on the board, and that is still the case. How a reader finds out what their board charges to is in
{{ ref("opening/cell-choice", "What our charger part is") }}.
{% else %}
The page says that the fitted part is to be confirmed on the board. This chapter does not give the charger's place on a ZT-703S,
because we have not opened one.
{% endif +%}

## What the change is, as the project gives it

- The part is replaced by one that stops at 4.20 V, in the same package. The page asks that the package and the pinout be
  confirmed on the board; it does not say that the new part has the same pinout as the old one.
- The firmware needs no change: the battery display already counts 4.20 V as full.
- Before the instrument is used normally, the charge voltage and the charge current are checked against the limits in the
  cell's own data sheet.

The page says of the rework: "Board-specific rework and validation steps are still pending." We have no steps for any board
that the page would give us, so this chapter gives none. What is known is the part's package, and that its pinout has to be
confirmed on the board before any part is changed.

## Hazards, and how the work is done

- **The cell comes out first.** A soldering iron held near a lithium cell can heat it, and a solder bridge between two pins of a
  small package can short the cell's supply to ground. Take the cell out before the iron is switched on, and put it where nothing
  metal can reach it.{% if board.inside is defined %} The steps for the cell are in {{ ref("opening/cell", "Replace the cell") }}.{% endif +%}
- **Check the pinout before the iron is used.** The page says to confirm the fitted part, the package and the pinout on the board.
  Do that with the cell out and the board on the bench. The package is small enough that a wrong pin is easy to make.
- **The old part is disposed of as electronic waste,** not put in household waste.

## Check afterwards

The page's only check is the cell datasheet's limits: charge voltage and charge current. We have not measured the charger's output
on any board, so this chapter does not give a voltage that you should see. Read the cell's data sheet, and treat its highest
charge voltage and its maximum current as the limits.

We have not fitted a charger of either version, and the reading after a change is not known to us.
