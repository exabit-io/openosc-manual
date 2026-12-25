{#! sources: docs/RECORDER.md; src:src/application/instruments/recorder.cpp; screenshot recorder-files; screenshot recorder-delete-all !#}
**What it is for.** Keeping recordings on the instrument, finding them again, and deleting the ones you no longer need.

**When would I use it?** You want to open an earlier recording, copy it to a computer, or free the storage it takes.

### Where the files are

Each recording is a file in the folder `/openosc/LOGS`, named `RECnnnnn.CSV`, with `n` a number. A recording that was
interrupted may be left as `RECnnnnn.TMP`. The file has one line for each reading, in three columns: the time in
microseconds since the recording began, the value, and a status. Lines that begin with `#` hold the source, the unit and a
summary at the end. A reading with no usable value has an empty value column. A sustained error is written as a single
status row, until the status changes.

The file is written as it goes. The header is saved when the recording starts. After that the data is saved once a minute,
and also each time the file grows into a new block of the storage, usually every 4 or 8 KiB. The instrument checks the
file before it renames it from `.TMP` to `.CSV`. If the power fails in the middle, the `.TMP` file keeps the data that was
already saved, and the file list can open its complete rows. If the power fails while the data is being saved, the drive
can start read-only, with the message {{ says("Disk read-only. Run Check FAT in Recovery") }}.
{{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} says what to do.

### Open a recording

1. On the Recorder's live preview, press {{ key("MENU") }} to open the list of saved recordings.
2. Choose the file with {{ key("↑") }} or {{ key("↓") }}.
3. Press {{ key("F1") }}, {{ key("MENU") }} or {{ key("HOLD") }} to open it. It opens in the view described in
   {{ ref("recorder/review", "Look back through a recording") }}.
4. To leave the list without opening a file, press {{ key("F4") }} or {{ key("MODE") }}: you are back on the preview. From an
   opened recording, {{ key("HOLD") }} or {{ key("F3") }} goes back to the preview, and {{ key("F4") }} or {{ key("MODE") }} leaves the
   Recorder.

{{ shot("recorder-files", "The Recorder file list, under the folder /openosc/LOGS. It lists REC00001.CSV and REC00002.TMP, with the second one highlighted. The keys read Open MENU, Delete All, Delete and Back LIVE.") }}

### Delete recordings

Check the file name or the number of files on the question before you confirm. Press {{ key("F4") }} or
{{ key("MODE") }} to cancel.

- To delete one, select it and press {{ key("F3") }}. The screen asks about that file. Press {{ key("F1") }} to delete it.
- To delete all, press {{ key("F2") }}. The screen asks about all the Recorder files, including interrupted ones. Press
  {{ key("F1") }} to delete them. During the deletion, {{ key("F4") }} stops it. Files already deleted stay deleted.

{{ shot("recorder-delete-all", "The question Delete all in the Recorder, with the words 2 files: REC#####.CSV / .TMP under it. The key under F1 reads Delete All, and the key under F4 reads Cancel.") }}

Delete All removes only the `RECnnnnn.CSV` and `RECnnnnn.TMP` files. The DMM logs, the saved sessions and any other files
in the same folder are kept. Finish any download to the computer before you delete recordings.

### Read a file on a computer

To copy a file to a computer, use the USB drive that {{ ref("install/recovery", "Recovery") }} shows for the instrument's
storage. Copy the `RECnnnnn.CSV` file from `LOGS`, then open it in a spreadsheet. The time column is in microseconds, so
divide by 1 000 000 to get seconds.

::: {.callout .tip}
Copy the file to the computer before you delete it from the instrument. Once a file is deleted, the instrument cannot
bring it back.
:::
