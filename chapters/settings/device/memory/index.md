{#! fingerprint: 8849e38edda6a5c0 !#}
{#! sources: src:src/ui/settings/memory.cpp; src:src/application/memory_layout.cpp; src:include/openosc/application/memory_layout.hpp; src:include/openosc/data/memory.hpp; src:src/application/controller.cpp (showMemory); src:src/application/settings_actions.cpp; src:src/ui/settings/catalog.cpp; src:include/openosc/update/layout.hpp; src:locales/en.json !#}
Memory shows how much of the instrument's own memory the firmware is using. It has no rows to change. Open it from
{{ menu("Settings", "Device", "Memory") }}. The figures are read again each time the page is drawn.

The first part is a table with one line for each area of RAM that the program uses, and one line for the Flash area where
the program is stored. The areas are named DTCM, AXI, AHB, SRAM4, ITCM and Flash. Each line gives its figures in KiB, with
three decimals, under {{ says("Used") }}, {{ says("Free") }} and {{ says("Size") }}. The heading {{ says("Static, KiB") }} above
them gives the unit.

- **Used** is the memory the program takes when it is linked: its data, its buffers, and the part of an area that lies
  outside the program's own room. It does not change while the instrument runs.
- **Free** is the room left above the program in that area. In DTCM, the area that holds the main stack, this is the room
  the stack can still use. In Flash it is the room a larger program could use.
- **Size** is the size of the area.

Below the areas, the row {{ says("GUI heap") }} shows the pool in which the screen's own memory is taken, with its used,
free and total figures in KiB. These change while the instrument runs. Under it, the line "Peak {peak}, largest free block
{block}" gives the most the pool has held since the instrument started, and the largest single piece that is still free.
When the pool's bank is known, a last line says how much stack room is free, and in which area the GUI heap lies.

Use the page to see how much room the firmware has: the stack room in DTCM, the room left in Flash, and how much of the
screen's pool is in use now and at its highest. Nothing on the page can be changed.

If the GUI heap row shows dashes, the screen's memory could not be read, and the peak line is missing. The source gives
this only while the screen library is not running, such as with no display.

The page is on both models, with the same rows, and the Flash area ends at the same address on both. The figures in the
Used column come from the program on your instrument, so they can differ between builds. Read them on your own instrument.
{{ says("MEMORY") }} is the title of the page. MENU goes back to the {{ says("Device") }} page, as on
{{ ref("settings/device/about", "About") }} and {{ ref("settings/device/storage", "Storage") }}.
