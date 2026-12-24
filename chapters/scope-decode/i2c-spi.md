{#! sources: wiki:Protocol-Decoders; docs/DECODER_RS485_DMX512.md; src:include/openosc/decode/protocols/spi.hpp; src:src/application/instruments/editor_keys.cpp; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/decode/table_text.cpp; locales/en.json !#}
**I2C** and **SPI** use a clock wire, so a decoder needs two probes: channel 1 on one wire and
channel 2 on the other. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}
first.

::: {.callout .safety}
The probe ground clips set the reference for both channels, and they are connected to each other
inside the instrument. Clip both to the board's ground, at the same point.
:::

### Worked example 1: an I2C sensor

I2C has a clock line, SCL, and a data line, SDA. The controller names a device by its address and says
whether it reads or writes.

1. Probe SDA with channel 1 and SCL with channel 2, grounds to the board's ground. This is the
   starting arrangement.
2. Switch on both channels and get the traffic on screen. See
   {{ ref("scope-trigger/edge", "The edge trigger") }}.
3. Press {{ key("F4") }}, choose {{ says("Protocol decoder") }}, then {{ says("Protocol") }} and pick
   {{ says("I2C") }}. If your device speaks SMBus, choose {{ ref("scope-decode/smbus", "SMBus") }} instead.
4. If your wires are the other way round, open {{ says("Protocol settings") }} and change {{ says("SDA / SCL") }}.
5. Press {{ key("F4") }} until the table shows, and no further: one more press switches the decoder off.

Each row of the table is one transaction. The identifier column shows the address in hex followed by
{{ says("R") }} for read or {{ says("W") }} for write, for example {{ says("68W") }}. The data column
holds the bytes. A status of {{ says("NAK") }} means a byte was not acknowledged.

Open the details with {{ key("MENU") }} to see the address, whether it was acknowledged and whether
the transaction ended with a stop.

### Worked example 2: an SPI display

SPI has a clock (SCLK) and one or two data lines. The decoder reads **one** data line. It does not use
the chip-select wire, so the panel says {{ says("SPI without CS: words from pauses or a manual start") }}.

1. Probe SCLK with channel 2 and the data wire with channel 1. This is the starting arrangement; it
   can be changed.
2. Get the traffic on screen.
3. Choose {{ says("SPI") }} as the protocol.
4. Open {{ says("Protocol settings") }} and check these rows against your device's documentation. {{ says("SCLK / data") }} is
   the first, and the others follow it: press {{ key("↓") }} to reach them.

| Row | Starting value | What it is |
|---|---|---|
| {{ says("SCLK / data") }} | {{ says("SCLK CH2, data CH1") }} | Which channel is which |
| {{ says("SPI mode") }} | 0 | When the clock edge samples the data (modes 0 to 3) |
| {{ says("Word bits") }} | 8 | Length of each word, 4 to 16 |
| {{ says("Bit order") }} | {{ says("MSB first") }} | Which end of the word comes first |
| {{ says("Word start") }} | {{ says("After a pause") }} | Where words begin |
| {{ says("Pause") }} | 10 µs | The quiet time that marks a new word |

If you change {{ says("Word start") }} to {{ says("Manual start") }}, the {{ says("Pause") }} row is
replaced by {{ says("Start point") }}. Use it to set where in the capture the first word begins.

Each row of the table is one burst of clock pulses, with all its words in hex.

### If it looks wrong

- **Addresses or bytes make no sense.** On I2C, check which wire is SDA. On SPI, try the other
  {{ says("SPI mode") }} values and the {{ says("Bit order") }}.
- **SPI words split in the wrong places.** The decoder cannot see chip select. Adjust
  {{ says("Pause") }}, or set {{ says("Word start") }} to {{ says("Manual start") }}.
- **Rows marked doubtful.** The capture is too coarse for the bus speed. Use a faster time per division so that
  each clock cycle has several samples.
- **Part of a transaction missing.** It may have begun before the picture. Move the
  {{ ref("scope-trigger/pretrigger", "pretrigger") }} or use a slower time per division.
