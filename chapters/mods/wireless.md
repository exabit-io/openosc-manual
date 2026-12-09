{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the page as it stood on 7 December 2026, its last change); wiki:Hardware-Mods; wiki:Supported-Devices; src:src/esp32/README.md; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; release:v0.23.19 (the note on the ESP32-S3); release:v0.23.20 (the note on the test); board:inside (the print on the pads) !#}
{#! open: Wireless Module: nothing in this section was done on an instrument of ours. The four connections are the project's two tables. The ZT-706S column rests on the wiki and the README alone, and on one photograph in the wiki of an ESP32-S3 on a ZT-706S marked V2.7, which we do not print. No source says which of the two chips suits the ZT-706S. !#}
{% if board.inside is defined %}
**We have not fitted a Wireless Module, to the ZT-706S we took apart or to any other instrument.** Nothing in this chapter is a step we have done. The wiring is the project's: its wiki page for the module, as it stood on 7 December 2026, and the README of the module's firmware. Where a step rests on the wiki alone, we say so. What is ours is a look at our own board: we found the four holes that the wiki's names point to and described them ({{ ref("mods/wireless-holes", "The four holes for the module") }}). The project's own hardware test was on a ZT-703S, not on a ZT-706S.
{% else %}
**We have not opened a ZT-703S, so we have fitted nothing to one and give no step for one.** This section says what the project says, in its wiki page for the module (as it stood on 7 December 2026) and in the README of the module's firmware, and names the source each time. The project reports a hardware test of the module on a ZT-703S with an ESP32-C3 chip.
{% endif +%}

### What it is and what it gives

The Wireless Module is a small circuit board that you fit inside the instrument; the instrument as sold has none. It is a **SuperMini**: a ready-made board with an ESP32 processor chip, two radios and its own memory. The project's module firmware runs on two kinds, one with an ESP32-C3 chip and one with an ESP32-S3 chip. It is one program built for both, and a module takes only the files built for its own chip.

::: {.callout .jargon}
**Wi-Fi** and **Bluetooth LE** (LE means low energy) are two radio links, both using radio waves of about 2.4 GHz (2.4 billion cycles a second). Wi-Fi joins a network, or makes one of its own, that many devices can use. Bluetooth LE links the instrument to one phone or computer nearby.
:::

Fitted and switched on, the module gives remote control with the same commands as USB ({{ ref("computer/remote", "Remote control") }}) over Wi-Fi or Bluetooth LE; a web page that the module serves, with a file manager for the instrument's drive; the time of day from a network; and, on some instruments only, a wireless programmer ({{ ref("mods/wireless-pins", "What the module does with the two leads") }}). {{ ref("settings/wireless-module", "Wireless Module") }} describes the panel that controls it.

### What it costs

- **Two leads.** The module uses the two wires that a wired programmer would use. Both would drive the same wires, so a wired programmer stays unplugged while the module is fitted (the wiki and the README both say so). To use one again you take the module's two wires off: {{ ref("mods/wireless-pins", "What the module does with the two leads") }} says how.
- **Radio.** The wiki warns against using the module if you think its transmissions could disturb your measurements. You can find out by taking one reading twice, with the module's {{ says("Power") }} off and then with Wi-Fi joined, and comparing the two. The wiki's author did that on a ZT-703S at 6.25 and 100 MS/s and saw no difference. We have done it on no instrument.
- **An open door.** The module's web page asks for no login, and its file manager can delete files from the drive. Until you change it, the password of the module's own network is the published default, `12345678` ({{ ref("mods/wireless-load", "Load the module before it is wired") }} says how to change it). The commands travel over plain TCP, an ordinary network connection that is not encrypted, so that anyone on the network can read it. Use the module on a network you trust.

### Which module

The sources do not rank the two chips. What they say of each, and who says it:

- **ESP32-C3 on a ZT-703S: tested.** The wiki's table of modifications says "ZT703S hardware tested". The release notes for 0.23.19 and 0.23.20 say it was tested on a ZT-703S with an ESP32-C3, with offline checks for both models.
- **ESP32-C3 on a ZT-706S: "build checked".** The same table says that, and does not say what it covers.
- **ESP32-S3 on either:** the 0.23.19 release note says it "works with both the ZT703S and the ZT706S" and names no test. The wiki shows a photograph of an ESP32-S3 fitted to a ZT-706S. A photograph shows a fit, not a test.
{% if board.inside is defined %}
The firmware's own board file for the ZT-706S says "Not yet run on hardware." Those statements are the project's, as of 7 December 2026 for the wiki and as of the two releases for the notes.
{% else %}
Those statements are the project's, as of 7 December 2026 for the wiki and as of the two releases for the notes.
{% endif %}
