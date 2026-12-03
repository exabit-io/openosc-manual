{#! sources: wiki:Multimeter; src:src/application/instruments/meter_log.cpp; src:src/data/recorders.cpp; src:include/openosc/data/csv.hpp; src:src/application/instruments/meter_keys.cpp; docs/DMM_SESSION_LOGGING.md !#}
**Logging** writes the multimeter's readings to a file on the instrument's storage, so you can analyse them later on a
computer. **CSV logging** writes every reading the meter sends. The **session log** records a timed run. Both write
plain text that a spreadsheet can open.

**You need:** the {{ board.label }}, the test leads, and the thing to record, such as a battery with a load on it. To
copy the files off later, see {{ ref("files", "Screenshots and saved data") }}.

### CSV logging: every reading

Press {{ key("MENU") }} to open the Measurement panel, and choose {{ menu("Measurement", "CSV logging") }}. Press {{ key("MENU") }} or {{ key("→") }}
to turn it on. While it runs, the status word at the top of the screen ends with **REC**, for example
{{ says("LIVE") }} followed by REC.

The meter writes one line for each reading, about three a second. The first line names the columns:

```{.wide}
timestamp_us,sequence,status,quantity,value_si,unit,display,packet_hold,user_hold,peer_relative
```

The file is named **DMM** with a number, and it is kept in the **LOGS** folder, `/openosc/LOGS`. A log stops when you turn
the row off, or when the file reaches its size limit of 1 MiB. Each time you turn it on, it starts a new file.

### The session log: a timed run

The session log is the **Session log** row of the same panel. It records on the instrument itself, in the background
while the multimeter screen shows, and writes one **SES** file to the same folder. Its settings are:

- **Start session** starts the run on the current reading; **Stop session** ends it. The reading must be a known function,
  so start the session once the meter shows a value, or OL.
- **Mode** chooses **Interval** or **Event**.
- **Interval** (interval mode only) sets how long each row covers: 1, 2, 5, 10 or 30 seconds, or 1, 2, 5 or 10 minutes.
  Each row gives the number of valid readings in it, and their first, last, minimum, maximum and average values.
- **Event band** (event mode only) sets how far a reading may move before a new row starts: a percentage from 0.1 to 50.
  A row is written each time the reading leaves its band.
- **Duration** sets when the session stops by itself: from 1 minute to 7 days.
- **Estimate** shows how many rows the plan will write, and how large the file will be.

The defaults are Interval, one second, one hour and 5.0 %. A running session keeps the settings it started with, so a change
applies to the next session.

A session ends when you stop it, when its duration is reached, when you switch with {{ key("MODE") }}, when the instrument is
switched off, when the file is full, or on a storage error. An unfinished session is kept and marked as unfinished.

### Reading the session file

A session file starts with a few lines that begin with `#`. They say the mode, the function and the board, and the time is
measured from the start of the session, not from a clock, because the instrument has no clock that survives a power
cycle.
Below them comes the table, with its header line starting `index,start_s,end_s,status`. Each row gives the start and end
time in seconds, a status word, and the values.

The status of a row tells you what the meter received during that row: `ok` for readings with values, `overload` for OL,
`no_reading` for a blank display, `held` for a reading frozen by the meter, `other_function` for another function or
quantity, and `no_data` for a time with no packets at all. Only `ok` rows have values.

To get real times, write down when you start the session, then add the seconds to it in the spreadsheet.

### Viewing a session on the instrument

Open {{ menu("Measurement", "Session log", "Saved sessions") }} to list the sessions. A session that has not been completed is marked as
unfinished, and you can still open it. Opened, a session shows a trend. Press {{ key("←") }} and {{ key("→") }} to move the
cursor, {{ key("↑") }} and {{ key("↓") }} to zoom in and out about the cursor, or use {{ key("F1") }} and {{ key("F2") }} to
zoom. {{ key("F4") }} goes back to the list. In the list, {{ key("F3") }} deletes a session, after asking you first.

### What can go wrong

- **The log does not start.** The screen says {{ says("Cannot start CSV logging") }} when the file cannot be created.
  Check the storage, then try again. A session needs a reading first: if the screen says
  {{ says("Session needs a DMM reading first") }}, wait for a value on the screen and start it again.
- **The session ends with storage full.** The file reached its size limit. Use a shorter duration, or a longer interval.
- **The times look wrong in the spreadsheet.** The instrument has no clock. Add the start time yourself, as described above.

::: {.callout .try}
Start a CSV log on a battery, read it for one minute, and stop it. Then start a session with a one-second interval, and look at
the rows when it stops. Note which file is which by its number.
:::

For the readings on the screen rather than in a file, see {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}.
