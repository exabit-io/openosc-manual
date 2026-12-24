{#! sources: src:scripts/make_boot_splash.py; src:src/display/custom_boot_splash.cpp; src:src/ui/lvgl_display.cpp (showCustomBootSplash); src:src/application/main.cpp (the order of the start); src:include/openosc/storage/layout.hpp (where the file lies); release:v0.23.21 !#}
{#! open: We have not tried this on an instrument. The program was run once on a computer, on a test picture, and wrote a file of the size the firmware asks for. No picture: the firmware's screen test draws no start screen. !#}
While the {{ board.label }} starts, its screen shows a picture that is built into the firmware. You can have a picture of
your own shown in its place: your name, the badge of a school or a club, a note of whose instrument this is. You make the
picture into a file called `BOOT.RGB` with a small program that the project supplies, and copy that file to the instrument's
storage. Nothing else changes, and deleting the file brings the built-in picture back. We have not tried this on an
instrument.

**You need:** the {{ board.label }}, a USB data cable, a picture in a PNG or JPEG file, and a computer with Python 3.

::: {.callout .jargon}
**Python** is a free programming language. You write no code here: you run one program that is already written. That program
uses **Pillow**, a free add-on for Python that reads and writes pictures.
:::

### Make the file

1. Open the project's release page for the version you run,
   <https://github.com/bve/OpenOSC/releases/tag/v{{ version }}>, download **Source code (zip)** and unpack it. The program is
   `make_boot_splash.py`, in the folder named `scripts`.
2. Install Pillow, version 9.1 or later, with `python3 -m pip install Pillow`. On Windows, type `python` where we write
   `python3`. Some Linux systems refuse this command; on Debian 12, or Ubuntu 24.04 and later, install the system's own
   package instead, with `sudo apt install python3-pil`.
3. Put your picture in the folder with the program, open a terminal in that folder and run
   `python3 make_boot_splash.py my-picture.png`, with your file's name in place of `my-picture.png`.
4. A file named `BOOT.RGB` appears in the same folder. It is 153,616 bytes long: 16 bytes that say what the file is and
   carry a checksum, then two bytes for each of the 320 by 240 pixels.

The screen is 320 pixels wide and 240 high. The program makes your picture as large as fits inside that without stretching
it, and fills what is left at the sides, or above and below, with black. Transparent parts become black too. Colours are
stored with 16 bits to a pixel, so a smooth shading may show steps. For the sharpest result, draw or crop your picture to 320
by 240 pixels yourself.

### Copy it to the instrument

1. Start Recovery: hold {{ key("F2") }} while the instrument starts.
2. Connect the cable. The instrument's storage appears on the computer as a drive.
3. Copy `BOOT.RGB` into the folder `openosc` on that drive, and not into a folder inside it: its place is
   `/openosc/BOOT.RGB`.
4. Wait for the copy to finish, eject the drive and wait until the computer says you can remove it.
5. On the instrument, choose {{ says("START APPLICATION") }} and press {{ key("MENU") }}. If it asks
   {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}. Then press {{ key("F3") }} at
   {{ says("START APPLICATION?") }}.

The built-in picture shows first, while the storage is being made ready, and yours then takes its place until the
instrument's screen is drawn. Recovery always shows its own start screen.

### If your picture does not appear

The instrument checks the file at every start. If anything about it is wrong, it keeps the built-in picture and says
nothing. Look at these in turn:

- **Name and place.** The file must be `BOOT.RGB`, directly inside `openosc`.
- **How it was made.** A PNG or JPEG file that was only renamed is refused. So is a file that is not 153,616 bytes long:
  run the program again.
- **The copy.** The file carries a checksum of its picture, and a copy that was cut off or damaged fails it. Copy it again
  and eject the drive properly.
- **The storage.** If the instrument cannot read its storage, or takes too long to read the file, the built-in picture
  stays. {{ ref("install/empty-drive", "If the drive looks empty") }} and
  {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} say what to do about the storage.

### Taking it away

Start Recovery as above, delete `BOOT.RGB` from the folder `openosc`, eject the drive and start the application. The built-in
picture is back. Formatting the storage removes your picture along with every other file, so keep the picture on your
computer.
