{#! open: MAVLink, SBUS, CRSF, DShot, RC-5 and RC-6: not decoded on an instrument by us. Written from the decoders' source (include/openosc/decode/protocols/*.hpp, src/decode/table_text.cpp, src/ui/editors/decoder_properties.cpp, src/decode/machine.cpp); no picture shows them. !#}
{#! sources: wiki:Protocol-Decoders; wiki:USB-and-Remote-Mode; src:include/openosc/decode/protocols/onewire.hpp; src:include/openosc/decode/protocols/ws2812.hpp; src:include/openosc/decode/protocols/ir.hpp; src:include/openosc/decode/protocols/mavlink.hpp; src:include/openosc/decode/protocols/sbus.hpp; src:include/openosc/decode/protocols/crsf.hpp; src:include/openosc/decode/protocols/dshot.hpp; src:src/decode/protocols/mavlink.cpp; src:src/decode/protocols/crsf.cpp; src:src/decode/machine.cpp (lines 74 and 84: the SBUS and DShot decoders take their options from their own rows); src:src/decode/job.cpp; docs/DECODER_RS485_DMX512.md; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/decode/table_text.cpp (the second details line of SBUS and of DShot reads its own row); src:src/decode/table_history.cpp (the RS-485 table's recent rows); locales/en.json; release:v0.23.20 !#}
Choose any of these as {{ says("Protocol") }} in the decoder panel. See
{{ ref("scope-decode/what-decoding", "What a decoder does") }} for the views and keys. Each paragraph
says what the bus is and which settings matter; the settings are on {{ says("Protocol settings") }} and the levels on
{{ says("Thresholds") }}. SMBus, I3C, SWD, cJTAG, SDI-12 and DCF77 have sections of their own.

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
{{ says("Inverted (idle low)") }}. In {{ says("Decoder only") }} while the picture runs, the table also keeps up to 12 recent rows from
earlier pictures, marked {{ says("hist") }}; a message cut off by the picture gives a warning. {{ key("AUTO") }} then sets up a
capture that begins at the next message's first start bit. Held pictures and saved files show only the current one.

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

**IR remote** decodes the signal of an infrared receiver wired to a channel. It reads three formats, NEC, RC-5
and RC-6, and tells them apart by the first burst after the line has been idle: NEC's long leader, RC-6's shorter
leader, or the short pulses of RC-5. A whole NEC frame shows its address and command. A frame that a leader cut short shows only the bits it has, and a repeat shows as a repeat. The details name the
format. For RC-5 they show the toggle bit, and they say "(extended)" for extended RC-5, which uses a spare bit of the
frame as a seventh command bit. An RC-6 frame of mode 0 has an 8-bit address and an 8-bit command. A frame of another mode shows its mode number in place of the address, with its data bits as bytes. The RC-5 and RC-6 decoders report a frame only
when every pulse fits their timing and the frame is whole: anything else is a {{ says("fragment") }}, never a frame
with an error. At a low sample rate a receiver module that stretches its bursts can push a pulse past what the decoder
accepts, so give the signal a fast time per division. The exercise in
{{ ref("practice/infrared", "Signals from a remote control") }} sends NEC, and we have not decoded
an RC-5 or RC-6 remote.

**MDIO** is the management wire of network chips. It uses two channels: MDC (clock) and MDIO (data). The
{{ says("MDC line") }} row picks the channel for MDC, and MDIO goes on the other; MDC starts on CH1. The
table shows the chip address, read or write, the register and the data word.

The next four are the signals of radio-controlled models and drones. We have not decoded any of them on an
instrument, and there is no practice circuit for them: what follows is read from the decoders' source. Each listens to
one line. Put the probe tip on the signal pin of the connector and the ground clips on the ground pin of the same
connector, and put no probe tip or ground clip on a battery lead or a motor wire. Before the probe goes on, find the
signal's voltage against that ground, spikes included, in the equipment's documents, as in step 3 of the RS-485 box; if
you cannot, stop. For MAVLink, SBUS and CRSF the first row of {{ says("Protocol settings") }}, {{ says("RX line") }}, chooses
the channel, and the threshold row is {{ says("RX thr CH1") }} (for channel 1). For DShot they are {{ says("SIG line") }} and
{{ says("SIG thr CH1") }}. The threshold starts at 1.65 V, as for UART.

**MAVLink** is the language in which a drone's flight controller talks to a ground station, over a serial port or a
telemetry radio. The decoder reads 8N1 characters (eight data bits, no parity, one stop bit, least significant bit
first) and finds the frames in them. A version 1 frame starts with the byte 0xFE and a version 2 frame with 0xFD, and the
frame's own length byte says where it ends, so a start byte inside the data is data. The settings are {{ says("Baud") }},
the UART's own row, which starts at the UART's value and keeps what you set there, and {{ says("Idle level") }}, either
{{ says("High") }} or {{ says("Low (inverted)") }}. There is no {{ says("Detect baud") }} for MAVLink. The identifier
column shows the message number. The data column shows the message's name, for the common messages such as HEARTBEAT, then
its payload bytes; any other message shows as "msg" and its number. The details give the version, the system and
component numbers and the sequence number, then whether the frame's check value (CRC) matched. The check can be made only
for the messages the decoder knows; for any other the status reads {{ says("N/C") }}, which is not an error. A wrong check
value reads {{ says("CRC") }}, and {{ says("INC") }} marks a version 2 frame with a flag the decoder does not handle, so its
fields may be wrong; the details say "incompat!" for such a frame.

**SBUS** carries the stick positions of a hobby radio-control receiver to a flight controller. It is a serial line at
100000 baud with eight data bits, even parity and two stop bits, and it idles low, the opposite of an ordinary serial
line: the signal is inverted. A frame is 25 bytes: a start byte, 16 channels of 11 bits (values from 0 to 2047), a flags byte and an end byte.
The data column shows the first four channels in decimal, and the details show eight. The flags are channel 17, channel
18, frame lost and failsafe. {{ says("FS") }} marks a frame with the failsafe flag, which the decoder does not count as an
error of the line. A parity error reads {{ says("PE") }} and a framing error {{ says("FE") }}. The speed is fixed, so
there is no {{ says("Baud") }} row. {{ says("Idle level") }} starts on {{ says("Inverted (idle low)") }}, the standard
signal; choose {{ says("Normal (idle high)") }} for a tap where the signal is not inverted.

**CRSF** is the link between a Crossfire or ExpressLRS radio receiver and a flight controller, and between a handset and
its transmitter module. It is a serial line, 8N1: from the receiver it usually runs at 420000 baud and idles high. A frame
is an address byte, a length byte, a type byte, the payload and a check byte (CRC).
The identifier column shows the type in hex. The data column shows the type's name, for the common types such as
RC_CHANNELS, LINK_STATS and BATTERY, and any other as "t" and its number. For an RC_CHANNELS frame the first four channel
values follow. The details name the address: FC, TX, handset, RX, VTX, voltage/current sensor or broadcast. A wrong check
value reads {{ says("CRC") }}, and a frame that the record cuts off reads {{ says("CUT") }}. {{ says("Protocol settings") }}
has four rows: {{ says("RX line") }}, {{ says("Baud") }}, {{ says("Detect baud") }} and {{ says("Idle level") }}.
{{ says("Baud") }} belongs to CRSF alone and starts at 420000. Press {{ key("MENU") }} on it: {{ key("↑") }} and
{{ key("↓") }} step through the common rates and {{ key("←") }} and {{ key("→") }} make fine changes, between 50000 and
6000000. {{ says("Detect baud") }} works as in {{ ref("scope-decode/uart", "Serial (UART)") }}. A handset talks to its module
at 115200 to 5250000 baud, and may use one inverted wire for both directions. {{ says("Idle level") }} starts on
{{ says("High") }}; choose {{ says("Low (inverted)") }} for a line that is inverted.

**DShot** is the digital throttle signal from a flight controller to the speed controller (ESC) of a motor. It has no
clock and no characters: each bit is a pulse whose length says 0 or 1, and a frame is 16 bits, an 11-bit throttle value,
a telemetry-request bit and a 4-bit check value. The decoder finds the bit rate itself, so there is no
{{ says("Baud") }} row. The identifier column shows the throttle value. The data column reads "disarm" for 0, "cmd" and a
number for 1 to 47, and from 48 up the throttle value with a percentage; "TLM" means the controller is asked to answer.
The details show the check result and the bit rate that was found. A wrong check value reads {{ says("CRC") }}, and
{{ says("Fs?") }} marks a signal sampled too slowly to tell the two pulse lengths apart: use a faster time per division.
The {{ says("Mode") }} row has two choices, {{ says("Unidirectional") }}, the starting choice, and
{{ says("Bidirectional") }}. In bidirectional DShot the line idles high, and after each command the speed controller
answers on the same wire. The decoder shows each answer as a row of its own: the motor's speed in eRPM (electrical
revolutions per minute) and the period behind it, or an extended-telemetry quantity such as a temperature, a voltage or a
current, or "stopped". Choose {{ says("Bidirectional") }} only for a controller whose telemetry is on, and
{{ says("Unidirectional") }} for plain DShot.

### If the table stays empty

Check which channel each line is on, that the channels are on and DC coupled where needed, and that the
threshold lies between the low and high levels of your signal. For RS-485, DMX512 and Modbus, an AC
coupled channel gives {{ says("Source AC coupled: set DC on CH1 and CH2") }}. Check the sample rate: fast buses need a
fast time per division.
