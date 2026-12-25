{#! fingerprint: 80ae94bc0043d515 !#}
{#! open: Wireless Module: no picture of its panel or of the status-bar icon (they need a module). Described from src/application/companion/menu.cpp, wireless_glyph.hpp and src/esp32/README.md. !#}
{#! open: Wireless Module keyboard, Time zone, Local time and the status icon after a power toggle: no picture, and none was tried with a module. Described from src/ui/editors/text_keyboard.cpp, src/ui/property_panel.cpp, src/application/companion/menu.cpp, time_zone.hpp and wireless_glyph.hpp. !#}
{#! open: Wireless Module Bluetooth pairing and the steadier BLE signal figure: from src/esp32/main/bluetooth.cpp and src/esp32/README.md; not tried with a module. !#}
{#! open: Wireless Module on the ZT-706S: the module's wiki page says it works; wiki:Supported-Devices still says build checked. Which is current is not stated. !#}
{#! sources: wiki:Settings-Menu; wiki:Mod-ESP32-C3-Wireless-Module; wiki:Hardware-Mods; wiki:Supported-Devices; src:src/ui/settings/catalog.cpp; src:src/application/companion/menu.cpp; src:include/openosc/companion/wireless_glyph.hpp; src:include/openosc/companion/signal_levels.hpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; src:src/esp32/README.md; src:include/openosc/companion/time_zone.hpp; src:src/ui/editors/text_keyboard.cpp; src:src/ui/property_panel.cpp; src:src/storage/fat_time.cpp; src:src/esp32/main/bluetooth.cpp; src:src/esp32/main/portal_page.hpp (Hostname, Wi-Fi roaming); src:src/esp32/main/hostname.hpp; src:src/esp32/main/network.cpp (the network is joined again after a new name); release:v0.24.4; locales/en.json; release:v0.23.19; release:v0.23.20; zoyi:Safety Instructions (both manuals, "front or rear cover open") !#}
Opens the panel for the optional Wireless Module. The module is a small add-on board, an ESP32-C3 or ESP32-S3
SuperMini, and is not part of the instrument. Fitted to the instrument, it adds Wi-Fi and Bluetooth LE remote
control, and a file manager for the drive that you use in a web browser.

**This page starts from a module that is already fitted.** Fitting one is a hardware modification, and {{ ref("mods/wireless", "The Wireless Module: what it takes") }} says what it takes, what each step rests on, and what can go wrong. If no module is fitted to your instrument, stop here.

::: {.callout .safety}
Do not use the instrument with the front or back cover open. Never plug a USB cable into the module's own socket while
the module is connected to the instrument. Do not use the module if you think its 2.4 GHz Wi-Fi or Bluetooth LE
transmissions could interfere with your measurements.
:::

The panel's rows are not pictured in this manual. The main page has the power, Wi-Fi and address rows. The rest are in groups, which {{ key("MENU") }} opens.

**When to change it.** Only when the module is fitted to your instrument.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Wireless Module") }} and press {{ key("MENU") }}.
3. Choose {{ says("Power") }} to switch the module on.

**Who can reach it.** Check these before you use a fitted module.

- The {{ says("Network") }} and {{ says("IPv4 address") }} rows, on the main page, show how to reach it. The
  {{ says("AP password") }} row is in the Wi-Fi options group.
- After a first installation the module's own network has the password `12345678`. Change it in the module's web
  page with **Save password**: 8 to 63 characters.
- The web page opens without a login. Whoever is on the same network can use it, including its file manager.
- To switch both radios off, choose {{ says("Power") }} again. This does not work while the module's Development Mode is on: {{ ref("mods/wireless-pins", "Development Mode") }} says what that mode is for.

**Joining your own network.**

1. Choose {{ says("Find Wi-Fi networks") }} and press {{ key("MENU") }}, then choose your network in the list.
2. For a network with a password, a keyboard opens. The arrows move the frame, and {{ key("MENU") }} types the
   framed key. {{ key("F1") }} switches between small letters and capitals, {{ key("F2") }} shows the symbols,
   {{ key("F3") }} deletes the last character and {{ key("F4") }} goes back to the networks. The bottom row has
   {{ says("Space") }} and {{ says("Connect") }}.
3. Move the frame to {{ says("Connect") }} on the bottom row and press {{ key("MENU") }}. A password of fewer than
   8 characters is refused with {{ says("Use at least 8 characters") }}.

The field shows the last character you typed and hides the others. A network without a password is joined as soon
as you choose it. On such a network, anyone nearby can join and reach the module's web page.

**The module's name.** In the module's web page, under **Wi-Fi**, **Hostname** changes the name `openosc` in
`http://openosc.local/`, which a router lists too. Type 1 to 32 letters, digits or hyphens, with no hyphen first or last,
and not a number alone. Then press **Save hostname**. The page now opens at the new name followed by `.local`. A module on
your own network joins it again at once, so the connection drops for a moment. If the new name does not open, use the
number in the {{ says("IPv4 address") }} row.

**Roaming.** A module on your own network, whose signal stays weak, moves to a stronger access point of the same network. A
connection can drop as it does. It is on until you stop it: under **Wi-Fi roaming** in the same page, set **Automatic
roaming** to Off, then press **Save**. We have tried neither the name nor the roaming, and the author of OpenOSC, with one
access point, asks for reports on roaming.

**Switching it on again.** If you switched the module on, and did not switch it off with {{ says("Power") }}, the
instrument switches it on again at the next start. Then, and also when you switch it on with {{ says("Power") }}
yourself, the instrument asks the module for the last Wi-Fi mode you set from it, {{ says("Off") }} included.

**The icon in the status bar.** Once a module has answered the instrument, a small wireless icon appears near the
battery, on the oscilloscope, the multimeter and the generator screens, while the module is switched on. There is no icon while it
is switched off. The icon shows what the module's Wi-Fi is doing:

- **dim:** not connected, for example because Wi-Fi is off, or the module is starting, stopping or not answering;
- **with faint arcs:** joining a network, or looking for one;
- **bright:** connected to a network, or running its own network for other devices to join.

Bluetooth does not light the icon.

**Signal strength.** The Wi-Fi options group shows {{ says("Wi-Fi RSSI") }}, and the Bluetooth group shows {{ says("BLE RSSI") }}, the strength of the
radio signal received, in dBm, with a word: {{ says("Good") }}, {{ says("Fair") }} or {{ says("Weak") }}. The
numbers are negative, and one closer to zero is stronger. When the module runs its own network, the Wi-Fi row
reads {{ says("Min. client RSSI") }} instead: the weakest of the devices joined to it. The Bluetooth figure is the
middle value of its last five readings, so one odd reading does not move it.

**Bluetooth pairing.** A computer or phone that is already paired connects again without the PIN. If you removed the
module from that device's list, the module still keeps its copy of the pairing. To pair again, switch
{{ says("Bluetooth LE") }} off and on again in the Bluetooth group, then pair within one minute with the {{ says("BLE PIN") }}, which is in that group too.
Each off and on allows one attempt.

**The module has its own program.** The hostname, the roaming, the steadier Bluetooth figure and the pairing behaviour
above are in it, and updating the instrument does not change it. The release has files for the module, with `ESP32` in
their names. {{ ref("mods/wireless-load", "Load the module before it is wired") }} says how to load a new
module and how to update a fitted one.

**The time of day.** {{ says("Time zone") }}, in the {{ says("Time") }} group, sets how far your local time is from UTC,
the world's reference time. Open the group, choose {{ says("Time zone") }} and press {{ key("MENU") }}, then choose the offset with {{ key("↑") }} and {{ key("↓") }}, and
press {{ key("MENU") }} again. The offsets run from UTC-12:00 to UTC+14:00, in half and quarter hours too. It does not change itself for summer time: change it when your clocks change. It is the instrument's own
setting: you can set it with the module off, and it is saved with your settings.

The {{ says("UTC") }} and {{ says("Local time") }} rows, also in the Time group, show the time, or {{ says("Unsynced") }} while the instrument
has none. It takes the time from the module, which learns it from a network it has joined, or from a browser on its
web page when it runs its own network. {{ says("Sync time") }} asks for it again. The instrument has the time until you
switch it off. New files on the drive carry the local date and time from then on; before it has the time, they have
no date set.

### What the project reports for the {{ board.label }} {.checks}

Chip by chip:

{% if board.id == "zt706s" %}
- **ESP32-C3:** its list of supported devices says build checked, not hardware tested. The module's wiki page says
  that it works.
- **ESP32-S3:** the release note for v0.23.19 and the wiki page say that it works. Neither names a hardware test.

The release note for v{{ version }} reports a test on a ZT-703S with an ESP32-C3, and offline checks for both models.
{% else %}
- **ESP32-C3:** its list of supported devices says hardware tested, and the release note for v{{ version }} reports a
  test.
- **ESP32-S3:** the release note for v0.23.19 and the wiki page say that it works. Neither names a hardware test.
{% endif %}
