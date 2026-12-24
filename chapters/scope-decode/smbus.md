{#! sources: wiki:Protocol-Decoders (SMBus and PEC); src:include/openosc/decode/protocols/i2c.hpp:5-22 (PEC Off, On, Auto; the 25 ms limit); src:src/decode/table_text.cpp (smbusLine: the message names and the PEC words; status PEC, TIM, NAK); src:src/ui/editors/decoder_properties.cpp (the SMBus rows); locales/en.json !#}
{#! open: We have not decoded SMBus on an instrument. The worked reading is worked out from the rules of SMBus and the decoder's source; we did not capture it. !#}
**SMBus** (System Management Bus) is the bus that battery packs, chargers, fan controllers and power-supply boards use. It
has the same two wires as **I2C**, SCL (clock) and SDA (data), with the same start, address, acknowledge and stop. It adds
rules on top: named messages (send a byte, read a word, read a block), a limit on how long the clock may be held low, and an
optional check byte. Choose it instead of {{ says("I2C") }} when the device's documentation says SMBus: the decoder then
names each message and checks the check byte.

::: {.callout .jargon}
A **PEC** (packet error code) is one extra byte at the end of a message, worked out from all the bytes before it. The
receiver works it out again. A different result means a byte went wrong on the way. SMBus uses the CRC-8 kind of this sum.
:::

### Wiring and settings

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Then wire as for I2C
   ({{ ref("scope-decode/i2c-spi", "I2C and SPI") }}): channel 1 on SDA, channel 2 on SCL, both ground clips on the board's
   ground.
2. Open the decoder ({{ ref("scope-decode/what-decoding", "What a decoder does") }}) and set {{ says("Protocol") }} to
   {{ says("SMBus") }}.
3. Open {{ menu("Analyze", "Protocol decoder", "Protocol settings") }}. {{ says("SDA / SCL") }} says which channel is
   which. {{ says("Checksum") }} is the PEC setting:

| Checksum | When to use it |
|---|---|
| {{ says("Auto") }} (the default) | You do not know the bus. The last byte is taken as the PEC only when it matches, and one message in 256 without a PEC matches by chance |
| {{ says("On") }} | The device sends a PEC. A wrong one is marked. A Quick Command and a Host Notify carry none |
| {{ says("Off") }} | The device sends none. Every byte is data |

4. The thresholds are on the {{ says("Thresholds") }} page. They start at 1.65 V. A 1.8 V bus needs a lower value.

Press {{ key("F4") }} to go back one level each time, until the table shows.

### Read the table

A row is one part of a transaction. The part before a repeated start and the part after it are two rows. The identifier
column is the 7-bit address in hex and then {{ says("W") }} (write) or {{ says("R") }} (read); the data column holds the
bytes. The status reads:

| Status | Means |
|---|---|
| {{ says("ok") }} | No error found |
| {{ says("PEC") }} | The check byte does not match |
| {{ says("TIM") }} | The clock was held low for more than 25 ms inside a transaction, past the SMBus limit |
| {{ says("NAK") }} | A byte was not acknowledged |

Press {{ key("MENU") }} on a row for the details: the message's name (for example Read Word), the command byte, the value and
whether the PEC matched. For a transfer longer than 255 bytes, open the details on its first row.

### A worked reading

A battery pack's gauge sits at address 0x0B and keeps its voltage under command 0x09. The computer sends the command,
then reads two bytes back:

| Identifier | Data | Status |
|---|---|---|
| 0BW | 09 | ok |
| 0BR | 39 30 BF | ok |

The details of the second row read {{ says("Read Word") }} cmd 09 3039, PEC BF ok. The low byte comes first, so 39 then 30 is
the number 0x3039, which is 12345; the device's documentation says in what unit (here millivolts, 12.345 V). The last byte,
BF, is the PEC: the CRC-8 of 16 09 17 39 30, that is the address with the write bit, the command, the address with the read
bit and the two data bytes.

### When it goes wrong

- **Nothing decodes.** Swap the channels in {{ says("SDA / SCL") }}, or move the threshold inside the signal's swing.
- **Every message reads {{ says("PEC") }}.** The device may send none. Set {{ says("Checksum") }} to {{ says("Off") }}.
- **Rows marked {{ says("?") }}, {{ says("Fs?") }} or {{ says("CUT") }}.** The first two say that the timing is uncertain: use a faster time per
  division. {{ says("CUT") }} says that the message runs off the edge of the record: use a slower one, or
  move the trigger ({{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}).
