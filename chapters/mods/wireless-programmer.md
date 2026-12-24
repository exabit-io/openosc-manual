{#! sources: src:src/esp32/README.md (the Wireless SWD programmer, "Recover an instrument that cannot start OpenOSC", the GPIO5, GPIO6 and GPIO7 paragraphs); src:src/esp32/main/main.cpp (the standalone start); src:src/esp32/main/swd/dap_limits.hpp (the one check on a command); src:src/esp32/main/portal_page.hpp (Services, the check of the wires); release:v0.24.3; wiki:Installation (the boot block and "this unit's own calibration"); wiki:Memory-and-Flash-Layout; wiki:Mod-ESP32-C3-Wireless-Module (Development Mode; the rule to keep a wired programmer disconnected); board:inside (parts[220]: the NRST print by the coil; traced: nothing joins that pad to the processor) !#}
{#! open: Using the wireless programmer: from the project's pages and the module's source; none of it was run on an instrument of ours. The README's recovery route reads the module's USB console while the wiki forbids a cable in that socket once the module is wired: the two are not reconciled. The sentence on the standalone start not checking the protection level is our reading of main.cpp; the README does not say it. !#}
{% if board.inside is defined %}
**We have not run the programmer, or fitted a module to the board we took apart.** What follows is the project's, from the module's README and its source.
{% else %}
**We have not opened a ZT-703S and have fitted no module to one.** What follows is the project's, from the module's README and its source.
{% endif +%}

### Running it

To run it you need what is not in this book. One is OpenOCD in a version that has the CMSIS-DAP TCP backend: stock 0.12.0 predates it. The others are two files of the project's source tree, at the version of your module, `src/esp32/zt703s-swd.cfg` (named for the ZT-703S and used for both) and `src/esp32/swd_probe.py`. Run both from the top folder of the source. The project's check that the connection works, over Wi-Fi, is this one, for the instrument's own processor:

```
OPENOSC_DAP_HOST=192.168.4.1 openocd -f src/esp32/zt703s-swd.cfg -c 'init; targets; shutdown'
```

Use the address the instrument shows; 192.168.4.1 is the module's own network. When you are done, close the session, then choose {{ says("Power") }} to reconnect the instrument's link:

```
python src/esp32/swd_probe.py --wifi 192.168.4.1 --close
```

If the programmer does not start from the module's web page, open **Services** there again: it shows which check failed. The module first tries at a lower clock speed by itself. The page also shows what the module's chip read on the two wires as it drove each one low and then high: `SWCLK 0/1` and `SWDIO 0/1` are what you expect. A reading of `0/0` or `1/1` says to look at that wire for a short to another wire or for something else driving it. A good reading does not show that the wire reaches the processor.

### What it costs

- **The unit's own calibration.** The first 128 KiB of the processor's memory, the factory block, hold the factory boot code and this unit's own calibration, and OpenOSC never writes there. The module passes on every command OpenOCD sends, with no limit on the addresses (we read this in its source). A wrong write there can ruin the calibration, and only a backup of the same unit restores it. Make that backup first ({{ ref("install/back-to-stock", "Optional: back up the factory block") }}) and keep it on your computer.
- **An open port.** The port accepts any computer that can reach it on the network in use. Whoever joins the module's own network, whose password is the published default until you change it, could rewrite the memory. Change the password first ({{ ref("mods/wireless-first", "The module's first start, on its own") }}), and use the programmer on a network you trust.
- **The other wires.** A wired programmer on the same two leads would drive them against the module. The README and the wiki both say to keep it disconnected. To use one, take the module's TMS and TCK wires off with the cell out. Fix the board in a clamp or on a stand, so that the iron and the pump are the only things in your hands. Heat the joint and draw the solder away with a spring-loaded pump or a woven copper braid made for it. Put the pump or the braid down, heat the joint again with the iron in one hand, and lift the wire out with tweezers in the other while the solder is soft. Then take the iron away and let the joint cool before you touch it: a hot joint burns. When it is cool, connect the programmer's clock to TCK, its data to TMS and its ground to GND.{% if board.inside is defined %} The display side prints a second set of pads, TCK, TMS, GND and 3V. We have not found whether they join the holes. If they do, they are the same wires, and the rule is the same.{% endif +%}

### The module's other wires

Three more are optional. GPIO6 to the processor's reset lead, NRST, lets the module reset it by hardware. GPIO6 is open drain: it only pulls the line low, and lets go to release it. With that wire, the project adds `-c 'reset_config srst_only srst_nogate connect_assert_srst'` to the OpenOCD command. We did not find the processor's NRST on our photographs{% if board.inside is defined %}: the one NRST print on our board is by the coil printed {{ (board.inside.parts | selectattr("id", "equalto", "220") | first).marking }}, and nobody has traced where its pad leads{% endif %}. GPIO5 joined to ground at the module's reset starts its network and a Bluetooth probe without the instrument, for a unit that cannot start OpenOSC. We read in its source that this start does not check the protection level, and the README does not say so. It prints the network name, the password and the pairing PIN on the module's USB console, and the wiki forbids a cable there once the module is wired. They disagree, and we have tried neither. GPIO7 joined to ground at reset enters the module's own recovery, to load its program again.
