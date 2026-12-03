{#! sources: src:src/ui/settings/information.cpp; src:locales/en.json; src:src/recovery/controller.cpp !#}
Storage shows the instrument's own memory for files: the external flash chip, its size in MiB, and its JEDEC
code, which identifies the chip. Below these is the state of the file system. It reads {{ says("FAT: Mounted") }} when the
files can be used, and {{ says("Storage full") }} when no space is free. The free space follows, in KiB. If the storage
cannot be used, the page gives the reason, such as {{ says("External NOR unavailable") }} or
{{ says("FAT mount failed") }}, with an error code. For a damaged file system, see {{ ref("troubleshooting/recovery-screens", "Recovery") }}.
