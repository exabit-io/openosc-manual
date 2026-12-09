{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the rule to measure first; "Switch off the instrument before making the connections"; "Never plug a USB cable into the SuperMini while it is connected to the instrument"; "short insulated wires, clean solder joints and covered component leads"; the page's first block on running on battery with every USB cable unplugged); src:src/esp32/README.md (wiring); src:src/application/companion/link.cpp (the notices at start, read to the end of the function that sets each); src:src/application/companion/uart.cpp (Uart::open, the three ways it can refuse); src:src/application/companion/menu.cpp (the Power row and its states); locales/en.json; board:inside (case, cell, measured); board:observed.probe_reference !#}
{#! open: Solder the module in: not done on any instrument of ours. The order of the joints, the insulating tape under the module, the readings before and after, and the way to try the module in place are ours. The wiki gives the wiring, the measure-first rule, the USB rule and the advice on short insulated wires, and nothing on mounting, insulation or whether the back closes. We do not know whether the back closes over a module. The reason we give for the USB rule is ours: the wiki gives none. !#}
This is the work itself, and we have not done it. The wiring is the project's ({{ ref("mods/wireless-wires", "The four connections, and what you need") }}). The order and the checks are ours. First find and name the four holes ({{ ref("mods/wireless-holes", "The four holes for the module") }}) and decide the supply ({{ ref("mods/wireless-supply", "What the supply hole carries") }}).

### Before you open the case

Take a reading now and write it down. With the instrument closed, its cell in and no module fitted, put a probe on the instrument's own test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}) and read its frequency and its peak-to-peak height. One ZT-706S's readouts gave {{ board.observed.probe_reference.readout_frequency }} and {{ board.observed.probe_reference.readout_peak_to_peak }}, with the probe switch at {{ board.observed.probe_reference.probe_switch }} and the channel set to match. Yours is the standard for the check at the end.

### Before the iron is hot

Switch the instrument off ({{ ref("tour/power", "Switching on and off") }}), take out the USB cable, take off the leads and probes, open the back ({{ ref("opening/back", "Open the back, and close it again") }}) and take the cell out ({{ ref("opening/cell", "Take the cell out") }}). The holes lie beside the cell holder. A hot tip, a drop of solder or a slipped wire that touches the holder's contacts shorts a lithium cell, and a shorted cell heats up. With the cell out nothing here can. It goes in last.

Load the module first, by its own USB socket, and finish before any wire is soldered ({{ ref("mods/wireless-load", "Load the module before it is wired") }}). The wiki says never to plug a USB cable into the module while it is connected to the instrument, and gives no reason. A reason we can see, which is ours, is that the cable would join the instrument's ground to your computer's and feed the module a second supply.

### Try it in place first

With nothing soldered, hold the module over the holes as you mean to fit it. The wiki gives no mounting and no insulation; its photograph of an ESP32-S3 on a ZT-706S shows the module lying over the holes. Look at what is under it: parts with bare metal, and the sixteen-lead parts beside the upper box. A strip of insulating tape that withstands soldering heat, laid on the board under the module, keeps its underside off them. That is our suggestion. Then lay the back half over the module, without its screws. We do not know whether the back closes over a fitted module, and no source says. With the cell out, finding out costs nothing.

### Take the first readings

With the cell out, measure four pairs of holes: VIN to GND, TMS to GND, TCK to GND and TMS to TCK. Read each in ohms and with the continuity beep, and write them down. You will take them again after the joints.

### Make the joints

::: {.callout .jargon}
A **joint** is a soldered connection. A **bridge** is a blob of solder that joins two neighbours that should not touch.
:::

Join in this order: ground, the two signal wires, and the supply last. The order is ours: the module is then never powered through a signal wire. Use short wires with insulation, as the wiki advises for its wiring of the ZT-703S's buzzer. For each joint, touch the iron's tip to the hole and the wire together, feed solder to the joint and not to the tip, take the solder away and then the iron, and hold still until it sets shiny. A dull, grainy joint is poor: heat it again. Which module pad goes to which hole is the table in {{ ref("mods/wireless-wires", "The four connections, and what you need") }}, with the holes as you named them. The holes are only a few millimetres apart, and by the print's order VIN lies beside GND. A bridge between them is a short across the supply.

### Check before the cell goes in

Take the same four readings again, the same way. A pair that has fallen to nearly zero ohms, or beeps where it did not, has a bridge or a wire in the wrong hole: find it and heat it again. A small change is expected, because the module has parts of its own across its supply. A fall to nothing is not.

### First switch-on

Put the cell in last and leave the back off. Keep to the conditions of {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable. Switch the instrument on, choose {{ menu("Settings", "Wireless Module") }}, then {{ says("Power") }}. We read the firmware to see what follows. The notice {{ says("Waking the companion") }} shows and the row reads {{ says("Starting") }}. When the module answers its first message the row reads {{ says("On") }} and the notice clears. Then choose {{ says("Wi-Fi mode") }}, then {{ says("Access point") }}: the {{ says("Network") }} and {{ says("IPv4 address") }} rows fill, and the module's own network, named OpenOSC- and six characters, appears on a phone or a computer. That is a second way to know it is running, and the place to change its password at once ({{ ref("mods/wireless-first", "The module's first start, on its own") }}).

- {{ says("No reply") }} with the notice {{ says("Companion link timed out") }}: nothing answered the first message. Switch off, take the cell out and check in this order: ground, the two signal joints, then the supply, with volts at the module's supply pad while the instrument is on.
- {{ says("Companion pins or clock unavailable") }}: the instrument could not take its two leads. In its source this happens when something already owns the link, when a debugger has switched on the processor's debug, or when the clock line is held high, which a wired programmer still attached may do.
- The foot notice {{ says("Disconnect SWD debugger before enabling") }} shows whenever the link is not On. It does not mean a debugger is attached.

If the module, the board or the cell smells hot or feels hot, hold the red key until the instrument is off and take the cell out. A cell that is hot now has to cool before you touch it: {{ ref("opening/cell-damaged", "A damaged cell") }}.

### Check that it still measures as before

Close the back ({{ ref("opening/back", "Open the back, and close it again") }}). Read the test signal again with the same probe and settings: first with the module's {{ says("Power") }} off, then with Wi-Fi joined and the module idle. Both should agree with your reading from before the fit, to within the spread you see between two reads of the same signal. A change only with Wi-Fi joined says the module is disturbing the measurement. We have done this on no instrument.
