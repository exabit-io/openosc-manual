{#! sources: src:src/storage/fat/metadata.cpp (NorPageBytes; an erased byte reads 0xff), src:include/openosc/update/layout.hpp (SectorBytes), src:include/openosc/storage/nor_flash.hpp (NorGeometry: eraseSize), read through course/firmware.yml (nor_page_bytes, nor_erase_bytes, update_sector_bytes); datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018 (the features, page 1; table 2-1, page 16; the EEPROM, section 8.4, page 29), read through course/datasheets.yml (ds-atmega328p: eeprom_size, eeprom_endurance); circuits/sketches/keeping (compiled on a computer only, not run on a board); this manual: inside/blocks (the block diagram), practice/sketches (loading a sketch), safety/usb-not-isolated (the board comes off the computer before a probe goes on); book citations are printed by book() from the manual's data !#}
{% set ds = ex("ds-atmega328p") %}
{% set f = ex("firmware") %}
{% set blink = ex("keeping-blink") %}
A memory that keeps its bits with the power off is not written the way a latch is. It takes a page at a time, and a page
can be written only where its bytes are still erased. Erasing works on a larger block at a time, back to all ones, and the
memory wears out after a number of erasures. Each kind of memory on the instrument and on the kit's board has its own sizes.

### Sizes, from the firmware and the sheet

The instrument's external NOR flash is checked a page at a time: the firmware's checker of stored files compares {{ f.nor_page_bytes }} bytes
at once, and its NOR programs pages in ascending order. An erased byte reads 0xFF, all ones, and the checker accepts a tail of
erased pages after the part it has already matched. The firmware erases that flash in blocks of {{ f.nor_erase_bytes }} bytes.

The flash inside the processor the instrument is sold with is divided, in the update layout, into sectors of
{{ f.update_sector_bytes }} bytes.

The kit's board has an EEPROM of {{ ds.eeprom_size }} ({{ ds.eeprom_size_condition }}, page {{ ds.eeprom_size_page }}). Unlike the NOR flash above, where a page is written and a block erased, its single bytes
can be read and written on their own, and it has an endurance of {{ ds.eeprom_endurance }} ({{ ds.eeprom_endurance_condition }}, page
{{ ds.eeprom_endurance_page }}). The sheet promises no more than that figure, so we give nothing past it.

{{ figure("keeping-pages", "One NOR page, written a byte at a time, beside the update layout's sector of the processor's flash, erased at once to all ones. Drawn, not seen; the sizes are the firmware's.") }}

### Measure it

The sketch `keeping` keeps a count of the board's starts in the EEPROM and shows the count as blinks of the board's own LED, after the loader's own flashes on a reset. It
prints nothing. We compiled it on a computer; we have not loaded it onto a board, so what follows is what the sheet leads us to
expect, not what we saw.

{{ sketch("keeping") }}

You need the board with its USB cable, a USB power bank, and a computer for loading ({{ ref("bench/kit", "What to buy") }}).

1. Load `keeping` as {{ ref("practice/sketches", "Load a sketch") }} says. Unplug the board from the computer, and plug it into the
   power bank ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
2. Count the blinks at this start, and write the number down. A power-up has no loader flashes, because the reset line is not
   low when the power comes on, so the sketch starts at once and the blinks begin at once.
3. Press the board's reset button. The loader flashes the LED quickly first; {{ ref("numbers/starting", "The loader's wait") }} gives
   those flashes and the pause after them, and they are not the count. Then the sketch blinks: each blink is on for {{ blink.time }}
   and off for as long. Count the sketch's blinks, and write the number down. Do this three times, one press at a time, and let every blink finish before the next press.
4. Unplug the power bank, wait a minute, and plug it in again. Count the blinks, and write the number down.

**Check.** Three resets later, the count is three more: the last number of step 3 is three more than the first of step 2.
After the power has been off, the count goes on from where it stopped: step 4 is one more than the last reset.

### In the instrument

{% if board.inside is defined %}The block diagram in {{ ref("inside/blocks", "How the parts work together") }} names the external NOR flash, which
keeps its bits with the power off. Its page size is the one the firmware checks by, given above. The processor's own flash is divided into
the sectors of the update layout, {{ f.update_sector_bytes }} bytes each; that is the processor's flash, not the NOR flash.{% else %}We have not examined the board of the ZT-703S, so we do not say what its memory holds.{% endif +%}

**Read more.** {{ book() }}.
