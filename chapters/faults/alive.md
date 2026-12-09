{#! sources: src:src/main.cpp (lines 24-25: holding F2 as the instrument switches on starts Recovery, and so does a fault on the last start); src:src/recovery/controller.cpp:60 (USB DISK AVAILABLE, or USB DISK START FAILED); src:locales/en.json (USB Remote: hold MENU to exit; Bad settings archived; defaults written; Bad settings archived; backup copy restored); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: half of each cycle high, 3.0 V at the module's factory setting); board:observed.storage_page (read once on one ZT-706S); board:generator_terminals (signal and ground) !#}
This section answers one question: is the processor running? The processor is the chip that runs the instrument's programs. Each part starts from a symptom and gives one check with the case closed.

"The good instrument" is a second meter or oscilloscope that you know works. The order of work is in {{ ref("faults/order", "Two instruments, and the order of work") }}.

### The first check: Recovery

Recovery is a small program in the instrument for installing firmware. It starts when you hold {{ key("F2") }} as the instrument switches on, or when the firmware faulted on its last start. If Recovery starts, the processor is running.

1. Switch the instrument off. Hold {{ key("F2") }} and switch it on. Keep the key held until the Recovery screen appears.
2. Read the status line at the bottom of the screen.
   - {{ says("USB DISK AVAILABLE") }} means Recovery started, the storage can be read, and the USB drive works.
   - {{ says("USB DISK START FAILED") }} means Recovery started, but the USB drive did not start. The processor runs; the fault is in the storage or the USB part of the firmware.
3. Switch off again.

### The picture is dark or garbled, but the backlight is on

The backlight is the light behind the screen. 
1. Switch on holding {{ key("F2") }}, as in the first check.
2. If Recovery shows a clear picture, the screen works. The fault is then in the installed firmware or its settings. Install the firmware again, as in {{ ref("install/firmware", "Install the firmware") }}.
3. If Recovery is dark or garbled too, the screen's own parts are the suspect: its lines, and its flat cable, the ribbon that joins the screen to the board. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good value is the picture that Recovery draws. It comes from the firmware.

### The screen is dark, but the instrument seems to run

Press {{ key("MODE") }}. You hear small clicks inside the case. A relay is a small switch that a coil moves with an electric current. The clicks are relays changing over, which means the instrument is running its program.

1. Switch on the 1 kHz reference, as in {{ ref("settings/device/power/generator-reference", "1 kHz reference") }}.
2. Connect the good oscilloscope's probe to the instrument's signal terminal, the flat terminal with an opening beside the USB socket. Connect its ground clip to the ground terminal, the round terminal with a hole, on the other side of the signal terminal.
3. Read the scope. A square wave is high for half of each cycle and low for the other half. The reference is a square wave at 1 kHz, at 3.0 V peak to peak with the module at its factory setting. The firmware makes it.
4. If the scope shows the square wave, the processor and the generator run, and the fault is in the screen or its backlight. Checking the backlight needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good values are the firmware's: 1 kHz, half of each cycle high, and 3.0 V. The reference is also the check for this row: a square wave on the terminal shows that the path from the processor to the terminal works.

### One key does nothing, and the others work

1. Press the dead key again, then a key that you know works.
2. If every key does nothing, read the top of the screen. If it says {{ says("USB Remote: hold MENU to exit") }}, the computer controls the instrument over USB, and its keys are not read. Remote is that mode. Hold {{ key("MENU") }} to leave it.
3. If only one key does nothing, its contact on the rubber keypad or its pad on the board is the suspect. Checking that needs the back off, as in {{ ref("faults/board", "On the open board") }}.

The known-good value is the message text that the firmware shows.

### The settings are lost, or the screen says Bad settings archived

The settings are kept in the instrument's storage, a flash chip: a memory that keeps its contents with no power. Check the storage page: {{ menu("Settings", "Device", "Storage") }}.

1. Read the line for External NOR. NOR is one kind of flash memory. On our instrument it reads {{ board.observed.storage_page.external_nor }}. Read the JEDEC line: it is the code that identifies the chip, and ours reads {{ board.observed.storage_page.jedec }}.
2. We read those two figures once, on one instrument. Check them on your own instrument: its storage page should show the same size. The JEDEC code tells you which chip it is.
3. If the storage page is right, the storage works. {{ says("Bad settings archived; defaults written") }} means the instrument could not read its settings file and wrote the defaults. {{ says("Bad settings archived; backup copy restored") }} means it put back the copy it keeps.
4. If the storage page is wrong, or the chip is not found, the chip or the way to it is the suspect. Checking that needs the back off, as in {{ ref("faults/board", "On the open board") }}.

### The computer does not see the instrument

1. Try another USB cable and another port on the computer. Use a cable that carries data, not one that only charges.
2. Switch on holding {{ key("F2") }}. If Recovery shows {{ says("USB DISK AVAILABLE") }}, the processor and the USB connection work.
3. If Recovery shows {{ says("USB DISK START FAILED") }}, install the firmware again, as in {{ ref("install/firmware", "Install the firmware") }}.

The known-good value is the status line that Recovery shows. It comes from the firmware.
