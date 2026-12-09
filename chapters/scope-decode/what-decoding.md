{#! sources: wiki:Protocol-Decoders; release:v0.23.6; release:v0.23.20; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/ui/components/decode_strip.cpp; src:src/application/data_display.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/application/instruments/scope_keys.cpp; src:src/ui/editors/decoder_properties.cpp; src:src/application/instruments/decoder_keys.cpp; src:src/decode/table_text.cpp; src:include/openosc/decode/settings.hpp; locales/en.json; screenshots decode-panel, decode-table !#}
Chips talk to each other by switching a wire between high and low very fast. On the screen that is
a row of square wiggles. A **decoder** reads the wiggles and shows you the numbers being sent. Use
it when a gadget you are building does not respond and you want to see what is really on the wire.

The decoders in OpenOSC are new and still experimental.
{% if board.id == "zt706s" %}
How well OpenOSC is tested on this model: {{ board.status }}
{% endif %}

::: {.callout .jargon}
A **bus** is the wire, or set of wires, that carries the data, and its **protocol** is the set of
rules for what the wiggles mean. **Hexadecimal** (hex) is a way of writing a byte with two
characters, from 00 to FF; 41 in hex stands for the letter A in the common ASCII code.
:::

### Which bus is which

| You are likely to meet | The protocol to choose | Lines |
|---|---|---|
| An Arduino's serial port (TX, RX) | {{ says("UART (TTL)") }} | One |
| Many sensors and small displays, marked SDA and SCL | {{ says("I2C") }} | Two |
| Many displays, memory cards, marked SCLK and MOSI | {{ says("SPI") }} | Two |
| A radio-control receiver's SBUS output to a flight controller (Futaba S.BUS: 100 kBd, 8E2, the line idles low) | {{ says("SBUS") }} | One |
| The serial link from a Crossfire or ExpressLRS receiver to a flight controller (CRSF: 420 kBd, 8N1) | {{ says("CRSF") }} | One |
| The telemetry port of a drone's flight controller, or its telemetry radio (MAVLink v1 and v2, 8N1) | {{ says("MAVLink") }} | One |
| The throttle signal from a flight controller to a motor controller (DShot; the decoder finds the bit rate) | {{ says("DShot") }} | One |
| Something else | {{ ref("scope-decode/others", "The other decoders") }} | |

### Open the decoder

Before connecting anything to a computer-powered board, read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

1. Press {{ key("F4") }} to open {{ says("ANALYZE") }}. If {{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("F4") }} selects the
   {{ says("Cursor") }} card instead; then press {{ key("MENU") }}.
2. Choose {{ says("Decoder") }} and press {{ key("MENU") }}. The {{ says("DECODER") }} panel opens.
3. Choose {{ says("Protocol") }} and pick yours. {{ says("Off") }} switches the decoder off.
4. Set the other rows if needed, then press {{ key("F4") }} until you are back on the screen.

{{ shot("decode-panel", "The decoder panel before a protocol is chosen. More ↓ at the bottom means more rows follow: press ↓ to reach them.") }}

The {{ says("View") }} row chooses what you see:

| View | Shows |
|---|---|
| {{ says("Decoder only") }} | A table of the decoded data. This is the starting choice |
| {{ says("Split") }} | The waveform above, the table below |
| {{ says("Wave + annotations") }} | The waveform, with each item's value written on its own part of it |

{{ shot("decode-table", "The split view with made-up test data: waveforms above, decoded rows below, the arrow on the selected row. The four soft keys at the bottom are the instrument's own labels: Protocol, View, Jump (HOLD only) and Scope.") }}

In the table, each row is one item: a run of characters, a transaction or a frame, depending on the
protocol. The first column is the time, then an identifier where the
protocol has one ({{ says("--") }} where it has none), the data in hex, and a status. {{ says("ok") }}
means the decoder found no error in that item, in the part of the signal that was captured. It says nothing about
transactions outside the record.

### Keys on the table and split views

| Key | What it does |
|---|---|
| {{ key("↑") }} {{ key("↓") }} | Choose a row |
| {{ key("←") }} {{ key("→") }} | Page through the rows |
| {{ key("MENU") }} | Open the details of the row. Press it again to go back |
| {{ key("F1") }}, {{ key("F2") }} | Change the protocol or the view |
| {{ key("F3") }} | Jump to this item on the waveform (when stopped with {{ key("HOLD") }}) |
| {{ key("F4") }} | Leave the decoder, which switches it off (labelled {{ says("Scope") }}) |
| {{ key("HOLD") }} | Stop and run, as usual |

The scale and trigger keys do not work on these two views. To change volts or time per division, switch
the view to {{ says("Wave + annotations") }} or leave the decoder first.

### How it reads, and when it cannot

The decoder reads the whole captured picture in one go. Each picture is read separately. It needs
enough samples for each bit: with fewer than five, rows are marked as doubtful. For a fast bus, use a
faster time per division.

| Status or message | What to do |
|---|---|
| {{ says("?") }} or {{ says("Fs?") }} | Timing is uncertain. Use a faster time per division |
| {{ says("?") }} on serial characters | Also marks characters read before the line had been idle for a whole character. A faster time per division does not change that |
| {{ says("CUT") }} | The item ran off the edge of the picture. Use a slower time per division or move the trigger |
| {{ says("PE") }}, {{ says("FE") }} | Parity or framing error: check the settings and the wiring |
| {{ says("No events in this record") }} | Nothing was decoded: check the protocol, line and threshold |
| {{ says("Source not calibrated: no threshold") }} | The channel has no calibration |
| {{ says("A source channel is off or not recorded") }} | Switch that channel on |

The {{ says("Save CSV") }} row is the last row of the decoder panel, on its second page: press {{ key("↓") }} at the foot of
the first page (where {{ says("More ↓") }} shows) to reach it. It writes the decoded rows to the drive, in the folder
`/openosc/DECODE`.
