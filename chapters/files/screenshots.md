{#! sources: wiki:Screenshots-and-Captures; wiki:Files-on-the-Device; wiki:Controls; src:src/application/screenshot.cpp; src:src/screenshot/writer.cpp; src:src/application/images.cpp; src:src/application/controller.cpp; src:src/storage/fat_time.cpp; src:include/openosc/companion/time_zone.hpp; screenshots dmm-vdc !#}
A **screenshot** is a picture of the screen, saved as a file. Use one to keep a reading, a trace or a panel that you want
to show someone, or to remember a setting you will need again. The instrument saves the picture in its own storage, and
you copy it to a computer when you want to share it.

**You need:** the {{ board.label }}, and a screen to capture. Screenshots from the keys work in local mode only: they
do nothing while the computer has control of the instrument (USB Remote, see {{ ref("computer/remote", "Remote control") }}).

### Taking one

1. Set up the screen you want to keep. To keep a moving trace or reading, press {{ key("HOLD") }} once first: it stops
   the oscilloscope's picture, or holds the multimeter's reading.
2. Hold {{ key("HOLD") }} for one second. The instrument then takes a copy of the screen and writes it to a file. A notice
   shows a percentage that counts up.
3. When the file is saved, the screen shows a notice: {{ says("Image saved as") }} and the file's name.

{{ shot("dmm-vdc", "An example of what a screenshot keeps: the multimeter on DC volts. The instrument copies the screen when the one-second hold is complete.") }}

The picture is the screen exactly as it is drawn. It is saved as a lossless PNG file, 320 pixels wide and 240 pixels
high, which is the size of the instrument's own screen. Menus and the Bode plot can be saved too. The calibration screens,
and a question waiting for your answer, cannot.

A screenshot keeps the picture, not the numbers behind it. For the samples of a trace, save a waveform instead: see
{{ ref("files/captures#manage", "Saved waveforms") }}.

::: {.callout .tip}
Take the picture before you change the screen. A screenshot shows the instant you take it, not the screen you saw a
moment earlier.
:::

### Where the files are

Screenshots are kept in the **SCREENSHOTS** folder of the storage, `/openosc/SCREENSHOTS`. Each file has a number and a
checksum of its picture in its name, for example `SCR00001-644DF03C.PNG`. The number moves on with each screenshot, and
the checksum tells two screenshots apart even when a number is used again after the folder has been cleared. An existing
file is never overwritten.

A new file carries a date and time only after the instrument has had them from a
{{ ref("settings/wireless-module", "Wireless Module") }} since it was switched on. They are then local time, by the
time zone set there. Without them the file has no date set.

While a screenshot is being written, its file has a temporary name ending in `.TMP`. It takes its final name only when it is
complete, so an unfinished picture never looks like a finished one.

### Viewing them on the instrument

Open {{ menu("Settings", "Files & USB", "Screenshots") }}, on the {{ row_page("settings/files-and-usb/screenshots") }} page of the Files & USB list. The list shows
the files; the keys then work like this:

| Key | In the list | Showing a picture |
| --- | --- | --- |
| {{ key("↑") }} and {{ key("←") }}, {{ key("↓") }} and {{ key("→") }} | Previous or next file | Previous or next picture |
| {{ key("MENU") }} | Open the picture | Back to the list |
| {{ key("F2") }} | Not used | Fit the picture to the screen, or show it at full size |
| {{ key("F3") }} | Ask to delete the file | Ask to delete the picture |
| {{ key("F4") }} | Back | Back to the list |

The instrument can open the older BMP pictures as well as the PNG files.

{{ ref("files", "Screenshots and saved data") }} lists the other folders where the instrument keeps data. To remove every
screenshot at once, use {{ menu("Settings", "Files & USB", "Clear files", "Clear screenshots") }}. It asks first, and the message reads
{{ says("CLEAR SCREENSHOTS?") }}.

A question about deleting opens on **Cancel**, so press {{ key("↓") }} to choose the delete answer, then press
{{ key("MENU") }} to confirm.

### Copying them to a computer

The files can be copied to a computer in two ways:

- **As a drive.** Open {{ menu("Settings", "Files & USB", "Recovery / USB files") }}. In that mode the instrument's
  storage appears as a USB drive on the computer. Copy the `SCREENSHOTS` folder, then remove the drive safely before you
  turn the instrument off. {{ ref("install/updating", "Updating later") }} and
  {{ ref("troubleshooting/recovery-screens", "Recovery") }} describe the Recovery screens.
- **Over the command link.** A computer program can ask the instrument for a saved file with the SCPI `MMEM` commands.
  {{ ref("computer/remote", "Remote control") }} explains the link.

::: {.callout .jargon}
**PNG** is a picture format that keeps every pixel exactly, so a screenshot is never blurred by saving. **BMP** is an older
picture format that the viewer can still open.
:::

### What can go wrong

- **Holding {{ key("HOLD") }} saves nothing.** The instrument is in USB Remote, where the local keys are locked (hold
  {{ key("MENU") }} to leave it), or you are on a calibration screen or at a question.
- **The screen says it is busy:** {{ says("SCREENSHOT WORKSPACE BUSY") }}, {{ says("Screenshot: acquisition busy") }} or
  {{ says("Screenshot: USB screen transfer in progress") }}. Wait a moment and try again.
- **{{ says("NOT ENOUGH FREE SPACE") }}.** Delete old files from the storage.
- **The picture is not what you expected.** It shows the screen as it was one second after you pressed, when the hold was
  complete. Freeze the screen first, as in step 1, and take it again.
- **The file does not appear on the computer.** Check the `SCREENSHOTS` folder itself, and whether the screenshot was
  finished (a file still named `.TMP` is not).

::: {.callout .try}
With both leads lifted: if the oscilloscope is showing, press {{ key("MODE") }} for the meter. Select DC volts and
measure a battery, as in {{ ref("dmm-first/battery", "Measure a battery") }}. Take two screenshots: the live reading, and
the same screen after you have held a reading with {{ key("HOLD") }}. Lift both leads off the battery. Open the viewer and
move between the two files with the arrow keys. Note which file is which by
its number.
:::
