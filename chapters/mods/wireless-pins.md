{#! sources: src:src/esp32/README.md (the wiring and link paragraphs, the Wireless SWD programmer, "Recover an instrument that cannot start OpenOSC"; "Ordinary companion functions use GPIO and support RDP1. The Wireless SWD menu item appears only on RDP0 development units."); src:src/application/companion/uart.cpp (Uart::open, Uart::close, debugAllowed); src:src/application/companion/menu.cpp (the panel's rows, built once); src:src/application/companion/link.cpp (the request that is refused); src:src/esp32/main/network.cpp (Development Mode is cleared when the level is not 0); src:src/esp32/main/main.cpp (the standalone start); src:include/openosc/companion/uart.hpp; src:include/openosc/companion/protocol.hpp (Baud, StopBits); the drawing: tools/wireless.py "link" with its cites; locales/en.json; wiki:Mod-ESP32-C3-Wireless-Module (Development Mode); wiki:Installation (the boot block and "this unit's own calibration"); wiki:Memory-and-Flash-Layout; board:inside (measured.wireless_swd_row) !#}
{#! open: What the module does with the two leads: from the firmware's source and the project's pages; none of it was run on an instrument of ours. Whether a retail ZT-706S is at readout protection level 0 is not stated by any source. The README's recovery route reads the module's USB console while the wiki forbids a cable in that socket once the module is wired: the two are not reconciled. The sentence on the standalone start not checking the protection level is our reading of main.cpp; the README does not say it. !#}
{% set m = board.inside.measured if board.inside is defined else none %}
{% if board.inside is defined %}
**We have not fitted a module, so what follows comes from the firmware's source and the project's pages.**
{% else %}
**We have not opened a ZT-703S and have fitted no module to one.** What follows comes from the firmware's source and the project's pages. The two leads are the same on the ZT-703S and the ZT-706S.
{% endif +%}

The module uses two leads of the processor, PA13 and PA14, and gives them two jobs, one at a time.

::: {.callout .jargon}
The **programming interface** of the processor is a pair of wires built into it, called SWD (serial wire debug). A programmer joined to them can stop the processor, read and write its memory, including the flash that holds the firmware, and start it again. The wires are SWDIO, for data, and SWCLK, for the clock. The wiki names the two pads TMS and TCK, the names of the same wires in an older, wider interface, JTAG.
:::

### Job one: the link

Every module uses the two wires as a **serial link**: bits sent one after another, one wire for each direction. The instrument sends on SWCLK, the lead PA14, which idles low; a high pulse on it wakes a sleeping module. The module sends on SWDIO, the lead PA13, and keeps it as an input before the first hello and while asleep.

After each wake the link starts at 500 000 baud, with 8 data bits, no parity and 2 stop bits. Both sides then agree on a speed of up to 4 000 000 baud and step down when replies are missed. The processor has no serial port on these two leads, so the instrument runs the link itself, with two timers and a DMA unit, a part that moves data without the processor's help. While the link is open it drives PA14 low and sets PA13 as an input with a pull-up, a setting that holds a lead high while nothing drives it, so PA13 rests high; when it closes it gives the leads back to the programming interface, PA13 with a pull-up and PA14 with a pull-down. Over the link the module relays remote control, the file manager, the time and the settings.

{{ wireless("link", "The link on the leads PA14 and PA13, drawn from the firmware's source and the project's README for the module. It shows the link only: the programmer, below, uses the same two leads at other times. We have not fitted a module, so none of this was seen on an instrument of ours.") }}

### Job two: the programmer

The module can also act as a wireless programmer. A program on a computer, OpenOCD, can then stop the processor, read and write its memory, set breakpoints (places where it stops by itself), reset it, and program and verify its flash. The module speaks the standard language for this, CMSIS-DAP, over Wi-Fi on TCP port 4441 or over Bluetooth LE through a small bridge program. To do it the module takes the two leads from the link. While it holds them, remote control and the web page pause.

::: {.callout .jargon}
**Readout protection** is a setting of the processor that decides what the outside may read or change in its memory. At level 0 nothing is restricted; at higher levels the processor restricts it. The project calls a unit at level 0 RDP0 and one at level 1 RDP1.
:::

The link's own jobs work at both levels. **Does your instrument offer the programmer?** Only at level 0. The instrument tests the level, and the module reads it again before it opens its port. In the firmware's source the panel is built once, the first time you open it after the instrument starts. If the level is not 0 it has one row fewer: the last, {{ says("Development") }}, which opens a page with {{ says("Development Mode") }} and {{ says("Wireless SWD") }}. Open {{ menu("Settings", "Wireless Module") }} and look. That row means level 0. Without it the module works as a link only.

Two things can mislead you. While the module is not on, you can still open the pages under {{ says("Wi-Fi options") }}, {{ says("Bluetooth") }}, {{ says("Time") }} and {{ says("Development") }}, but apart from {{ says("Power") }} and the rows about time, a row is only a line of text: pressing it does nothing. And the foot notice {{ says("Disconnect SWD debugger before enabling") }} shows while the module is not on and has nothing else to report. It is not a test for a debugger.

{% if m is not none %}
{% if m.wireless_swd_row is not none %}
On ours, {{ says("Wireless SWD") }} {{ "was" if m.wireless_swd_row else "was not" }} in the menu. No source says whether a retail ZT-706S is at level 0.
{% else %}
We have not looked on ours, and no source says whether a retail ZT-706S is at level 0.
{% endif %}
{% else %}
No source says whether a retail ZT-703S is at level 0.
{% endif +%}

### Development Mode

A unit at level 0 has one more setting, **Development Mode**. It is off by default and is kept on the module. Turn it on with {{ says("Development Mode") }} under {{ menu("Settings", "Wireless Module") }}, {{ says("Development") }}, or under Services in the module's web page. The web page can do it only while the instrument has confirmed level 0.

With it on, the module starts Wi-Fi as soon as it has power. It joins the saved network, or makes its own if none is saved. It skips the idle sleep, and it ignores {{ says("Power") }} when you choose it off: the instrument then shows {{ says("Development Mode keeps power on") }}. The web page stays available while the instrument restarts; afterwards choose {{ says("Power") }} to reconnect the link. When the instrument is in Recovery, or the link is disconnected, the web page can start the programmer itself, under Services. The module reads the level before it opens the port. If the instrument ever reports a level other than 0, the module clears the setting (we read this in its source). Turn it off to get manual and idle sleep back.
