{#! fingerprint: 827f1e0b1019dc92 !#}
{#! sources: src:src/ui/settings/information.cpp; src:locales/en.json; src:src/recovery/controller.cpp; README.md (Recovery); src:include/openosc/storage/block_journal.hpp; src:src/storage/block_journal.cpp; release:v0.23.16 !#}
Storage shows the instrument's own memory for files: the external flash chip, its size in MiB, and its JEDEC
code, which identifies the chip. Below these is the state of the file system. It reads {{ says("FAT: Mounted") }} when the
files can be used, and {{ says("Storage full") }} when no space is free. The free space follows, in KiB. If the storage
cannot be used, the page gives the reason, such as {{ says("External NOR unavailable") }} or
{{ says("FAT mount failed") }}, with an error code. For a damaged file system, see
{{ ref("troubleshooting/recovery-screens", "Recovery") }}, and copy your files before you let it write anything.

The drive can be smaller than the chip. {{ says("FORMAT EXTERNAL DISK") }} in
{{ ref("troubleshooting/recovery-screens", "Recovery") }} makes a drive of 14 MiB, and OpenOSC keeps a **journal**
outside it: a spare copy of each block, made just before OpenOSC writes it. If the power fails or the instrument
resets while a block of 4 KiB is being written, OpenOSC finishes that write before it opens the drive again, so the
file system is less likely to be damaged. A file that takes many blocks can still be cut short, so eject the drive
on your computer as always.

A drive formatted earlier keeps its old layout, without the journal, and installing an update does not change it.
If you want the journal, update Recovery and the firmware first. A format erases the drive, so copy your files to
your computer and eject the drive before you start it, as in
{{ ref("install/empty-drive#save", "Save your files first") }}.
