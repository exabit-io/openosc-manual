{#! sources: wiki:Protocol-Decoders; wiki:USB-and-Remote-Mode; release:v0.23.6; release:v0.23.20; src:src/application/instruments/decoder_keys.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/decode/protocols/uart.cpp; locales/en.json (msg_detect_baud_*); src:src/decode/result.cpp; src:src/ui/components/decode_strip.cpp; src:include/openosc/decode/protocols/uart.hpp; src:src/decode/protocols/uart.cpp; src:src/decode/job.cpp; src:src/application/instruments/editor_keys.cpp; src:include/openosc/decode/settings.hpp; src:src/ui/editors/decoder_properties.cpp; src:src/application/instruments/decoder_keys.cpp; src:src/decode/table_text.cpp; locales/en.json !#}
**Serial**, or **UART**, sends data down one wire, one bit after another, with no clock wire. Both
ends must agree on the speed. It is what an Arduino's serial monitor uses. Decode it to see whether your
board is sending anything, and what.

::: {.callout .jargon}
**Baud** is the speed of a serial line in symbols per second. On a line with two levels, one symbol is one bit, so the
speed is in bits per second. The usual values include 9600 and 115200. At 115200 baud a byte with a start bit, eight data
bits and a stop bit takes 10 bits, so the line carries at most 11,520 bytes a second, and fewer once the idle gaps
between bytes are counted.
:::

### Wiring

1. Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Unplugging the USB cable, running on battery or using a USB isolator only takes the computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know that it is separated from mains, do not connect.
2. Clip the probe's ground clip to the board's ground.
3. Touch the probe tip to the sending pin (TX) of the board.
4. Switch on. Get a steady, readable picture, with a time per division that shows a few characters. See
   {{ ref("scope-first/auto-setup", "Auto Setup") }}.

### Set up the decoder

1. Press {{ key("F4") }}, choose {{ says("Decoder") }}, then {{ says("Protocol") }} and pick
   {{ says("UART (TTL)") }}.
2. Set {{ says("RX line") }} to the channel your probe is on.
3. Set the speed. The starting values are 115200 baud, 8 data bits, no parity, 1 stop bit, least
   significant bit first and idle level high. Change the ones that differ for your device.

   ::: {.callout .tip}
   {{ says("Baud") }} is the {{ row_number("panel/scope/decoder/decoder-baud") }} row of the decoder panel: press {{ key("↓") }} until it is highlighted
   (More ↓ at the foot of a page means more rows below). Press {{ key("MENU") }}: {{ key("↑") }} and {{ key("↓") }} step
   through the standard rates, {{ key("←") }} and {{ key("→") }} make fine changes.
   :::

4. Press {{ key("F4") }} twice: once back to {{ says("ANALYZE") }}, once to the table. Do not press it
   a third time, because on the table {{ key("F4") }} switches the decoder off.

### Let it find the speed

1. Press {{ key("HOLD") }} to stop on a picture that contains some data.
2. On the table or split view, press {{ key("F1") }} to open the decoder panel. Do not press
   {{ key("F4") }} here: on this screen it switches the decoder off. {{ says("Detect baud") }} is the {{ row_number("panel/scope/decoder/decoder-detect-baud") }} row,
   right after {{ says(row_after("panel/scope/decoder/decoder-detect-baud")) }}: press {{ key("↓") }} until it is highlighted (More ↓ at the foot of a page means more rows below). Press
   {{ key("MENU") }}. It is offered for UART, RS-232 and RS-485 only.
3. It says {{ says("measuring") }} with a percentage, then offers a rate with a question mark and
   {{ says("MENU") }}.
4. Press {{ key("MENU") }} again to accept it. Nothing is changed until you do. If it cannot be sure,
   it says {{ says("no sure rate") }}.
5. Press {{ key("F4") }} once to return to the table.

If Detect baud cannot give a rate, or cannot start, the screen says why. The first line of the message names the problem:

| The screen says | What to do |
|---|---|
| {{ says("Detect baud: decoder busy") }} | Wait until the decoder finishes, then press {{ key("MENU") }} again. |
| {{ says("Detect baud needs a held record") }} | Capture a few characters, press {{ key("HOLD") }}, then {{ key("MENU") }}. |
| {{ says("Detect baud cannot measure") }}, then one reason: {{ says("A source channel is off or not recorded") }}; {{ says("Source AC coupled: set DC on CH1 and CH2") }}; {{ says("Source not calibrated: no threshold") }}; or {{ says("Threshold outside the source's range") }} | Fix that reason, then try again. |
| {{ says("Detect baud: check the source and scale") }} | Check the source channel and its scale, then try again. |
| {{ says("No baud rate: too few clean edges") }} | Capture more characters, or check the threshold. |
| {{ says("No baud rate: bits too short to sample") }} | Raise the sample rate, then press {{ key("HOLD") }} and {{ key("MENU") }}. |
| {{ says("No baud rate decodes cleanly") }} | Check the data bits, the parity and the stop bits, or capture more characters. |
| {{ says("Two baud rates fit this record") }} | Capture other characters, or set Baud by hand. |

### Read what was sent

The table puts characters that follow each other closely into one row, with the time of the first and
a status. A word sent in one go is one row, for example {{ says("48 65 6C 6C 6F") }}, which in ASCII
spells **Hello**. A character with an error gets a row of its own. A row too long for the table ends in
{{ says("~") }}.

To see every byte with its letter, select the row with {{ key("↑") }} or {{ key("↓") }} and press
{{ key("MENU") }}. The details start with the timing and the settings used. Press {{ key("↓") }} until
you reach the bytes at the end, eight to a line with their characters beside them.

The status column reads {{ says("ok") }} for a good byte. {{ says("PE") }} is a parity error,
{{ says("FE") }} a framing error and {{ says("BRK") }} a break, a line held low for longer than a
character.

### See each byte on the wave

Set {{ says("View") }} to {{ says("Wave + annotations") }} to see the bytes on the waveform. Each character is
labelled in its own part of the wave, from its start to the end of its frame, so the idle gaps between characters
stay visible. A 9-bit value shows three hex digits. A character too narrow for a label is marked by a tick only.

### When it reads rubbish

- **Every byte is wrong.** The speed or the format does not match. Try {{ says("Detect baud") }}.
- **Everything is inverted.** Set {{ says("Idle level") }} to {{ says("Low (inverted)") }}.
- **Nothing at all.** Check the line row. The threshold, the voltage that separates low from high, starts
  at 1.65 V. If your signal never crosses it, change the threshold row in the decoder panel. It is further down
  the panel: press {{ key("↓") }} until the row labelled {{ says("RX thr CH1") }} shows for channel 1 (More ↓ at the foot of a page means more rows below).

::: {.callout .try}
Make your board send the same word over and over, stop on it with {{ key("HOLD") }}, open the details
and scroll down to read the letters.
:::
