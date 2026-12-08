{#! sources: wiki:Supported-Devices; zoyi:Overview (ZT-703S manual, PDF p. 5); boards/zt703s.yml; boards/zt706s.yml; src:include/openosc/board/capabilities.hpp; src:src/ui/settings/properties.cpp; wiki:Mod-ESP32-C3-Wireless-Module; release:v0.23.19 !#}
OpenOSC runs on two instruments, the ZT-703S and the ZT-706S. They share the screen, the keys, the
storage and most of the hardware. They differ in the details in the table below. If you have a manual
or a video about the other model, the table tells you which parts of it apply to yours.

| | ZT-703S | ZT-706S |
| --- | --- | --- |
| Test status | The main development and test device of OpenOSC. | Runs on users' units. Many features are untested on this model. |
| Oscilloscope | 2 channels. CH1 interleave: Off, On or Auto. OpenOSC's documentation calls it experimental on this model. | 2 channels. CH1 interleave: Off, On or Auto. |
| Multimeter scale | 25,000 counts | 66,000 counts |
| Signal generator | Built-in DAC output. Square waves also by PWM. | External generator module, up to 10 MHz for sine waves. |
| Generator level | DAC level profiles: Low, High and Custom codes | Amplitude in volts, in 0.1 V steps |
| File names | Contain `ZT703S` | Contain `ZT706S` |
| Optional Wireless Module (ESP32-C3 or ESP32-S3) | ESP32-C3 hardware tested | ESP32-C3 build checked |

Each model's manual leaves out the sections that do not apply to it. A sentence that applies to one model
only says which model it is.

**Test status of the {{ board.label }}.** {{ board.status }}

::: {.callout .tip}
If a feature in this manual does not behave the way the text says on your {{ board.label }}, the
OpenOSC maintainers want to know. The wiki explains how to report it:
[Troubleshooting](https://github.com/bve/OpenOSC/wiki/Troubleshooting).
:::
