{#! fingerprint: 80ae94bc0043d515 !#}
{#! sources: wiki:Settings-Menu; wiki:Mod-ESP32-C3-Wireless-Module; wiki:Hardware-Mods; wiki:Supported-Devices; src:src/ui/settings/catalog.cpp !#}
Opens the panel for the optional ESP32-C3 Wireless Module. The module is a small add-on board, not part of
the instrument. Fitted to the instrument, it adds Wi-Fi and Bluetooth LE remote control, and a file manager
for the drive that you use in a web browser.

::: {.callout .safety}
Fitting the module is a hardware modification: it means opening the instrument and soldering. The wiki warns that
you do it entirely at your own risk, because a mistake can damage the instrument for good.

Always measure the input voltage (VIN) before you connect the module. Never plug a USB cable into the module
while it is connected to the instrument. Do not use the module if you think its 2.4 GHz Wi-Fi or Bluetooth LE
transmissions could interfere with your measurements.

The wiring steps and the other warnings are in the wiki:
[Mod-ESP32-C3-Wireless-Module](https://github.com/bve/OpenOSC/wiki/Mod-ESP32-C3-Wireless-Module).
:::

The panel's own rows are not pictured in this manual.

**When to change it.** Only when the module is fitted to your instrument.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Wireless Module") }} and press {{ key("MENU") }}.

{% if board.id == "zt706s" %}
On the ZT-706S the module has been checked by building its firmware. It has not been tested on hardware.
{% else %}
On the ZT-703S the module has been tested on hardware.
{% endif %}
