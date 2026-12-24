{#! sources: wiki:Protocol-Decoders (DCF77 and SDI-12); src:include/openosc/decode/protocols/dcf77.hpp:1-45 (pulses, bit layout, the next minute); src:src/decode/protocols/dcf77.cpp:32-35 (day names); src:src/decode/table_text.cpp (the DCF77 rows and details, hist); src:src/ui/editors/decoder_properties.cpp (DCF line, Mode, Idle level; no thresholds with the carrier); docs/SCPI_DESKTOP.md (DCF77: the capture rates the AM form needs, 64 minutes in Roll); locales/en.json !#}
{#! open: We have not received DCF77 with this instrument. The worked reading is worked out from the signal's published bit layout and the decoder's source; we did not capture it. !#}
**DCF77** is a time signal sent from Germany on a carrier of 77.5 kHz. Radio clocks across much of Europe set themselves by
it. A receiver module turns it into a pulse once a second. Use this decoder to see whether a receiver or an antenna is
getting a clean signal, and what time it carries.

A short pulse of 100 ms is a 0 and a long pulse of 200 ms is a 1. Second 59 has no pulse, and that gap marks the start of
the next minute. The 59 bits of a minute carry the time of the minute that **follows** them, with parity bits that check it.

::: {.callout .jargon}
A **carrier** is a steady high-frequency wave that a transmitter switches or weakens to send data. The **envelope** is the
outline of that wave's strength, the pulses with the carrier taken out. A **baseband** signal is the pulses alone, as a
receiver module gives them.
:::

### Wiring and settings

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Touch the probe to the receiver module's data
   output and clip the ground clip to the module's ground.
2. Open the decoder ({{ ref("scope-decode/what-decoding", "What a decoder does") }}) and set {{ says("Protocol") }} to
   {{ says("DCF77") }}.
3. Open {{ menu("Analyze", "Protocol decoder", "Protocol settings") }}. {{ says("DCF line") }} is the channel.
   {{ says("Mode") }} is {{ says("Baseband") }} for a module's pulses, or {{ says("77.5kHz AM") }} to decode a carrier that an
   antenna circuit delivers. {{ says("Idle level") }} is {{ says("High") }}, the setting it starts with, for a module whose pulses go low, or
   {{ says("Low (inverted)") }} for pulses that go high.
4. For the baseband form, set the threshold on {{ says("Thresholds") }}. The carrier form has no thresholds.
5. A pulse comes once a second, so the record must span minutes. Set a slow time per division and use
   {{ ref("scope-controls/roll", "Roll") }}.

{{ says("RATE OUT") }} means the record cannot carry the 77.5 kHz carrier. The AM form needs Roll at 200 ms to 5 s per
division, or a sample rate of at least 155.16 kS/s, without averaging.

### Read the table

A full minute is one row. The identifier is the time as four digits (hhmm) and the data column holds the date, the time and
the day. The details add {{ says("CET") }} or {{ says("CEST") }} (winter or summer time). Pulses heard before the first gap
show as {{ says("fragment") }} with the number of bits.

The first complete minute needs the gap before it, so expect to wait up to two minutes. In Roll the decoder builds each
minute across several screens and keeps the last 64 completed minutes. A row for a minute that has scrolled off the screen
reads {{ says("hist") }} in the table's first column, where a row otherwise has its time in the record.

### A worked reading

Bits 21 to 27 hold the minute, the lowest bit first, with the weights 1, 2, 4, 8, 10, 20 and 40. Suppose the pulses at
seconds 21 to 27 are 200, 100, 200, 100, 100, 100 and 100 ms. The 1 bits are at weights 1 and 4, so the minute is 05. Two
1 bits is an even number, so the parity pulse at second 28 is 100 ms. The minute that starts after the next gap is
minute 05 of the hour that the following bits give.

### When it goes wrong

- **Only fragments.** The signal is weak or interrupted. Move the antenna away from switching supplies and the computer, and
  turn it slowly: a rod antenna hears most when its long side faces the transmitter.
- **Nothing at all.** Check {{ says("Idle level") }} and the channel, and that the module has power.
- **{{ says("RATE OUT") }}.** Change the time per division as above.
