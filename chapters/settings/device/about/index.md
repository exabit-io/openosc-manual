{#! fingerprint: 0872b52b04c8b521 !#}
{#! sources: src:src/ui/settings/information.cpp; src:include/openosc/board/generated/zt703s.hpp; src:include/openosc/board/generated/zt706s.hpp; src:locales/en.json !#}
About shows which firmware is running. It has no rows to change. The first line is the OpenOSC version, the second
is the model and its processor ({{ board.name }} / STM32H7B0 on this instrument), and the third is the version of
the display library the firmware uses. Give the first two lines when you report a problem; see
{{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}.
