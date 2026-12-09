{#! fingerprint: 80ae94bc0043d515 !#}
{#! open: Wireless Module: no picture of its panel or of the status-bar icon (they need a module). Described from src/application/companion/menu.cpp, wireless_glyph.hpp and src/esp32/README.md. !#}
{#! open: Wireless Module on the ZT-706S: the module's wiki page says it works; wiki:Supported-Devices still says build checked. Which is current is not stated. !#}
{#! sources: wiki:Settings-Menu; wiki:Mod-ESP32-C3-Wireless-Module; wiki:Hardware-Mods; wiki:Supported-Devices; src:src/ui/settings/catalog.cpp; src:src/application/companion/menu.cpp; src:include/openosc/companion/wireless_glyph.hpp; src:include/openosc/companion/signal_levels.hpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; src:src/esp32/README.md; locales/en.json; release:v0.23.19; zoyi:Safety Instructions (both manuals, "front or rear cover open") !#}
Opens the panel for the optional Wireless Module. The module is a small add-on board, an ESP32-C3 or ESP32-S3
SuperMini, and is not part of the instrument. Fitted to the instrument, it adds Wi-Fi and Bluetooth LE remote
control, and a file manager for the drive that you use in a web browser.

**This page starts from a module that is already fitted.** Fitting one is a separate hardware modification, which
this manual does not teach. If no module is fitted to your instrument, stop here. For a person qualified for that
work, the wiki page is
[Mod-ESP32-C3-Wireless-Module](https://github.com/bve/OpenOSC/wiki/Mod-ESP32-C3-Wireless-Module).

::: {.callout .safety}
Do not use the instrument with the front or back cover open. Never plug a USB cable into the module's own socket while
the module is connected to the instrument. Do not use the module if you think its 2.4 GHz Wi-Fi or Bluetooth LE
transmissions could interfere with your measurements.
:::

The panel's own rows are not pictured in this manual. It is a long list: {{ key("↓") }} moves down it.

**When to change it.** Only when the module is fitted to your instrument.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Wireless Module") }} and press {{ key("MENU") }}.
3. Choose {{ says("Power") }} to switch the module on.

**Who can reach it.** Check these before you use a fitted module.

- The panel's {{ says("Network") }}, {{ says("IPv4 address") }} and {{ says("AP password") }} rows, near the end of the
  list, show how to reach it.
- After a first installation the module's own network has the password `12345678`. Change it in the module's web
  page with **Save AP password**: 8 to 63 characters.
- The web page opens without a login. Whoever is on the same network can use it, including its file manager.
- To switch both radios off, choose {{ says("Power") }} again. This does not work while the module's Development
  Mode is on: see the wiki page.

**At the next start.** If you switched the module on, and did not switch it off with {{ says("Power") }}, the
instrument switches it on again at the next start, in the same Wi-Fi mode.

**The icon in the status bar.** Once a module has answered the instrument, a small wireless icon appears near the
battery, on the oscilloscope and the multimeter screens. It shows what the module's Wi-Fi is doing:

- **dim:** not connected, for example because the module or its Wi-Fi is off;
- **with faint arcs:** joining a network, or looking for one;
- **bright:** connected to a network, or running its own network for other devices to join.

Bluetooth does not light the icon.

**Signal strength.** The panel shows {{ says("Wi-Fi RSSI") }} and {{ says("BLE RSSI") }}, the strength of the
radio signal received, in dBm, with a word: {{ says("Good") }}, {{ says("Fair") }} or {{ says("Weak") }}. The
numbers are negative, and one closer to zero is stronger. When the module runs its own network, the Wi-Fi row
reads {{ says("Min. client RSSI") }} instead: the weakest of the devices joined to it.

**What the project reports for the {{ board.label }}**, chip by chip:

{% if board.id == "zt706s" %}
- **ESP32-C3:** its list of supported devices says build checked, not hardware tested. The module's wiki page says
  that it works.
- **ESP32-S3:** the release note for v0.23.19 and the wiki page say that it works. Neither names a hardware test.
{% else %}
- **ESP32-C3:** its list of supported devices says hardware tested, and the release note for v0.23.19 reports a test.
- **ESP32-S3:** the release note for v0.23.19 and the wiki page say that it works. Neither names a hardware test.
{% endif %}
