{#! sources: circuits/sketches/program_loop (the sketch on D9, NOT RUN); course/datasheets.yml (optiboot: the Uno's loader, Optiboot, from its source and Makefile in the Arduino AVR Boards 1.8.8 package, each figure with its line; atmega328p: the watchdog time-out, Table 11-2, the start-up delay after reset, Table 9-4, and the delay after a watchdog reset, Section 11.6, all from DS40002061A (2018), each with its printed page); course/examples.yml (loader-wait: the wait from the release of the reset to the sketch's first edge, worked from those figures); the Arduino AVR Boards 1.8.8 package: boards.txt (line 95, the Uno's low fuses; line 100, the Uno's loader image; lines 223 and 238, the Nano's two loaders) and bootloaders/optiboot/optiboot_atmega328.lst (the listing of the shipped Uno image: its flash code and its timer count); this manual: practice/sketches (loading a sketch), safety/usb-not-isolated (the board comes off the computer before a probe goes on), scope-trigger/edge (the edge trigger), mods/wireless-load (the optional wireless module) !#}
{% set w = ex("loader-wait") %}
### A loader runs first

After a reset the processor starts at the bottom of its memory. On the Uno that is a small program, the bootloader, and it runs before the sketch. It is the kit's own example of a program that starts another: when the computer uploads a sketch, it sends a reset, the bootloader takes the new sketch over the serial line and writes it into the program memory, and then it hands over to the sketch. If nothing arrives, it hands over to the sketch already there. The sketch never sees the loader, and the loader can be replaced without the sketch knowing.

### The loader's wait

The Uno's bootloader is Optiboot, as the Arduino AVR Boards package 1.8.8 ships it for the Uno. Its image is optiboot_atmega328.hex, which the package's boards.txt names for the Uno. The image's listing shows the flash code and the timer count that the flags of its Makefile give: a Timer 1 prescaler of {{ w.prescaler }}, and {{ w.flashes }} flashes.

The wait from the release of the reset runs in four steps. The chip waits its start-up delay, {{ w.delay }}, which the sheet gives for the crystal setting the Uno's fuses select. The loader then toggles the board's LED {{ w.toggles }} times, {{ w.flash }} apart: {{ w.flashes }} flashes, {{ w.start }} in all, so the flashes end {{ w.flashes_end }} after the release. The loader waits for a host with its watchdog set to {{ w.watchdog }}. No character arrives, so the watchdog resets the chip at {{ w.reset_at }}. The chip waits its delay again, because a watchdog reset is followed by the same delay, and the loader hands over at once, since a watchdog reset is not a button press. The sketch's first edge comes {{ w.total }} after the release.

{{ figure("numbers-starting-timeline", "The loader's wait on one time line from the release of the reset: the chip's delay, the LED's six toggles, the watchdog's second in which the loader waits for a host, the watchdog reset and its delay, and the sketch's first edge. Worked from the sheets and the loader's source, not measured.") }}

The chip's figures are typical: the watchdog's {{ w.watchdog }} is the sheet's typical time-out at 5.0 V, and the delay is the sheet's figure at 5.0 V. The loader's comment beside its watchdog setting says 500 ms; that comment is out of date, and the setting is the one that runs.

This is the figure for Optiboot. Many Nano boards carry an older loader, ATmegaBOOT, which the Arduino tools offer as the Nano's Old Bootloader option, and it waits a different time. This section does not time it. The measurement below tells a reader which loader their board has: a first edge near {{ w.total }} is Optiboot's wait.

### Measure it

This section is NOT RUN: we have not measured it on a board. Load program_loop from the computer as {{ ref("practice/sketches", "Load a sketch") }} says. Then take the board off the computer, connect a USB power bank to its USB socket, and only then clip the probes, as {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} asks. Clip channel 1 on the pin marked RESET, channel 2 on D9, and the ground clip on GND.

1. Set the time per division to {{ w.span }}, which holds the whole wait in ten divisions. Set both channels to 2 V per division, with the trigger level in the middle of the screen, so that the 0 to 5 V swing of each pin fits. Set channel 1 to trigger on its rising edge in single mode, as {{ ref("scope-trigger/edge", "The edge trigger") }} describes, so that the release starts the trace.
2. Press the reset button, hold it for a moment, and let it go. Put one cursor on the rising edge of channel 1 at the release, and the other on the first rising edge of channel 2.
3. Read the time between the cursors. That is the loader's wait. Count the board's LED flashes by eye: {{ w.flashes }} of them, before the sketch starts.

**Check.** The wait should be about {{ w.total }}: two start-up delays of {{ w.delay }}, the {{ w.flashes }} flashes ({{ w.start }}) and the watchdog's {{ w.watchdog }}. The sheet's figures are typical, so the reading may differ from that by their tolerances, which the sheet gives only as typical. If the first edge comes earlier than {{ w.start }}, the sketch did not start after the watchdog: check that program_loop is the sketch on the board and that the reset was pressed, and write the reading down.

### In the instrument

The optional wireless module, which the first team describes for both instruments ({{ ref("mods/wireless-load", "The optional wireless module") }}), has its own chip and its own start-up. This section does not describe either.

**Read more.** {{ book() }}.
