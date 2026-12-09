{#! sources: wiki:Multimeter; src:src/application/instruments/meter_log.cpp; src:src/data/recorders.cpp; src:include/openosc/data/csv.hpp; src:src/application/instruments/meter_keys.cpp; src:src/measurement/dmm/serial_output.cpp; src:include/openosc/board/zt703s.hpp; zoyi:measurement (ZT-703S manual, PDF p32); docs/DMM_SESSION_LOGGING.md !#}
**Logging** writes the multimeter's readings to a file on the instrument's storage, so you can analyse them later on a
computer. **CSV logging** writes every reading the meter sends. The **session log** records a timed run. Both write
plain text that a spreadsheet can open.

**You need:** the {{ board.label }}, the test leads, and the thing to record, such as a battery with a load on it. To
copy the files off later, see {{ ref("files", "Screenshots and saved data") }}.

### CSV logging: every reading

Press {{ key("MENU") }} briefly to open the Measurement panel, and go down to {{ menu("Measurement", "CSV logging") }}, on the fourth
page (More ↓ at the foot of a page means more rows below). Press {{ key("MENU") }} briefly or {{ key("→") }} to turn it on. While it runs, the status word at the top of the screen ends with **REC**, for example
{{ says("LIVE") }} followed by REC.

The meter writes one line for each reading, about three a second. The first line names the columns:

```{.wide}
timestamp_us,sequence,status,quantity,value_si,unit,display,packet_hold,user_hold,peer_relative
```

The file is named **DMM** with a number, and it is kept in the **LOGS** folder, `/openosc/LOGS`. A log stops when you turn
the row off, or when the file reaches its size limit of 1 MiB. Each time you turn it on, it starts a new file.

{% if board.id == "zt703s" %}
### Send readings to a computer

The ZT-703S can send each reading out of its serial port to a program on a computer. Nothing is written on the instrument.

1. Press {{ key("MENU") }} briefly to open the Measurement panel.
2. Go down to {{ menu("Measurement", "Serial 115200") }}, the {{ row_number("panel/meter/measurement/meter-serial") }} row, after {{ says(row_after("panel/meter/measurement/meter-serial")) }}, and press {{ key("MENU") }} briefly to switch it on.
3. Connect the signal generator output port to the computer, and set the program to 115200 baud. The manufacturer does not
   describe the wiring, so this manual does not name a cable or an adapter.

The port is the one the signal generator uses, so the row refuses to start while the generator output is on. The screen says
{{ says("Serial output busy; turn GEN off") }}. Turn the generator output off, then switch the row on again. The port only
sends. The instrument sends the reading each
time a new one arrives, and no more often than about three times a second.

::: {.callout .safety}
The manufacturer's manual says (page 28):

"As the ground of the serial port output end is the same as the ground of the oscilloscope probe, do not use the probe to
measure circuit waveforms synchronously when connecting the upper computer to the serial port, as there is a risk of damaging
the equipment."

In that sentence, "upper computer" means the computer.

Do not apply any external voltage to the signal generator output port.

Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} for what a computer's ground does to the
measurement inputs.
:::
{% endif %}

### The session log: a timed run

The session log is the **Session log** row of the Measurement list. To reach it, press {{ key("MENU") }} briefly to open the list,
and go down past {{ says(row_after("panel/meter/measurement/meter-session-log")) }}: Session log is the row after it, the {{ row_number("panel/meter/measurement/meter-session-log") }} row of the list (More ↓ at the foot of a page means more
rows below). A long press of {{ key("MENU") }} opens Settings instead. It records in the background
while the multimeter screen shows, and writes one **SES** file to the same folder. Its settings are:

- **Start session** starts the run on the current reading; **Stop session** ends it. The reading must be a known function,
  so start the session once the meter shows a value, or OL.
- **Mode** chooses **Interval** or **Event**.
- **Interval** (interval mode only) sets how long each row covers: 1, 2, 5, 10 or 30 seconds, or 1, 2, 5 or 10 minutes.
  Each row gives its count of valid readings, and their first, last, minimum, maximum and average values.
- **Event band** (event mode only) sets how far a reading may move before a new row starts: a percentage from 0.1 to 50.
  A row is written each time the reading leaves its band.
- **Duration** sets when the session stops by itself: from 1 minute to 7 days.
- **Estimate** shows how many rows the plan will write, and how large the file will be.

The defaults are Interval, one second, one hour and 5.0 %. A running session keeps the settings it started with, so a change
applies to the next session.

A session ends when you stop it, when its duration is reached, when you switch with {{ key("MODE") }}, when the instrument is
switched off, when the file is full, or on a storage error. An unfinished session is kept and marked as unfinished.

### Reading the session file

A session file starts with a few lines beginning with `#`, which give the mode, the function and the board. Its times run
from the start of the session, because the instrument has no clock that survives a power cycle. The table follows, with
the header below.

```{.wide}
index,start_s,end_s,status,trigger,readings,first,last,min,max,avg,overloads
```

In interval mode the **trigger** column is empty. Times are seconds from the start of the session, with up to six decimals.

A row's status says what the meter received: `ok`, `overload`, `no_reading`, `held`, `other_function` or `no_data`
(no packets). Only `ok` rows have values.

To get real times, write down when you start the session, then add the seconds to it in the spreadsheet.

### Viewing a session on the instrument

Open {{ menu("Measurement", "Session log", "Saved sessions") }}, under the {{ row_number("panel/meter/measurement/meter-session-log") }} row of the list, to list the sessions. An unfinished session can still be
opened. An opened session shows a trend: {{ key("←") }} and {{ key("→") }} move the cursor, {{ key("↑") }} and
{{ key("↓") }} zoom about it, and {{ key("F1") }} and {{ key("F2") }} also zoom. {{ key("F4") }} goes back to the list, and
{{ key("F3") }} deletes a session after asking.

### What can go wrong

- **The log does not start.** The screen says {{ says("Cannot start CSV logging") }} when the file cannot be created.
  Check the storage, then try again. A session needs a reading first: if the screen says
  {{ says("Session needs a DMM reading first") }}, wait for a value on the screen and start it again.
- **The session ends with storage full.** The session file reached its size limit of 4 MiB. Use a shorter duration, or a longer interval.
- **The times look wrong in the spreadsheet.** The instrument has no clock. Add the start time yourself, as described above.

::: {.callout .try}
Log a battery for one minute with CSV logging, stop it, then run a one-minute session with a one-second interval and look at its rows.
:::

For the readings on the screen rather than in a file, see {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}.
