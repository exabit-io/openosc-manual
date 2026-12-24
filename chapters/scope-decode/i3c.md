{#! sources: wiki:Protocol-Decoders; src:include/openosc/decode/protocols/i3c.hpp:1-30 (SDR only, messages, legacy I2C heuristic); src:src/decode/protocols/i3c.cpp:13-40 (command names); src:src/decode/table_text.cpp (i3cDescribe, i3cLine); src:src/ui/editors/decoder_properties.cpp (I3C has the SDA / SCL row only); locales/en.json !#}
{#! open: We have not decoded I3C on an instrument. The worked reading is worked out from the rules of I3C and the decoder's source; we did not capture it. !#}
**I3C** is the newer bus that replaces I2C in many sensors. It uses the same two wires, SDA (data) and SCL (clock), and is
faster: the clock runs up to 12.5 MHz. A controller gives each device its 7-bit address at start-up, and devices can ask for
attention on their own. Use this decoder when a sensor or board on I3C does not answer and you want to see the messages.

The decoder reads the ordinary mode, called SDR. The faster HDR modes are marked but not decoded.

::: {.callout .jargon}
A **dynamic address** is one the controller hands out after power-up, instead of one fixed in the chip. A **common command
code** (CCC) is a command every I3C device understands, sent to the reserved address 7E. An **in-band interrupt** (IBI) is a
device asking for attention over the data line. **Hot-Join** is a device announcing that it has just joined the bus.
:::

### Wiring and settings

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Put channel 1 on SDA, channel 2 on SCL and
   both ground clips on the board's ground. I3C often runs at 1.8 V or 1.2 V, so check the board's documents.
2. Open the decoder ({{ ref("scope-decode/what-decoding", "What a decoder does") }}) and set {{ says("Protocol") }} to
   {{ says("I3C") }}.
3. Open {{ menu("Analyze", "Protocol decoder", "Protocol settings") }} and set {{ says("SDA / SCL") }} if your probes are
   the other way round.
4. On the {{ says("Thresholds") }} page, set each threshold to about half the bus voltage. The start is 1.65 V.
5. Use a fast time per division ({{ ref("scope-controls/horizontal", "Time per division") }}): a fast bus needs several
   samples in each bit.

{{ shot("decode-i3c-settings", "The I3C settings page: one row, which channel is which. Here it is set the other way round from step 1: SDA on CH2 and SCL on CH1.") }}

### Read the table

The identifier column shows what the message is for: `7E` for a command to everyone, the address and R or W for a
device, {{ says("DAA") }} for a round of address assignment. The data column shows the command's name and the bytes.
{{ says("IBI") }}, {{ says("Hot-Join") }} and {{ says("I2C") }} (a plain I2C device on the same bus) appear in the data
column. The status reads {{ says("ok") }} for a message with no error found.

Press {{ key("MENU") }} on a row for the details: what kind of message it is, the command code, and for an assignment round
the device's identity and the address it got.

### A worked reading

At start-up a controller often clears old addresses with a command to all devices, then talks to a sensor:

| Identifier | Data | Status |
|---|---|---|
| 7E | RSTDAA | ok |
| 08W | 10 01 | ok |

The first row is a broadcast command, code 06, that means "forget your dynamic address". The second is a write of the bytes
10 and 01 to the device now at address 08. What those bytes do is in the sensor's documents.

### What the decoder cannot know

It learns I3C addresses only from the assignments in the record. A record that starts later may read an old I2C device as
I3C, or the reverse. If a row looks wrong, capture from the bus start-up. Data in an HDR mode reads {{ says("HDR") }} and is
not decoded.

### When it goes wrong

- **Nothing decodes.** Swap {{ says("SDA / SCL") }} or move the thresholds inside the signal's swing.
- **Rows marked {{ says("?") }} or {{ says("Fs?") }}.** The record is too coarse. Use a faster time per division.
- **Rows marked {{ says("CUT") }}.** The message runs off the edge. Move the trigger
  ({{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}) or use a slower time per division.
