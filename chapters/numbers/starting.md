{#! sources: circuits/sketches/program_loop (the sketch on D9, NOT RUN); course/datasheets.yml (optiboot: the Uno's loader, Optiboot, from its own source and Makefile in the Arduino AVR Boards 1.8.8 package, with each figure's line; atmega328p: the watchdog time-out at 5.0 V, Table 10-3, printed page 48); course/examples.yml (loader-wait: the wait from the release of the reset to the sketch's first edge, worked from those figures); the Arduino AVR Boards 1.8.8 package: boards.txt (line 100, the Uno's loader image; lines 223 and 238, the Nano's two loaders) and bootloaders/optiboot/optiboot_atmega328.lst (the listing of the shipped Uno image: its flash code and its timer count); this manual: practice/sketches (loading a sketch), safety/usb-not-isolated (the board comes off the computer before a probe goes on), scope-trigger/edge (the edge trigger), mods/wireless-load (the instrument's own loader) !#}
{% set w = ex("loader-wait") %}
### A loader runs first

After a reset the processor starts at the bottom of its memory. On the Uno that is a small program, the bootloader, and it runs before the sketch. It is the kit's own example of a program that starts another: when the computer uploads a sketch, it sends a reset, the bootloader takes the new sketch over the serial line and writes it into the program memory, and then it hands over to the sketch. If nothing arrives, it hands over to the sketch already there. The sketch never sees the loader, and the loader can be replaced without the sketch knowing.

### The loader's wait

The Uno's bootloader is Optiboot, as the Arduino AVR Boards package 1.8.8 ships it: the image for the Uno is optiboot_atmega328.hex, which the package's boards.txt names for the Uno (line 100). Its listing shows the flash code and the timer count of the flags its Makefile sets, so the image is the one the figures below describe.

After a press of the reset button, the loader flashes the board's LED six times, each flash {{ w.flash }} ({{ w.ticks }} Timer 1 ticks at a prescaler of 1024). That is {{ w.start }} in all. Then it waits for a host with its watchdog set to {{ w.watchdog }}. No character arrives, so the watchdog runs out and resets the chip. A watchdog reset is not a button press, so the loader hands over at once, and the sketch's first edge comes about {{ w.total }} after the release.

The watchdog's {{ w.watchdog }} is the chip's own figure: its datasheet gives 1.0 s typical at 5.0 V for this setting, on printed page 48. The loader's comment beside the setting says 500 ms; that comment is out of date, and the setting is the one that runs.

{{ figure("numbers-starting-timeline", "The loader's wait on one time line from the release of the reset: the LED's flashes, the watchdog's second in which the loader waits for a host, and the sketch's first edge. Worked from the loader's source and the chip's sheet, not measured.") }}

This is the figure for Optiboot. Many Nano boards carry an older loader, ATmegaBOOT, which the Arduino tools offer as the Nano's Old Bootloader option, and it waits a different time. This section does not time it. The measurement below tells a reader which loader their board has: a first edge near {{ w.total }} is Optiboot's wait.

### Measure it

This section is NOT RUN: we have not measured it on a board. Load program_loop from the computer as {{ ref("practice/sketches", "Load a sketch") }} says. Then take the board off the computer, connect a USB power bank to its USB socket, and only then clip the probes, as {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} asks. Clip channel 1 on the pin marked RESET, channel 2 on D9, and the ground clip on GND.

1. Set the time per division to {{ w.span }}, which holds the whole wait in ten divisions. Set channel 1 to trigger on its rising edge in single mode, as {{ ref("scope-trigger/edge", "The edge trigger") }} describes, so that the release starts the trace.
2. Press the reset button, hold it for a moment, and let it go. Put one cursor on the rising edge of channel 1 at the release, and the other on the first rising edge of channel 2.
3. Read the time between the cursors. That is the loader's wait. Count the board's LED flashes by eye: six of them, before the sketch starts.

**Check.** The wait should be about {{ w.total }}. The reading differs from that by the watchdog's tolerance, which the chip's sheet does not give us, so no closer agreement is claimed. If the first edge comes earlier than {{ w.start }}, the sketch did not start after the watchdog: check that program_loop is the sketch on the board and that the reset was pressed, and write the reading down.

### In the instrument

{% if board.inside is defined %}The instrument's wireless module has a loader of its own, which the first team describes ({{ ref("mods/wireless-load", "The loader") }}). This section does not describe it.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
