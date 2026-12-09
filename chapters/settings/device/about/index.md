{#! fingerprint: 0872b52b04c8b521 !#}
{#! open: ZT-706S: the one picture of this page is a screenshot from one ZT-706S running OpenOSC 0.23.19. The emulator does not reach Settings, so no picture made on a computer exists. !#}

{#! sources: src:src/ui/settings/information.cpp; src:include/openosc/board/generated/zt703s.hpp; src:include/openosc/board/generated/zt706s.hpp; src:locales/en.json !#}
About shows which firmware is running. It has no rows to change. The first line is the version of OpenOSC that is installed, the second
names the model and the processor that the firmware was built for ({{ board.name }} / STM32H7B0), a text of the build that
the instrument does not read from the chip, and the third names the display library and its version. Give the first two lines when you report a problem; see
{{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}.

{% if board.id == "zt706s" %}
{{ photo("instrument-about", "The About page as one ZT-706S running OpenOSC " ~ board.observed.on_firmware ~ " showed it: a screenshot the instrument saved itself, with the path Settings / Device / About, the OpenOSC version, the model and the display library.") }}

On one {{ board.label }} running OpenOSC {{ board.observed.on_firmware }}, the first line read OpenOSC {{ board.observed.on_firmware }}, and the second read {{ board.observed.about_board_line }}. A build of another version prints its own version on the first line.
{% endif +%}
