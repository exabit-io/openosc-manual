{#! sources: wiki:Screenshots-and-Captures; wiki:Files-on-the-Device; wiki:Controls; src:src/application/screenshot.cpp; src:src/screenshot/writer.cpp; src:src/application/images.cpp; src:src/application/controller.cpp; screenshots dmm-vdc !#}
A **screenshot** is a picture of the screen, saved as a file. Use one to keep a reading, a trace or a panel that you want
to show someone, or to remember a setting you will need again. The instrument saves the picture in its own storage, and
you copy it to a computer when you want to share it.

**You need:** the {{ board.label }}, and a screen to capture. Screenshots from the keys work in local mode only: they
do nothing while the computer has control of the instrument (USB Remote, see {{ ref("computer/remote", "Remote control") }}).

### Taking one

1. Set up the screen you want to keep. Any screen works: the multimeter, the oscilloscope, a panel.
2. Hold {{ key("HOLD") }} for one second. The screen shows a notice that the screenshot is saving, with a percentage that
   counts up while the picture is written.
3. When the file is saved, the screen shows a notice: {{ says("Image saved as") }} and the file's name.

{{ shot("dmm-vdc", "An example of what a screenshot keeps: the multimeter on DC volts. The picture is taken from the screen as it is at the moment you hold HOLD.") }}

The picture is the screen exactly as it is drawn. It is saved as a lossless PNG file, 320 pixels wide and 240 pixels
high, which is the size of the instrument's own screen.

::: {.callout .tip}
Take the picture before you change the screen. A screenshot shows the instant you take it, not the screen you saw a
moment earlier.
:::

### Where the files are

Screenshots are kept in the **SCREENSHOTS** folder of the storage, `/openosc/SCREENSHOTS`. Each file has a number and a
checksum of its picture in its name, for example `SCR00001-644DF03C.PNG`. The number moves on with each screenshot, and
the checksum tells two screenshots apart even when a number is used again after the folder has been cleared. An existing
file is never overwritten.

While a screenshot is being written, its file has a temporary name ending in `.TMP`. It takes its final name only when it is
complete, so an unfinished picture never looks like a finished one.

### Viewing them on the instrument

Open {{ menu("Settings", "Files & USB", "Screenshots") }}. The list shows the files; the keys then work like this:

| Key | In the list | Showing a picture |
| --- | --- | --- |
| {{ key("↑") }} and {{ key("←") }}, {{ key("↓") }} and {{ key("→") }} | Previous or next file | Previous or next picture |
| {{ key("MENU") }} | Open the picture | Back to the list |
| {{ key("F2") }} | Not used | Fit the picture to the screen, or show it at full size |
| {{ key("F3") }} | Ask to delete the file | Ask to delete the picture |
| {{ key("F4") }} | Back | Back to the list |

The instrument can open the older BMP pictures as well as the PNG files.

{{ ref("files", "Screenshots and saved data") }} lists the other folders where the instrument keeps data. To remove every
screenshot at once, use {{ menu("Settings", "Files & USB", "Clear screenshots") }}. It asks first, and the message reads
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

- **Pressing {{ key("HOLD") }} does nothing.** The instrument is in USB Remote, where the local keys are locked. If the screen says
  {{ says("Screenshot workspace busy") }}, the picture memory is in use; wait a moment and press {{ key("HOLD") }} again.
- **The picture is not what you expected.** The screen changed while the picture was written. Press {{ key("HOLD") }} again on the
  screen you want.
- **The file does not appear on the computer.** Check the `SCREENSHOTS` folder itself, and whether the screenshot was
  finished (a file still named `.TMP` is not).

::: {.callout .try}
Take two screenshots: the multimeter on a battery, and the same screen after you have held a reading with
{{ key("HOLD") }}. Open the viewer and move between the two files with the arrow keys. Note which file is which by
its number.
:::
