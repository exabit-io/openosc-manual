{#! sources: src:src/main.cpp (lines 21-25: holding F2 as the instrument switches on starts Recovery); src:src/display/panel.cpp:21-48 and src:src/main.cpp:45-48 (the processor drives the screen one way and reads nothing back from it: the start of the display can fail only on the processor's own display clock or display controller, so Recovery goes on to its menu and its USB drive with a dead screen, cable or backlight); src:src/usb/device.cpp:12-31 (starting the USB drive does not wait for a computer: USB DISK AVAILABLE is shown with no cable too); src:src/recovery/controller.cpp:56-63 (USB DISK AVAILABLE or USB DISK START FAILED when the storage is ready, STORAGE NOT AVAILABLE or the storage's own error when it is not; the drive starts as the main menu appears); src:locales/en.json (USB Remote: hold MENU to exit; Bad settings archived; defaults written; Bad settings archived; backup copy restored); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: half of each cycle high, 3.0 V at the module's factory setting); board:observed.storage_page (read once on one ZT-706S); board:generator_terminals (signal and ground) !#}
This section answers one question: is the processor running? The processor is the chip that runs the instrument's programs. Each part starts from a symptom and gives one check with the case closed.

"The good instrument" is a second meter or oscilloscope that you know works. The order of work is in {{ ref("faults/order", "Two instruments, and the order of work") }}.

### The first check: Recovery

Recovery is a small program in the instrument for installing firmware. It starts when you hold {{ key("F2") }} as the instrument switches on. If Recovery starts, the processor is running: Recovery runs on the same processor, but it does not depend on the installed firmware or its settings.

1. Switch the instrument off. Hold {{ key("F2") }} and switch it on. Keep the key held until the Recovery screen appears.
2. Read the status line at the bottom of the screen.
   - {{ says("USB DISK AVAILABLE") }} means Recovery started, read the storage, and started the USB drive.
   - {{ says("USB DISK START FAILED") }} means Recovery started and read the storage, but the USB drive did not start.
   - {{ says("STORAGE NOT AVAILABLE") }}, or another message about the storage in that place, means Recovery started but could not read the storage, the flash chip that holds the instrument's files.
3. Switch off again.

### The picture is dark or garbled, but the backlight is on

The backlight is the light behind the screen. 
1. Switch on holding {{ key("F2") }}, as in the first check.
2. If Recovery shows a clear picture, the screen works. The fault is then in the installed firmware or its settings. Install the firmware again, as in {{ ref("install/firmware", "Install the firmware") }}.
3. If Recovery is dark or garbled too, the screen's own parts are the suspect: its lines, and its flat cable, the ribbon that joins the screen to the board. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good value is the picture that Recovery draws. It comes from the firmware.

### The screen is dark, but the instrument seems to run

Press {{ key("MODE") }}. On our instrument small clicks come from inside the case as the function changes. A relay is a
small switch that a coil moves with an electric current, and the clicks are relays changing over: a sign that the
instrument is running its program. The check that needs no screen at all is Recovery's USB drive:

1. Connect the instrument to a computer with a USB cable that carries data.
2. Switch the instrument off. Hold {{ key("F2") }} and switch it on, and keep the key held for a few seconds.
3. Watch the computer. Recovery starts its USB drive as soon as its menu is ready, whether or not the screen shows it.
   If a new drive appears on the computer, the processor runs and has read the storage, and the fault is in the screen,
   its flat cable or its backlight. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}.
4. If no drive appears, try the cable and the port on another device first. Then the processor, its supply or the
   storage is the suspect: go on with {{ ref("faults/power", "Power, start and charging") }}.

The known-good value is the firmware's: Recovery starts the drive whenever it has read the storage. The check of the
check is the cable: a cable and a port that show another USB drive on the same computer.

### One key does nothing, and the others work

1. Press the dead key again, then a key that you know works.
2. If every key does nothing, read the top of the screen. If it says {{ says("USB Remote: hold MENU to exit") }}, the computer controls the instrument over USB, and its keys are not read. Remote is that mode. Hold {{ key("MENU") }} to leave it.
3. If only one key does nothing, its contact on the rubber keypad or its pad on the board is the suspect. Checking that needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good value is the message text that the firmware shows.

### The settings are lost, or the screen says Bad settings archived

The settings are kept in the instrument's storage, a flash chip: a memory that keeps its contents with no power. Check the storage page: {{ menu("Settings", "Device", "Storage") }}.

1. Read the line for External NOR. NOR is one kind of flash memory. On our instrument it reads {{ board.observed.storage_page.external_nor }}. Read the JEDEC line: it is what the chip sends back when it is asked to identify itself, and ours reads {{ board.observed.storage_page.jedec }}.
2. We read those two figures once, on one instrument, and we have not matched them to a marking on its chip. Read them on your own instrument. The wiki gives 16 MiB for the instrument as it is sold. A larger chip that has been fitted ({{ ref("mods/flash-change", "Change the storage chip") }}) shows its own size. The JEDEC line is the chip's answer to being asked who it is. It is not a test of the chip.
3. If the storage page is right, the chip answers, its size is the one it reports, the file system mounts ({{ says("FAT: Mounted") }}) and its free space can be counted. That does not show that a write holds or that a file reads back whole, so a right page does not clear the chip. {{ says("Bad settings archived; defaults written") }} means the instrument could not read its settings file and wrote the defaults. {{ says("Bad settings archived; backup copy restored") }} means it put back the copy it keeps.
4. If the storage page is wrong, or the chip is not found, the chip or the way to it is the suspect. Checking that needs the back off, as in {{ ref("faults/board", "On the open board") }}.

### The computer does not see the instrument

1. Try another USB cable and another port on the computer. Use a cable that carries data, not one that only charges.
2. Switch on holding {{ key("F2") }}. {{ says("USB DISK AVAILABLE") }} means that Recovery has started its USB drive. Recovery shows that line without checking that a computer is there, so look at the computer: if a new drive appears on it, the processor, the USB socket and the cable work.
3. If Recovery shows {{ says("USB DISK START FAILED") }}, the drive did not start, and another cable or another computer does not change that: Recovery starts its drive without waiting for either. Installing the firmware again cannot help. It needs that drive, and Recovery does not depend on the installed firmware. The firmware shows this line when the storage could not be released or handed to the USB side, and when the USB side did not start, and the line does not say which. We know of no step that clears it. The storage, the processor or the way to the USB socket is the suspect. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}. Note the line and report it: {{ ref("troubleshooting/symptoms#report", "Reporting a problem") }}.
4. If Recovery shows {{ says("USB DISK AVAILABLE") }} and no drive appears with any cable or on any computer, the USB socket or the way from it to the processor is the suspect. Checking that needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good value is the status line that Recovery shows. It comes from the firmware.
