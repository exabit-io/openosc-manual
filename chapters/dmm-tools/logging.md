{#! sources: docs/DMM_SESSION_LOGGING.md; src:src/application/instruments/meter_log.cpp; src:src/data/recorders.cpp; src:include/openosc/data/csv.hpp; src:src/measurement/dmm/serial_output.cpp; src:include/openosc/board/zt703s.hpp; src:src/application/remote/menus.cpp; zoyi:measurement (ZT-703S manual, PDF p32) !#}
{#! open: The remote commands that start and stop the per-packet CSV file are from the firmware's documentation. We have not sent them to an instrument, and we have not checked how large that file can grow. !#}
**Logging** writes the multimeter's readings to files on the instrument's storage, so you can study them later on a
computer. There are two kinds of file. The **session log** is started on the instrument, from the menu, and records a
timed run as one **SES** file. The **per-packet CSV file** records every reading the meter sends, one line for each. A
computer starts it over the remote commands; the instrument's menu does not start it. To open and delete the files, see
{{ ref("dmm-tools/saved-logs", "Read and delete saved readings") }}.

**You need:** the {{ board.label }}, the test leads, and the thing to record, such as a battery with a load on it. To
copy the files off later, see {{ ref("files", "Screenshots and saved data") }}.

### The session log: a timed run

1. Press {{ key("MENU") }} briefly to open the Measurement list. On its first page, {{ key("F1") }} (Log) opens the
   Logging page at once.
2. Go to {{ menu("Measurement", "Logging", "Session log") }}, the {{ row_number("panel/meter/measurement/meter-session-log") }} row of the Logging page.

{{ shot("dmm-logging-1", "The LOGGING page: Session log, Saved sessions and DMM CSV logs. The per-packet file is not started from this page.") }}

The session records in the background while the multimeter screen shows, and writes one **SES** file to the
`/openosc/LOGS` folder. Its rows are:

- **Start session** starts the run on the current reading; **Stop session** ends it. The reading must be of a known
  function, so start the session once the meter shows a value, or {{ says("OL") }}.
- **Mode** chooses {{ choices("panel/meter/session-log/mode") }}. Interval mode writes one row for each period of fixed
  length; event mode writes a row only when the reading moves beyond a band.
- **Interval** (interval mode only) sets how long each row covers: {{ choices("panel/meter/session-log/log-interval-row") }}.
  Each row gives the count of valid readings in it, and their first, last, minimum, maximum and average values.
- **Duration** sets when the session stops by itself: {{ choices("panel/meter/session-log/log-duration") }}.
- **Event band** (event mode only) sets how far a reading may move before a new row starts, as a percentage of the
  reading: {{ choices("panel/meter/session-log/log-event-band") }}. A row is written each time the reading leaves its band.
- **Estimate** shows how many rows the plan will write, and whether the file will fit.
- **Saved sessions** opens the list of sessions, described in {{ ref("dmm-tools/saved-logs", "Read and delete saved readings") }}.

A running session keeps the settings it started with, so a change applies to the next session. While a session runs, the
instrument does not switch itself off for being idle.

A session ends, and its file is completed, when you select **Stop session**; when you tap {{ key("REL") }}/POWER on the
multimeter screen while {{ says("REC") }} shows; when its duration is reached; when you switch to another instrument with
{{ key("MODE") }}; when the instrument is switched off or restarted; when the file reaches its size limit of 4 MiB; or when
the storage reports an error. If the power fails first, the file stays unfinished and is kept.

### The per-packet CSV file

A computer starts this file with the remote command `SYST:DMM:CONT LOGGING,1` and stops it with
`SYST:DMM:CONT LOGGING,0`. It writes one file, `DMMnnnnn.CSV`, to the same folder, and it can run alongside a session.
Tapping {{ key("REL") }}/POWER while {{ says("REC") }} shows stops both files and saves them.

The first line of the file names the columns, and each following line is one reading, about three a second:

```{.wide}
timestamp_us,sequence,status,quantity,value_si,unit,display,packet_hold,user_hold,peer_relative,loop_percent,loop_value,loop_unit,loop_state
```

The last four are filled only while the 4-20 mA mode shows: {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }} explains them.

{% if board.id == "zt703s" %}
### Send readings to a computer

The ZT-703S can also send each reading out of its serial port to a program on a computer. Nothing is written on the
instrument.

1. Press {{ key("MENU") }} briefly to open the Measurement list, and go to {{ menu("Measurement", "Logging") }}.
2. Go to {{ menu("Measurement", "Logging", "Serial 115200") }}, the last row of the Logging page, the
   {{ row_number("panel/meter/measurement/meter-serial") }} row, and press {{ key("MENU") }} briefly to switch it on.
3. Connect the signal generator output port to the computer, and set the program to 115200 baud. The manufacturer does
   not describe the wiring, so this manual does not name a cable or an adapter.

The port is the one the signal generator uses, so the row refuses to start while the generator output is on. The screen
says {{ says("Serial output busy; turn GEN off") }}. Turn the generator output off, then switch the row on again. The port
only sends: the instrument sends each reading as it arrives, and no more often than about three times a second.

::: {.callout .safety}
The manufacturer's manual says (page 28):

"As the ground of the serial port output end is the same as the ground of the oscilloscope probe, do not use the probe to
measure circuit waveforms synchronously when connecting the upper computer to the serial port, as there is a risk of damaging
the equipment."

In that sentence, "upper computer" means the computer. Do not apply any external voltage to the signal generator output
port. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} for what a computer's ground does to the
measurement inputs.
:::
{% endif %}

### What can go wrong

- **The session does not start.** If the screen says {{ says("Session needs a DMM reading first") }}, wait for a value on
  the screen, then start it again.
- **The file cannot be created.** The screen says {{ says("Cannot start CSV logging") }}. Check the storage, then try again.
- **The session ends with the words {{ says("storage full") }}.** That is what the firmware says when the session's file reaches its
  limit of 4 MiB; the drive need not be full. Use a shorter duration, or a longer interval.
- **The times look wrong in the spreadsheet.** The instrument has no clock that survives a power cycle, so every time in
  a session counts from its start. To get real times, write down when you started, and add the seconds to that time.

::: {.callout .try}
Start a session on a battery at a one-second interval, let it run for one minute, stop it, then open it under
{{ menu("Measurement", "Logging", "Saved sessions") }} and look at its rows.
:::

For the readings on the screen rather than in a file, see {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}. To
watch a long measurement grow on the screen while it is saved, see {{ ref("recorder/what-for", "What the Recorder is for") }}.
