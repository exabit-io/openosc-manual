{#! sources: wiki:Protocol-Decoders (DCF77 and SDI-12); src:include/openosc/decode/protocols/sdi12.hpp:1-45 (framing, CRC, break, levels); src:src/decode/protocols/sdi12.cpp:35-49 (command names); src:src/decode/table_text.cpp (sdi12Text, sdi12Line); src:src/ui/editors/decoder_properties.cpp (Line and Idle level rows); locales/en.json !#}
{#! open: We have not decoded SDI-12 on an instrument. The worked reading is worked out from the SDI-12 rules and the decoder's source; we did not capture it. !#}
**SDI-12** is a bus with one data wire, used by soil, water and weather sensors that sit far from the box that reads them.
It is slow, 1200 baud, and it idles low: the opposite of an ordinary serial line. Characters have 7 data bits, even parity
and 1 stop bit. Use this decoder when a sensor does not answer, or gives numbers you want to see as they are sent.

The box that reads is called the **data recorder**. It starts with a **break**, a long pulse of at least 12 ms that wakes the
sensors, then sends a command ending in {{ says("!") }}. One sensor answers with a line that ends in a carriage return and a
line feed. An address, one character, says which sensor is meant.

### Wiring and settings

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Outdoor cables can carry another potential: if
   you do not know the common of the installation and that it is separated from mains, do not connect.
2. Put channel 1 on the data wire and the ground clip on the bus ground. The idle level is below 1 V and a driven bit is
   above 3.5 V.
3. Open the decoder ({{ ref("scope-decode/what-decoding", "What a decoder does") }}) and set {{ says("Protocol") }} to
   {{ says("SDI-12") }}.
4. On {{ menu("Analyze", "Protocol decoder", "Protocol settings") }}, set {{ says("DATA line") }}. {{ says("Idle level") }}
   starts at {{ says("Inverted (idle low)") }}; change it only for a tap where the signal is not inverted.
5. Use a slow time per division. Ten characters at 1200 baud take about 83 ms, and a measurement and its answer take
   longer ({{ ref("scope-controls/roll", "Roll") }} keeps a slow record moving).

### Read the table

A row is one command, one answer or one break. The identifier is the sensor's address, and the data column holds the
characters after it. The status reads {{ says("ok") }}, {{ says("CRC") }} (the check characters do not match),
{{ says("PE") }} (parity), {{ says("FE") }} (framing), {{ says("BRK") }} (a break), {{ says("N/C") }} (a check that could not
be made, because the command is not in the record) or {{ says("CUT") }}. The CRC characters are not shown in the data column.
The details say what the command asks for, and for an answer to a measure command how long the sensor needs and how many
values it will give.

### A worked reading

A recorder asks the sensor at address 0 to measure, then fetches the values:

| Identifier | Data | Status |
|---|---|---|
| -- | BREAK | BRK |
| 0 | M! | ok |
| 0 | 0013 | ok |
| 0 | D0! | ok |
| 0 | +3.14+2.718+22.5 | ok |

`M!` means start a measurement. The answer 0013 reads as 001 and 3: ready in 1 second, 3 values. `D0!`
asks for the values, and the answer is three numbers, each with its sign. What they measure and in what unit is in the
sensor's documents. A command `MC!` instead of `M!` asks for check characters on the data answer.

### When it goes wrong

- **Nothing or rubbish.** Check {{ says("Idle level") }} first: the line idles low, so it must be on {{ says("Inverted (idle low)") }}.
- **Rows read {{ says("fragment") }}.** The capture began in the middle of a message. Move the trigger
  earlier ({{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}).
- **The threshold.** It starts at 1.65 V, inside the SDI-12 levels. Change it only if your cable is very long or lossy.
