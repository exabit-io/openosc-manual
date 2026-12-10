{#! sources: course/examples.yml (uart-byte: the first byte of the UART sketch's text; uart-bit-set and uart-bit-real: one bit's time at the sketch's rate and at the board's real rate, the time per division that holds a frame in ten divisions, and the pixel at that setting; meter-bit: one bit's time at the meter link's rate, worked from the firmware); course/firmware.yml (display_leads, display_bits_red, display_bits_green, display_bits_blue: src/display/panel.cpp, the display's lines and its pixel format at line 80; meter_baud: src/measurement/dmm/uart_dma.cpp); circuits/sketches/serial_uart (MESSAGE, BAUD, the comment on the rate the board really sends); the arithmetic of bit times (standard); this manual: practice/serial, practice/serial-i2c, practice/serial-spi, scope-decode/uart, inside/blocks (the drawing of the blocks) !#}
{% set x = ex("uart-byte") %}
{% set t = ex("uart-bit-set") %}
{% set r = ex("uart-bit-real") %}
{% set m = ex("meter-bit") %}
{% set f = ex("firmware") %}
{% set c = circuits["serial-uart"].facts %}
### One bit after another

A **serial** bus sends one bit at a time on one wire, at a rate that both ends agree on. The UART sends each byte as a frame of ten bits: a low **start** bit, the eight data bits least significant first, and a high **stop** bit. The sketch serial_uart sets its rate at {{ t.rate }} bits a second, so one bit lasts {{ t.bit }} and one frame {{ t.byte }}. The first byte it sends is {{ x.char }}, which is {{ x.hex }} in hexadecimal, and the data bits leave the board as {{ x.sent }}.

{{ figure("numbers-buses-frame", "One frame of the UART line for the first byte the sketch sends: a low start bit, the eight data bits least significant first with their weights, a high stop bit. Worked from the sketch's byte, not read off a screen.") }}

The other two serial buses in our kit send one bit at a time too, but with a second wire that carries a clock, so the reader knows when each bit is to be taken ({{ ref("practice/serial-i2c", "The I2C bus") }} and {{ ref("practice/serial-spi", "The SPI bus") }}).

### Many wires at once

A **parallel** bus sends a whole word at the same moment, one bit on each wire. The instrument's display has a parallel bus: its controller drives {{ f.display_leads }} leads, set in the firmware, one line for each. A pixel of colour is {{ f.display_bits_red }} bits of red, {{ f.display_bits_green }} of green and {{ f.display_bits_blue }} of blue, so {{ (f.display_bits_red|int) + (f.display_bits_green|int) + (f.display_bits_blue|int) }} bits a pixel. The leads are more than the bits of one pixel. Neither the firmware nor the board file says what the other leads carry, so we do not say.

{{ figure("numbers-buses-lines", "The display's bus as the firmware sets it: one line for each of its leads, between the processor and the display, the count written above. Below it, the bits of a pixel from its three colour counts. A drawing from the firmware's numbers.") }}

### Measure it

You need the kit's board with the serial_uart sketch loaded and the wiring from {{ ref("practice/serial", "The serial line") }}: the probe on D1, the ground clip on GND. Set the decoder as {{ ref("scope-decode/uart", "Set up the decoder") }} says.

1. Set the time per division to {{ t.fit }}, the smallest setting that holds one frame in ten divisions. At this setting one pixel is {{ t.pixel }}. Set the trigger and the pretrigger as in steps 2 and 3 of {{ ref("practice/serial", "The serial line") }}, and keep them when you change the time per division. Put one cursor on the falling edge that starts the frame: the start bit's first edge.
2. Put the other cursor on the rising edge four bits later: the edge where the data bit of weight 8 begins, after the start bit and the three zero data bits of weights 1, 2 and 4.
3. Read the time between the cursors.

**Check.** The time must be four bits at the sketch's rate, {{ t.four }}, or at the board's real rate, {{ r.four }}. The board sends {{ r.fast }} fast, which is why the two differ by {{ t.four }} less {{ r.four }}, and that is a few pixels at this setting, so a reading between the two figures is right, and so is one within a pixel, {{ t.pixel }}, of either. A reading near {{ t.byte }} means the second cursor sits on the end of the frame, not on the rising edge four bits in.

### In the instrument

{% if board.inside is defined %}The processor's link to the meter chip is serial, at {{ f.meter_baud }} bits a second, so one bit of it lasts {{ m.bit }} and four bits {{ m.four }}. That link is inside the instrument, and no pin of ours shows it: the time is worked from the firmware, not measured. The display's bus is the parallel one ({{ ref("inside/blocks", "How the parts work together") }}).{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
