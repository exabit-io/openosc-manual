{#! sources: wiki:Screenshots-and-Captures; wiki:Third-Party-Applications; src:src/data/recorders.cpp; src:src/data/csv.cpp; src:include/openosc/data/csv.hpp; src:src/application/captures.cpp; src:src/application/instruments/scope_keys.cpp; locales/en.json; src:src/data/fat_file.cpp; src:src/application/instruments/service.cpp; src:src/storage/fat_time.cpp; build inventory (Analyze, Save waveform; Settings, Files & USB, Clear files) !#}
A **saved waveform** is a file holding a copy of the oscilloscope's record: the numbers behind the picture on the screen, not the
picture itself. Use one when you want to measure a trace on a computer, compare two saved waveforms, or keep a signal for later.
The instrument saves it in a compressed form.

**You need:** the {{ board.label }} with a waveform on the screen, and, to open the saved file, a computer with a
decompression tool and a spreadsheet.

### Saving a waveform

1. Set up the oscilloscope so the waveform you want is on the screen. The record the screen shows is the one that is saved, so the
   trace you see is the trace in the file.
2. On the oscilloscope, press {{ key("F4") }} to open the **ANALYZE** menu, when no cursor is on the screen. (With cursors
   shown, {{ key("F4") }} works on the cursor lines instead.) {{ ref("tour/panels", "How every menu works") }}
   explains how menus open.
3. Open **Save waveform** and choose {{ menu("Analyze", "Save waveform", "Save CSV.gz") }} for a spreadsheet-friendly
   file, or {{ menu("Analyze", "Save waveform", "Save RAW.gz") }} for the raw samples.
4. Wait until the save is finished. The instrument writes the file while it runs, and a second save cannot start until the
   first one has finished.

While it is being written, the file's name ends in `.TMP`. It gets its `.GZ` name only when it is complete and has been
read back. So a `.GZ` file is a finished one. A `.TMP` file left on the drive was never finished, for example because the
power failed during the save.

The file goes into the **CAPTURES** folder, `/openosc/CAPTURES`. Its name has a number:

| Choice | File name |
| --- | --- |
| Save CSV.gz | `CAPnnnnn.CSV.GZ` |
| Save RAW.gz | `CAPnnnnn.RAW.GZ` |

The file's date and time are set as a screenshot's are, only when the instrument has had the time from a
{{ ref("settings/wireless-module", "Wireless Module") }} since it was switched on.

Both are compressed. A file that ends in `.GZ` is a gzip archive: you must decompress it on a computer before you can
read the data. A long record needs room on the storage.

### What the files contain

After decompression, the **CSV** file is text. It begins with a few lines that start with `#`. They describe the saved waveform:
a timestamp in microseconds from the instrument's own counter (not a date or a time of day), the sample rate, the channels,
and where the trigger was. Then comes a line of column names:

`index,time_seconds,ch1_code,ch2_code,ch1_volts,ch2_volts`

After that each line is one sample: its number, its time in seconds, the raw code of each channel, and the voltage of each
channel. Open the decompressed file in a spreadsheet and the table is there. The `#` lines are the description of the saved waveform
and can be skipped when you read the table.

The **RAW** file is not text. It holds the samples in the form the instrument stores them, and it needs a viewer. The
OpenOSC RAW Viewer, a third-party program for Windows, opens `.RAW` files, and it asks you to extract a `.RAW.GZ` archive
first. A spreadsheet cannot open a RAW file.

::: {.callout .jargon}
**Decompress** means unpacking a compressed file so its original contents come back. **Gzip** is the compression used for
`.GZ` files, and most computers can unpack one with a standard tool.
:::

### When a save fails

The instrument cannot tell in advance how small the compressed file will be. It writes the file in pieces, and if the
storage fills up it stops, deletes what it had written and says that there is not enough free space. Try a shorter record,
or, for CSV.gz, try RAW.gz. If the screen says that the
waveform workspace is busy, another task is using the memory the save needs, such as writing a picture. Wait a moment and
try again.

### Managing saved waveforms

{{ place("manage") }}Open {{ menu("Settings", "Files & USB", "Waveforms") }}, on the {{ row_page("settings/files-and-usb/waveforms") }} page of the Files & USB list, to list the saved
waveforms with their names and sizes. Select a file with
the arrow keys, press {{ key("F3") }} to ask to delete it, then press {{ key("↓") }} to choose the delete answer, and
{{ key("MENU") }} to confirm. {{ key("F4") }} goes back to {{ menu("Settings", "Files & USB") }}.

To delete every saved waveform at once, use {{ menu("Settings", "Files & USB", "Clear files", "Clear waveforms") }}, which
is on the Clear files page and not in the list. It asks first. Its
question opens on Cancel, so a stray press does not delete anything: press {{ key("↓") }} and then {{ key("MENU") }} to confirm.
While the clear runs, {{ key("F4") }} stops it, and the files already deleted stay deleted.

The list shows the older `.CSV` and `.RAW` exports from earlier firmware as well as the `.GZ` files. You cannot delete a
saved waveform while a save is still running: finish the save first.

### Copying a saved waveform to a computer

A saved waveform can be copied in two ways. The first is to open {{ menu("Settings", "Files & USB", "Recovery / USB files") }},
which shows the storage as a USB drive ({{ ref("install/updating", "Updating later") }} describes the Recovery screens), and
copy the file from the `CAPTURES` folder. The second is a
program on the computer, which lists the folder and downloads a file by its name with the SCPI `MMEM` commands.
{{ ref("computer/remote", "Remote control") }} says more about that.

::: {.callout .try}
Save one CSV.gz file of a slow signal: the capacitor charging in
{{ ref("practice/slow-rc", "A capacitor slow enough to watch") }}, built and powered as that section says. Copy the file to the computer,
decompress it, and open it in a spreadsheet. Find the column of voltages and note the highest and lowest values.
:::
