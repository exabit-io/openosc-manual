{#! sources: course/examples.yml (uart-byte: the first byte of the UART sketch's text, by circuits.constant, with its decimal, hexadecimal and bits; uart-bit-set and uart-bit-real: one bit's time at the sketch's rate and at the board's real rate, and the smallest time per division that holds a frame in ten divisions, serial_uart_facts and the timebases of the firmware); circuits/sketches/serial_uart (MESSAGE, BAUD, and the comment on the rate the board really sends); src/platform/control_latch.cpp (the control word: sixteen bits shifted out on one pin, most significant first, clocked on a second, then one pulse on a third pin; an unchanged word is not sent again); the arithmetic of binary and hexadecimal (standard; no figure copied); this manual: practice/serial (the wiring and the sketch), scope-decode/uart (the decoder), inside/blocks (the drawing of the blocks) !#}
{% set x = ex("uart-byte") %}
{% set t = ex("uart-bit-set") %}
{% set r = ex("uart-bit-real") %}
{% set c = circuits["serial-uart"].facts %}
### A number is a row of levels

A **bit** is one digit of a number written in base two. Each place is worth twice the place below it, so the eight places of a **byte** are worth 1, 2, 4, 8, 16, 32, 64 and 128, and a byte is any number from 0 to 255. A digital line is high or low: high is a 1 and low is a 0. Four bits make one **hexadecimal** digit, a count from 0 to 15 written 0 to 9 and then A to F, so a byte is two hexadecimal digits.

The sketch serial_uart sends a line of text once a second ({{ ref("practice/serial", "The serial line") }}). The first letter of its text is {{ x.char }}, and that byte is {{ x.dec }} in decimal, {{ x.hex }} in hexadecimal, and {{ x.bits }} in bits, most significant first, as a number is written. The arithmetic: the high four bits, 0100, make 4, and the low four, 1000, make 8, so the byte is $4 \times 16 + 8$, which is {{ x.dec }}.

{{ figure("numbers-binary-byte", "The first byte the sketch sends, as the eight levels of its line in the order they leave the board, each cell with its weight. Beneath, the same byte in bits, decimal and hexadecimal. Worked from the sketch's byte, not read off a screen.") }}

The line does not carry the bits most significant first. A UART sends each byte **least significant bit first**, after one start bit (low) and before one stop bit (high). So the first byte leaves the board as {{ x.sent }}, and the place weights run the other way from how we write them. At the sketch's rate of {{ t.rate }} bits a second, one bit lasts {{ t.bit }}.

The board does not send at that rate exactly. Its divider gives about {{ r.rate }} bits a second, so one bit lasts {{ r.bit }}. The sketch's own comment says so, and the decoder still reads the line.

### The same numbers inside the instrument

{% if board.inside is defined %}The instrument's own settings are a number too. The processor shifts a **control word** of sixteen bits out, most significant bit first, on one pin, clocked on a second. It then makes one pulse on a third pin, the latch. An unchanged word is not sent again, because each shift disturbs the instrument's supply. The bits set the range and the channels in the front end, switch the meter's supply and hold the power on ({{ ref("inside/blocks", "How the parts work together") }}).{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

### Measure it

You need the kit's board with the serial_uart sketch loaded and its wiring from {{ ref("practice/serial", "The serial line") }}: the probe on D1, the ground clip on GND. Set the decoder as {{ ref("scope-decode/uart", "Set up the decoder") }} says.

1. Set the time per division to {{ t.fit }}, the smallest setting that holds one frame of ten bits, {{ t.byte }}, in ten divisions. Set the trigger and the pretrigger as in steps 2 and 3 of {{ ref("practice/serial", "The serial line") }}, and keep them when you change the time per division. Set the decoder to {{ t.rate }} bits a second. It still decodes at the board's {{ r.rate }}.
2. Put one cursor on the start bit's falling edge, where the frame begins. Then read the eight data bits in the order they leave the board, by eye against the high and low levels, as the figure draws them: a level at the high is a 1, and at the low is a 0. A cursor gives the time, not the level.
3. Write the eight readings in a row, the first reading on the right, as a number is written, and work out the value.

We have not yet read these bits on the instrument for this section. The figure is worked from the sketch's byte.

**Check.** The eight readings, written most significant first, must be {{ x.bits }}, and the value {{ x.dec }}, which is the decoder's {{ x.hex }}. If you have written the readings in the order they left the board, without turning them round, you get {{ x.reversed }} in hexadecimal. That is a reading mistake, and the decoder's {{ x.hex }} is the answer to check against.

**Read more.** {{ book() }}.
