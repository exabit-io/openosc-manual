{#! sources: docs/EYE_DIAGRAM.md; src:include/openosc/ui/scope/options.hpp (EyeOptions: the rates, thresholds, frame bits, defaults); src:src/ui/scope/eye.cpp (maskShape, the PLL, the 5 % limit of a set rate); src:src/application/instruments/analyze_keys.cpp (eyeFromDecoder); locales/en.json; screenshots meas-eye-panel, meas-eye-clock; the last bit of a frame and the rate error, worked out here !#}
{#! open: The eye's settings: read from the firmware's guide and source, not tried on an instrument. !#}
{{ ref("scope-measure/eye", "The eye diagram") }} needs to know where each bit begins. That is the clock, and it is the setting that
matters most. The rest decides how much you see and what counts as good.

All of it is under one row, on two pages: press {{ key("F4") }}, then choose {{ says("Eye diagram") }}.

{{ shot("meas-eye-panel", "The first page of the eye's settings. Here the clock is taken from the falling edges of channel 2.") }}

### Clock: what places the bits

| {{ says("Clock") }} | Use it for |
| --- | --- |
| {{ says("Recovered") }} | One data line without a clock beside it, such as RS-485 or CAN. The instrument works the clock out from the edges of the data and follows it when it drifts slowly. |
| CH2 rising, CH2 falling, CH2 both edges | A bus with a clock line, such as SPI. The data is on one channel and the clock on the other. Take the edge at which the receiver reads the data. |
| {{ says("UART") }} | A serial line. Each frame is placed by its own start bit, as a receiver does it. |

{{ says("Data input") }} says which channel carries the data; the clock choices then name the other one. Both channels must be
switched on for them.{% if board.id == "zt706s" %} When channel 1 uses both converters for more samples (the Interleave CH1 setting), channel 2 has none left, so the clock choices need it off.{% endif +%}

If a UART, RS-232 or SPI decoder is already set up, opening the eye from {{ says("Analyze") }} takes the input and the clock
from it, and for UART and RS-232 the bit rate and the frame too. A rate that the eye's list does not hold within 3 % becomes
{{ says("Auto") }}.

{{ shot("meas-eye-clock", "Data on channel 1 and its clock, in blue, on channel 2. The dashed line is the clock edge at which the data is read. tsu and th stand where J and Q were.") }}

With a clock line, two readings change. **tsu**, the setup time, is the shortest time that the data was steady before the
clock edge. **th**, the hold time, is the shortest time that it stayed steady after it. The data sheet of the part that
receives the data gives the least it needs of each. Compare the two.

### Bit rate, frame and the error of a serial line

{{ says("Bit rate") }} stands on {{ says("Auto") }}: the instrument measures it. Choose a rate, from 1200 b/s to 50 Mb/s, when it finds
none, or when you want to see a serial line as the receiver sees it. A rate you set must fit the edges within 5 %.

For {{ says("UART") }}, set {{ says("UART frame") }} to the bits of one whole frame: the start bit, the data bits, a parity bit if there is
one, and the stop bits. The usual 8N1 has 1 + 8 + 0 + 1, which is 10.

With {{ says("UART") }} and a rate set, the second page of readings shows **Baud**: how much faster or slower the line runs than
that rate. A receiver starts to count at the start bit and reads the last of ten bits 9.5 bits later. An error of 1.5 %
has moved that reading by

$$9.5 \times 0.015 \approx 0.14$$

of a bit, and the receiver still reads near the middle. At 5 % it is almost half a bit: the receiver reads at the very edge of the bit, and the least jitter makes it read the next one. The eye shows it:
the later bits of the frame drift, and the crossings grow wide on one side.

### Threshold, window and history

- {{ says("Threshold") }}: the level that divides high from low. {{ says("Auto") }} is halfway. Set it in percent when the receiver's own
  level is not in the middle.
- {{ says("Window") }}: one, two or three bits across the grid. Two is the default.
- {{ says("History") }}: {{ says("Infinite") }} keeps every bit until you clear it. With 1 s or 5 s the old bits fade, so you see at
  once what a change to the circuit does.
- {{ says("Clear history and reference") }} starts the eye again. So does any change of the data input, clock, rate, threshold, window or
  frame, and of the volts per division, the position, the sample rate, the record length or the channel. Zoom and pan keep it.

### Masks

A mask is a six-sided shape in the middle of the eye that no trace should enter. {{ says("Mask") }} offers three:

| {{ says("Mask") }} | Width at the middle | Width at the top | Height |
| --- | --- | --- | --- |
| {{ says("Small") }} | 0.50 UI | 0.20 UI | 30 % of the signal |
| {{ says("Medium") }} | 0.64 UI | 0.32 UI | 50 % |
| {{ says("Large") }} | 0.76 UI | 0.44 UI | 70 % |

{{ says("PASS") }} says that no trace has crossed it so far. {{ says("FAIL") }} gives the number of crossings, and the traces inside
the mask turn white. The masks are this firmware's own shapes. A pass proves no standard: use one mask to compare the
same line before and after a change. In HOLD a new mask is drawn at once, and the verdict comes with the next record.

### When a message stands above the eye {.checks}

| Message | What it means, and what to do |
| --- | --- |
| {{ says("Waiting for a record") }} | Nothing is laid down yet. Wait, or press {{ key("HOLD") }} if the oscilloscope is stopped. |
| No signal on CH1 | The data hardly moves. Check the probe, the channel, and the volts per division. |
| {{ says("Too few bits: lengthen the time/div") }} | Fewer than eight edges in the record. |
| No clock on CH2 | The other channel is off or has no edges. |
| {{ says("Too few samples a bit: shorten the time/div") }} | Fewer than two samples in each bit. |
| {{ says("No lock: set the bit rate") }} | The edges fit no rate. Set {{ says("Bit rate") }}, or check {{ says("Threshold") }}. |
| {{ says("Above the input bandwidth") }} | Above 25 Mb/s the input itself closes the eye. |
| {{ says("Few phases sampled: change the time/div") }} | The bits and the samples keep step, so parts of the bit are never sampled. Another time per division changes the sample rate. |
| {{ says("Few samples a bit") }} | Fewer than four samples in each bit: read the edge times as rough. |
| {{ says("Edges faster than the sampling: shorten the time/div") }} | Jitter and edge times are upper limits (<), the width a lower one (>). |
