{#! sources: docs/DMM_CURRENT_LOOP.md; src:src/measurement/dmm/current_loop.cpp; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; docs/SCPI_DESKTOP.md (SYST:DMM:CONT rows); docs/DMM_SESSION_LOGGING.md; notes-0.23.30 !#}
{#! open: The percentages and tags below are from the firmware's documentation and its source. We have not connected the instrument to a transmitter, so we have not read a loop on an instrument. !#}
In factories, heating plants and water works, a sensor often sends its reading down a pair of wires as a current: 4 mA for
the bottom of its range, 20 mA for the top. The multimeter can turn that current back into what it stands for: a
percentage, or a value in units you choose, such as °C or bar.

::: {.callout .jargon}
A **transmitter** is a sensor with the electronics that make this current. The **loop** is the circuit it flows round: a
supply, the transmitter and the **controller** that reads it. The current is the same everywhere in the loop, so a long cable
does not change the reading. The **span** is the range of readings between 4 mA and 20 mA.
:::

**When you would use it.** Use it to check a transmitter, or the signal that reaches a controller. A reading of 12 mA
on the default span shows as 50 %.

**You need:** the {{ board.label }}, the test leads, and a loop that carries current, which you open to put the meter in
it. Follow {{ ref("dmm-functions/current", "Current") }}: the meter goes in series, and the rules of the current jacks
apply.

::: {.callout .safety}
**Opening a loop stops its signal.** The controller then sees a fault, and what it controls, a valve, a pump or a burner, may
move or shut down. Open only a loop that is yours to open, and tell whoever runs the plant first. If you do not know what
supplies the loop, and that the supply is separated from mains, do not connect.
:::

### How to measure

1. Plug the black lead into **COM** and the red lead into the **mA** jack.
2. Press {{ key("F3") }} for the current group. While a current function shows, {{ key("F4") }} steps through the milliamp
   functions: press it for mA DC, again for mA AC, and a third time for the 4-20 mA loop. The loop is offered while the row
   F4 4-20 mA is on, as it is on a new installation ({{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}). Check that
   the hint at the top now reads {{ says("COM+mA") }}.
3. Open the loop's settings, described below, and check the span and the unit.
4. Put the meter in series with the loop, and read the screen.
5. When you finish, lift both leads, and move the red lead back to the **V** jack, as in {{ ref("dmm-functions/current", "Return the red lead to V") }}.

### The screen

{{ shot("dmm-current-loop", "The 4-20 mA loop at 12.000 mA: 12.000 mA in the large digits and 50.0% below, with the 4-20 mA sign on the function row.") }}

These pictures are drawn by the firmware's own screen test. MIN, MAX and AVG read the same in all of them and do not belong
to the reading shown.

At 12.000 mA the default view shows **12.000 mA** in the large digits and **50.0%** below them. Choose **Large digits**,
below, to show the scaled value in the large digits instead, for example 122.0 °F with the 32 to 212 °F preset. REL shows
the difference in current, and hides the mapped value until you leave REL.

{{ shot("dmm-current-loop-scaled", "The same loop with Large digits set to Scaled: 122.0 °F in the large digits, and 12.000 mA with 50.0% below.") }}

The screen shows a tag when the current is outside the normal span:

| Tag | Default 4–20 mA span | With NAMUR NE43 on |
| --- | --- | --- |
| {{ says("OPEN") }} | The current is below 1 mA | The same |
| {{ says("LOW") }} | From 1 mA up to, but not including, 4 mA | Above 3.6 mA and below 4 mA |
| {{ says("HIGH") }} | Above 20 mA | Above 20 mA and below 21 mA |
| {{ says("FAULT LO") }} | Not shown | From 1 mA up to 3.6 mA |
| {{ says("FAULT HI") }} | Not shown | 21 mA and above |
| {{ says("OL") }} | The hardware overload | The same |

The tags describe the current the meter measures. They do not say what caused it. At {{ says("OPEN") }} the percentage and
the scaled value are not shown, but the current still is. On the linear scale, 3.5 mA gives −3.1 % and 21 mA gives 106.3 %.

{{ shot("dmm-current-loop-namur", "The loop reading 21.500 mA with NAMUR NE43 on: FAULT HI shows under the reading at 109.4%.") }}

### The settings

Open {{ menu("Measurement", "4-20 mA loop") }}, a row further down the Measurement list, past {{ says("More ↓") }} at the foot of a page. On the 0-20 mA input the page is titled 0-20 mA loop. The changes save themselves.

{{ shot("dmm-current-loop-panel", "The 4-20 mA LOOP page, page 1 of 3: Preset Custom, the 4 mA value, the 20 mA value and Unit Auto, with More at the foot.") }}

- **Preset** sets the 4 mA value, the 20 mA value, the unit and the resolution in one step. The choices are
  {{ choices("panel/meter/current-loop/preset") }}. The row shows Custom when no preset matches your settings.
- **4 mA value** (or **0 mA value** on the 0-20 mA input) is the value at the bottom of the span. **20 mA value** is the
  value at the top. A 4 mA value above the 20 mA value gives an inverse loop.
- **Unit** is the unit after the value: {{ choices("panel/meter/current-loop/current-loop-unit") }}. Auto shows % for 0 to
  100, and no unit otherwise.
- **Resolution** is {{ choices("panel/meter/current-loop/current-loop-resolution") }}: one decimal, or whole units for wide spans.
- **Input span** is {{ choices("panel/meter/current-loop/current-loop-input") }}: the current at the bottom of the span.
- **Transfer** is {{ choices("panel/meter/current-loop/current-loop-transfer") }}. Use square root for a linear
  differential-pressure signal: at 8 mA on a 4–20 mA input it gives 50 %.
- **NAMUR NE43** turns on the {{ says("FAULT LO") }} and {{ says("FAULT HI") }} tags. NAMUR NE43 is a recommendation of the
  process industry: a transmitter that finds a fault in itself says so with a current well outside the span. Turn the row
  on when the transmitter's data sheet says it signals its faults that way. It applies to the 4-20 mA span only.
- **Large digits** chooses {{ choices("panel/meter/current-loop/current-loop-readout") }} for the large digits.
- **Reset to 0-100%** restores the default linear 4–20 mA scale, with 0 to 100 % and NAMUR off, and mA in the large digits.

Min, max and average follow the current,
and the bar graph and the analog dial cover 0 to 100 % of the span.

### The CSV columns

A per-packet CSV file, described in {{ ref("dmm-tools/logging", "Logging to a file") }}, ends with four columns that are filled
while the 4-20 mA mode shows: `loop_percent`, the percentage after the transfer; `loop_value`, the mapped value at the resolution set; `loop_unit`,
the unit; and `loop_state`, one of `in_span`, `low`, `high`, `open`, `fault_low`, `fault_high` or `overload`. With the loop open, only
`loop_state` is filled. In every other function the four columns are empty. The same settings can be read and written over the remote commands: they are the
commands that begin `SYST:DMM:CONT` in {{ ref("computer/remote-commands", "The commands, and the programs that use them") }}.

### What can go wrong

- **The reading is {{ says("OPEN") }} and no percentage shows.** The loop is open, or the current is below 1 mA. Check the
  connections and the loop's own supply. The meter cannot say which.
- **The percentage is wrong.** Check the 4 mA value, the 20 mA value and the transfer. A square-root transfer gives a
  different percentage from a linear one at the same current.
- **The mA jack is not selected.** The loop is measured on the mA jack. Check the hint, which must read {{ says("COM+mA") }}.
