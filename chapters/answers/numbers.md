{#! sources: course/examples.yml (levels-vil, q-vih, uart-byte, meter-bit, program-half, program-period, ds-hc00, ds-atmega328p); this manual: the chapter Numbers !#}
{% set low = ex("levels-vil") %}{% set high = ex("q-vih") %}{% set u = ex("uart-byte") %}{% set mb = ex("meter-bit") %}
{% set ph = ex("program-half") %}{% set pp = ex("program-period") %}{% set h = ex("ds-hc00") %}{% set a = ex("ds-atmega328p") %}
The questions are in {{ ref("numbers/try", "Things to try and to work out") }}.

### Work it out

1. **{{ low.level }},** {{ low.share }} times {{ low.supply }} (page {{ a.vil_page }} of the sheet, {{ a.vil_condition }}).
2. **{{ u.bits }} in binary and {{ u.hex }} in hexadecimal,** the most significant bit first, as a number is written.
   On the wire it leaves the least significant bit first.
3. **Both inputs high.** The sheet's function table says it: {{ h.function }} (page {{ h.function_page }}).
4. **{{ mb.bit }} a bit and {{ mb.byte }} a byte,** one over the rate, and ten bits for the byte: a start bit, eight
   data bits and a stop bit.
5. **{{ ph.hex }},** the high byte written first, as a number is written. In bits it is {{ ph.bits }}.

### Try it

These are what the processor's sheet and the sketches lead us to expect, not readings of ours: we have not run either
sketch on a board.

6. The high should read {{ high.level }} or more and the low {{ low.level }} or less, at a supply of {{ low.supply }}.
   The sheet puts the limits at {{ a.vih }} and {{ a.vil }} (page {{ a.vih_page }}), so read the 5V pin and work them
   from your own supply.
7. **From {{ pp.period }} to {{ pp.after }}, so {{ pp.moved }} longer,** twice the change in HALF_US, since a period
   holds two waits. The loop's own time is in neither figure, so both readings may be a little longer.
