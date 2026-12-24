{#! sources: wiki:Protocol-Decoders (SWD); release:v0.24.2 (cJTAG and I3C); src:include/openosc/decode/protocols/swd.hpp:1-30; src:include/openosc/decode/protocols/cjtag.hpp:1-40; src:src/decode/table_text.cpp (swdData, the SWD detail lines, cjtagDescribe); src:src/decode/protocols/cjtag.cpp:34-45 (names); src:src/ui/editors/decoder_properties.cpp (SWD: SWCLK line, turnaround, WAIT/FAULT data; cJTAG: TCKC line); locales/en.json !#}
{#! open: We have not decoded SWD or cJTAG on an instrument. The worked reading is worked out from the rules of SWD; we did not capture it. The optional module's Wireless SWD programmer is a different thing and is not needed here. !#}
A processor has a **debug port**: a few pins through which a programmer can load its program, stop it and read its memory.
**SWD** (Serial Wire Debug) is the two-wire port of Arm processors: SWCLK (clock) and SWDIO (data, both ways). **cJTAG**
(compact JTAG) is a two-wire form of the older JTAG test port: TCKC (clock) and TMSC (data, both ways).

Use these decoders to see whether a programmer and a chip are talking, and where it stops. The instrument only listens:
something else, such as a debug probe, must do the talking.

### Wiring

Read {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. The target must be powered. Clip both ground
clips to its ground, put channel 1 on one signal and channel 2 on the other, and touch nothing but the two debug pins.

::: {.callout .safety}
A debug probe on the same computer as the instrument shares that computer's ground. Make sure you know the target's common
and that it is separated from mains before anything is connected.
:::

### SWD

1. Open the decoder ({{ ref("scope-decode/what-decoding", "What a decoder does") }}) and set {{ says("Protocol") }} to
   {{ says("SWD") }}.
2. Open {{ menu("Analyze", "Protocol decoder", "Protocol settings") }}. {{ says("SWCLK line") }} is the channel on the clock;
   the other channel is SWDIO. {{ says("Turnaround cycles") }} is how many clocks SWDIO takes to change direction
   (1 unless the target says otherwise). {{ says("WAIT/FAULT data") }} is {{ says("Off") }} unless the target sends a data
   phase after a WAIT or FAULT answer.
3. Set the thresholds on the {{ says("Thresholds") }} page to about half the target's supply.
4. Catch a record that begins with the programmer's line reset if you can: the decoder aligns on it.

{{ shot("decode-swd-settings", "The SWD settings, here with the clock on CH2.") }}

The table shows {{ says("DP") }} or {{ says("AP") }} and the register address, then R or W, the answer
({{ says("OK") }}, {{ says("WAIT") }}, {{ says("FAULT") }}) and the data word. The status is {{ says("ok") }},
{{ says("WAIT") }}, {{ says("FLT") }} or an error word. The details give the request byte and whether the parity matched.
An AP read can return the result of the read before it.

### A worked reading

A programmer reads the identification register of a debug port. It sends the request byte A5, the chip answers OK, and then
sends 32 bits:

| Identifier | Data | Status |
|---|---|---|
| DP00 | R OK 2BA01477 | ok |

The request A5, sent lowest bit first, is 1 (start), 0 (debug port, not an access port), 1 (read), 0 0 (register 00),
1 (parity), 0 (stop), 1 (park). The value 2BA01477 is an example; your chip has its own.

### cJTAG

1. Set {{ says("Protocol") }} to {{ says("cJTAG") }}. On {{ says("Protocol settings") }}, {{ says("TCKC line") }} is the channel
   on the clock.
2. Start the capture before the programmer connects. The activation steps at the start tell the decoder which format
   follows.

The rows show what the programmer does: {{ says("ESC") }} (an escape, a sign sent on TMSC while the clock is high),
{{ says("OAC") }} (the activation code), {{ says("FMT") }} (the format now in use) and then {{ says("IR") }} and {{ says("DR") }} for
the scans of the JTAG registers. A format the decoder does not know is shown and marked, not decoded. The details of a scan
give the bits sent (TDI) and received (TDO).

### When it goes wrong

- **Nothing decodes.** Swap {{ says("SWCLK line") }} or {{ says("TCKC line") }}, or move the thresholds.
- **SWD rows read error words from the start.** Capture from the line reset.
- **{{ says("Fs?") }}.** The clock is too fast for the record. Use a faster time per division.
