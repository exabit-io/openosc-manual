{#! sources: wiki:Protocol-Decoders; wiki:USB-and-Remote-Mode; src:include/openosc/decode/protocols/onewire.hpp; src:include/openosc/decode/protocols/ws2812.hpp; src:src/decode/job.cpp; docs/DECODER_RS485_DMX512.md; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/decode/table_text.cpp; locales/en.json !#}
Choose any of these as {{ says("Protocol") }} in the decoder panel. See
{{ ref("scope-decode/what-decoding", "What a decoder does") }} for the views and keys. Each paragraph
says what the bus is and which settings matter.

::: {.callout .safety}
Measuring a circuit with another ground potential, such as mains-powered equipment, a car or anything
not floating, can short that potential through the instrument and the computer: it can damage both and
is dangerous. Use these decoders only on a circuit whose common you have identified and which you know is separated
from mains. Unplugging the USB cable, running on battery or using a USB isolator only takes the computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know that it is separated from mains, do not connect. Never measure mains
voltages. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

**RS-232** is the serial port of older computers and industrial gear. It uses positive and negative
voltages, so set the channel to DC coupling. The settings are those of UART, except that there is no
{{ says("Idle level") }} row: an RS-232 line always idles negative. The threshold starts at 0 V.

**RS-485** carries serial characters on a pair of wires. Speed, parity and so on are those of UART,
and {{ says("Detect baud") }} works. Set both channels to DC coupling. If the difference between the
channels is negative while the line is idle, set {{ says("Polarity") }} to
{{ says("Inverted (idle low)") }}.

::: {.callout .safety}
**Connecting to an RS-485 pair.** The probe ground clips set the reference for both channels, and they
are connected to each other inside the instrument.

1. **Stop unless this bus is one circuit whose common you have identified and whose separation from mains you know.**
   If the equipment is mains powered, or its common may float, do not connect. An isolated RS-485 receiver is a separate
   piece of equipment with its own rating, which this manual does not give. If you use one, measure its logic output with
   {{ says("Receiver RO on CH1/CH2") }} as the source, on one channel.
2. Identify **one common signal reference** of the bus: the signal common of the transceiver you measure at, or the DMX512
   data link common, as the equipment's documents name it. If you cannot name it, stop.
3. Before any probe or test lead goes on, use the bus's and the transceiver's documents to establish the allowed voltage of
   each line against the common, transients included. Count the farthest it can get from zero, either way, spikes included,
   as in {{ ref("safety/limits", "What the inputs can take") }}, and check that this is within the rating of the probe and of
   the input at the frequency in use. If you cannot establish those limits, stop. A meter cannot establish them for you: DC
   volts shows a steady level, not a spike or a peak, and V/div is a scale of the picture, not a limit. Once the limits are
   established, lift both meter leads, select DC volts and check the three things: the top left reads **DC**, the unit beside the number is **V**,
   and the hint at the top reads **COM+V**. If one differs, check that the red lead is in the V jack, then press
   {{ key("F1") }} until all three are right. Connect the COM lead to that common first, then measure Data+ and Data− one line at a
   time, with the V lead on that line. Lift both leads again after each reading. Each reading checks that line's steady level. Then choose V/div for
   a readable trace.
4. Lift the meter leads and press {{ key("MODE") }} to go back to the scope. Then connect **both ground clips** to that reference. Never clip a ground lead to Data+ or Data−. The clip
   would short that line to the instrument's ground.
5. Connect the **CH1 tip to Data+** and the **CH2 tip to Data−**.

Removing the USB cable does not separate the instrument from its ground: the probe ground clips and the generator's ground
are connected inside it. Keep the probe ground clips, the generator's ground and the meter's COM lead on the one common. The two probe tips,
on Data+ and Data−, are meant to measure different voltages, so never join them.
:::

**DMX512** controls stage lighting. It is wired like RS-485 and has its settings fixed at 250 kbaud,
8 data bits, no parity, 2 stop bits. A full packet takes about 23 milliseconds, so set a time per division that
captures at least that much.

**Modbus RTU** is used by industrial equipment, over the same kind of wiring. Set the speed, parity and
stop bits to match. The identifier column shows the device address.

**CAN** is used in cars and machines. Choose the source: a transceiver's RXD pin on CH1 or CH2, or
{{ says("CANH CH1 - CANL CH2") }}. Set {{ says("Bit rate") }} (starts at 500 kbit/s) and
{{ says("Sample point") }}. For CAN FD also set {{ says("FD data rate") }} and
{{ says("FD data SP") }}.

**LIN** is a single-wire bus in cars. Set {{ says("Baud") }} (starts at 19200) and the checksum type,
{{ says("Enhanced") }} or {{ says("Classic") }}. To tell the decoder how many data bytes a frame
carries, choose the frame's ID on the {{ says("Length of ID") }} row, then set the count on the row
below, {{ says("ID 0x00 bytes") }}, whose number follows the ID you chose.

{{ place("onewire") }}**1-Wire** is used by some temperature sensors. Choose the data line (DQ) channel. Each row is one
transaction, starting at a reset pulse. The identifier is the ROM command sent after the reset, and the
bytes that follow are in the data column.

**WS2812** is the signal for chains of colour LEDs. Probe the data input (DIN). Each row is one LED, with
its number and its green, red and blue bytes, in that order. The decoder takes a low of 50 µs or more as the reset that
ends one refresh cycle. A WS2812B-V5 strip latches only after 280 µs of low, so on such a strip a low of 50 to 280 µs
inside a refresh cycle starts a new count in the decoder while the LEDs keep shifting. Rows after that low may not match
the LEDs.

**IR remote** decodes the signal of an infrared receiver wired to a channel, in the NEC format. Each row
shows the address and command, or a repeat.

**MDIO** is the management wire of network chips. It uses two channels: MDC (clock) and MDIO (data). The
{{ says("MDC line") }} row picks the channel for MDC, and MDIO goes on the other; MDC starts on CH1. The
table shows the chip address, read or write, the register and the data word.

### If the table stays empty

Check which channel each line is on, that the channels are on and DC coupled where needed, and that the
threshold lies between the low and high levels of your signal. For RS-485, DMX512 and Modbus, an AC
coupled channel gives {{ says("Source AC coupled: set DC on CH1 and CH2") }}. Check the sample rate: fast buses need a
fast time per division.
