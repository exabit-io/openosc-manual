{#! sources: board:inside (cell, measured); src:include/openosc/power/battery.hpp; src:src/ui/components/battery_indicator.cpp; src:src/application/power_policy.cpp; src:src/platform/battery_monitor.cpp; wiki:Mod-Battery-Charger !#}
Charging does not show, or never ends. The good instrument and the unit are explained in {{ ref("faults/order", "Two instruments, and the order of work") }}.

With the USB cable in, the figure reads {{ says("CHG") }}, or the icon shows an empty bar and a plus, while the external-power line is high and the charge-status line is not. When the status line goes high with the cable in, the firmware takes the charge as full. Full is the charger's own line. It is never a voltage, and the percentage is held at 99 % while charging, so the screen cannot tell you when to stop.

1. With both cases closed and neither cell full, plug the good instrument and then the unit into the same charger with the same cable. Each should soon show {{ says("CHG") }}. If one does and the other does not, the difference is in that instrument.
2. Charge until the figure stops reading {{ says("CHG") }}. Take the cable out, take the cell out and measure it with the good instrument's DC volts. We take a figure above {{ board.inside.cell.charger_kind_threshold }} to mean a charger that stops at 4.35 V, and one at or below it a charger that stops at 4.20 V: that line between the two is our own, not a source's ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}).

A reading of {{ says("CHG") }} with no cable is reported: the source records that the external-power line, which it says is "not proven VBUS", can stay high after the cable is pulled. We have not charged a cell to its end on our board with this method.
