{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (step 4 of the C3 steps; the module may sleep until the instrument wakes it); src:src/esp32/README.md (Use from the instrument, lines 74 to 80; Build and install, line 59); src:src/esp32/main/main.cpp (app_main, lines 538 to 543: when the module sleeps at start-up; recoveryRequested, line 52 to 58); src:include/openosc/companion/protocol.hpp (the default password); src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/README.md (Web interface language; the transports; Bluetooth LE); release:v0.24.3; release:v0.24.4 !#}
This is the module's first start, with nothing else connected to it. You have written the file. The module is still
alone, with no wire to the instrument, so the instrument cannot wake it yet. Check the load with what the computer
tells you, as below.

### Why the module stays alone while it is loaded

The sources give a rule for the module's USB socket and not the reason for it:

> Never plug a USB cable into the SuperMini while it is connected to the instrument.
> (`wiki:Mod-ESP32-C3-Wireless-Module`, Wiring)

Our reading of the wiring is this. The module's power pin (3V3 on the C3, and B+ on the S3 board the wiki shows) and its GND pin are wired to
the instrument's own supply and ground, and the instrument's USB port is not isolated from its measurement inputs
(`wiki:USB-and-Remote-Mode`; {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). So a computer plugged
into the module's socket would tie its own supply and ground to the instrument through the module's wires. We have not
measured that. The socket is used only before the wiring, and then the instrument is switched off and disconnected. The
README also says to disconnect the module from the instrument before its USB cable goes in (`src/esp32/README.md`, line 61).

### How you know the load worked

The check that needs nothing but the computer is esptool's own output. It names the chip it found, and it checks what it
wrote. The wiki calls that "verification": its step is "after esptool finishes verification" (`wiki:Mod-ESP32-C3-Wireless-Module`,
step 4). The chip named must be the one your file is for. If esptool names the other chip, the file is for the wrong
module: take the file for your chip from the same release, which the README says each module accepts only
(`src/esp32/README.md`, line 10).

On its own, the module does not start its network. The firmware's start-up sends it back to sleep unless the instrument woke
it, Development Mode was saved, a browser update is being resumed, or GPIO5 is held to ground at reset (`src/esp32/main/main.cpp`,
lines 538 to 543). So a missing network after the load is
what the firmware does, and it is not a failed load. The network is checked later, when the instrument can wake the
module. {% if board.inside is defined %}That is in {{ ref("mods/wireless-switch-on", "Switch on with the module fitted") }}, after
the module is wired.{% else %}We have not wired a module to a ZT-703S, so we give no step for that check on that
instrument.{% endif +%}

{% if board.inside is defined %}When the instrument is awake and the module is wired, the check is this. Open {{ menu("Settings", "Wireless Module") }} and
choose {{ says("Power") }}. Then choose {{ says("Wi-Fi mode") }}, then {{ says("Access point") }}. In access-point mode the {{ says("Network") }} row shows the
name, which is `OpenOSC-` followed by six hexadecimal digits (`src/esp32/README.md`, lines 74 and 75;
`src/esp32/main/main.cpp`, line 338). Those six digits are the last six
of the module's own Wi-Fi address, so the name tells you which module answered. Open `http://openosc.local/` in a
browser. If the name does not resolve, use `http://192.168.4.1/` (lines 75 and 80).{% endif +%}

### Change the password at once

After the full image, the module's network has the password **12345678** (`src/esp32/README.md`, line 75;
`include/openosc/companion/protocol.hpp`). Change it at once, before you use the network for anything else. Anyone who can
join the network can reach the web page, which opens without a login. The steps, and who can reach the module, are in
{{ ref("settings/wireless-module", "Who can reach it") }}. The new password must have 8 to 63 characters
(`src/esp32/main/network_identity.cpp`).

### What the module's web page offers

The page can be read in English, German, Spanish, French, Italian, Russian, Ukrainian or Simplified Chinese: choose in
its header, and the module keeps the choice. The module
files carry **OpenOSC Panel** 0.56.0, a page that controls the instrument: turn on
{{ says("Wi-Fi SCPI") }} under {{ says("Wi-Fi options") }} on the instrument, then open **OpenOSC Panel** in the web
page. Your own programs reach the remote commands at TCP port 5025 of the {{ says("IPv4 address") }}. The module's name on
the network, `openosc`, can be changed in the web page too ({{ ref("settings/wireless-module", "Wireless Module") }}).

**Bluetooth LE** stays off until you turn it on under {{ says("Bluetooth") }}, and the module keeps that choice too.
Pairing asks for the {{ says("BLE PIN") }}.

### Sleep and waking

The module sleeps when it is idle. The setting {{ says("Sleep when idle") }} offers {{ says("Never") }}, 1, 5, 15 or 30 minutes, and the default is
15 minutes. The countdown starts again after the last client disconnects, or after an action in the Wireless Module menu.
A device joined to the access point, a Bluetooth LE link, or an open SCPI or web connection keeps the module awake
(`src/esp32/README.md`, line 78).

To wake it, use the instrument: open {{ menu("Settings", "Wireless Module") }} and choose {{ says("Power") }} (`src/esp32/README.md`, line 74). The
project's wiki says the same: the module may go to sleep and disappear from USB until the instrument wakes it
(`wiki:Mod-ESP32-C3-Wireless-Module`, step 4).

### When nothing appears

- The computer shows no serial port after the BOOT and RESET steps. Check that the cable carries data, not power only
  (`wiki:Mod-ESP32-C3-Wireless-Module`, What you need). Then repeat the BOOT and RESET steps and run esptool again.
- esptool names a chip other than your file's. Stop, and take the file for your chip from the release. The module refuses
  a file built for the other chip (`src/esp32/README.md`, line 10).
{% if board.inside is defined %}- The instrument is awake, but the Network row shows no name. Check that {{ says("Power") }} is on in the Wireless Module panel,
  and that {{ says("Wi-Fi mode") }} is set to {{ says("Access point") }} (`src/esp32/README.md`, lines 74 and 75).
{% endif +%}- Nothing appears on the computer, with the module alone and the USB cable in. That is most likely the sleep described
  above, and not a fault: the module wakes from the instrument, once it is wired.
