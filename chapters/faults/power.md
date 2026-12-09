{#! sources: board:inside (cell, measured); src:include/openosc/power/battery.hpp; src:src/ui/components/battery_indicator.cpp; src:src/application/power_policy.cpp; src:src/platform/battery_monitor.cpp; wiki:Mod-Battery-Charger !#}
Without a supply nothing else says anything, so power comes first. The checks below are made with the case closed, except taking the cell out, which is done as {{ ref("opening/cell", "Replace the cell") }} says, with the instrument off and the USB cable out. The good instrument and the unit are explained in {{ ref("faults/order", "Two instruments, and the order of work") }}. Check the good instrument's DC volts first, as {{ ref("opening/live-check", "Check that a reading is right") }} says.

### The unit is dead

The screen is dark, the backlight is off and the power key does nothing.

1. Put a USB cable in the unit, from a charger or a computer, and press the power key. If the unit starts, the way from the USB socket to the supply works, and the cell, its holder or its way to the supply is the suspect. If it does not start, the supply or the processor is the suspect, and {{ ref("faults/alive", "Is the processor running?") }} is the next step.
2. Switch off, take the USB cable out and the cell out. Put the good instrument's DC volts across the cell, the red lead on the button and the black lead on the flat end. Read it.
3. Fit the good instrument's cell in the unit, back in last, and press the power key. If the unit starts, the cell was the fault. If it does not, the cell is not.

The known-good value is the firmware's. It calls a cell low when three averages of two seconds each, in a row, read under {{ constant("battery.low_mv") / 1000 }} V. A cell under that is low: charge it, and replace it if it will not take a charge ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}). We read {{ board.inside.cell.rest_v_seen }} across one cell out of an instrument, seen once. A cell that is swollen, hot or leaking comes out at once: {{ ref("opening/cell-damaged", "A damaged cell") }}.

### The unit starts and then switches itself off

The firmware has two ways to switch the instrument off, and both are slow. The low-battery way: once the cell has read low as above, the screen says {{ says("Low battery: power off in 20 seconds") }} 40 seconds later, and at 60 seconds the instrument switches off, whatever is running. The idle way: {{ ref("settings/device/power/auto-power-off", "Auto power off") }} is Off unless you set it, at the shortest 15 minutes, and it warns with {{ says("Idle power off in 20 seconds") }}. Generator output, a USB host and Remote hold it off. A switch-off within seconds is neither. The supply sags harder than the cell can follow, or a part restarts.

1. Fit the good instrument's cell in the unit, as above, and run the unit. If it now keeps running, the unit's cell sags under load: it is old or weak, and is replaced.
2. If it still switches off, put the unit's cell in the good instrument. If the good instrument keeps running on it, the cell is good and the fault is in the unit's supply or its parts.
3. In either case look at the cell's holder with the cell out: the spring at one end and the round contact at the other should be clean, and the cell should press on both.

The known-good values are the firmware's: {{ constant("battery.low_mv") / 1000 }} V, six seconds, 40 seconds, 60 seconds. For a fault in the unit's supply we have not measured the voltages of the board's rails or how a good board's cell voltage dips when it starts, so this chapter gives no reading for them. {{ ref("opening/live", "Measure on the open board while it runs") }} is the method for taking one.

### The battery figure differs from the cell

1. Measure the cell out of its instrument with the good instrument's DC volts, as above.
2. Fit it, switch on, set the battery figure to volts ({{ menu("Display", "Battery") }}) and wait at least ten seconds. The figure reads {{ says("--V") }} until the first average is done, and follows a filter of about eight seconds.
3. Compare the two figures.

The firmware shows the cell as a figure that moves in steps of 20 mV, in digits of 10 mV, on a scale it calls the factory's, with a correction of up to {{ constant("battery.trim_gain_permille") / 10 }} % of gain and {{ constant("battery.trim_offset_mv") }} mV of offset that you can set ({{ ref("settings/device/power/battery-gain", "Battery gain") }}, {{ ref("settings/device/power/battery-offset", "Battery offset") }}). If the figure differs from the good instrument's reading by less than the correction can make up, set the correction. If it differs by more, the measuring path is at fault. We have not read the figure for the cell we measured: {{ "not measured" if board.inside.measured.gauge_v_for_cell is none else board.inside.measured.gauge_v_for_cell }}.

The bars follow the same figure: two bars from 3520 mV, three from 3660, four from 3810, five from 3960, with a hysteresis of 40 mV, and 100 % from {{ constant("battery.top_mv") }} mV. A cell reads lower under load, so compare in the same state.

### Charging does not show, or never ends

With the USB cable in, the figure reads {{ says("CHG") }}, or the icon shows an empty bar and a plus, while the external-power line is high and the charge-status line is not. When the status line goes high with the cable in, the firmware takes the charge as full. Full is the charger's own line. It is never a voltage, and the percentage is held at 99 % while charging, so the screen cannot tell you when to stop.

1. With both cases closed and neither cell full, plug the good instrument and then the unit into the same charger with the same cable. Each should soon show {{ says("CHG") }}. If one does and the other does not, the difference is in that instrument.
2. Charge until the figure stops reading {{ says("CHG") }}. Take the cable out, take the cell out and measure it with the good instrument's DC volts. We take a figure above {{ board.inside.cell.charger_kind_threshold }} to mean a charger that stops at 4.35 V, and one at or below it a charger that stops at 4.20 V: that line between the two is our own, not a source's ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}).

A reading of {{ says("CHG") }} with no cable is reported: the source records that the external-power line, which it says is "not proven VBUS", can stay high after the cable is pulled. We have not charged a cell to its end on our board with this method.
