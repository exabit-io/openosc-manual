{#! sources: docs/AWG.md; docs/GENERATOR_SWEEP_BURST.md; wiki:Signal-Generator; wiki:Recovery; locales/en.json; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/module_wave.hpp; src:src/ui/editors/generator_editor.cpp; release:v0.24.3; docs/WAVEFORM_CLONE.md; src:src/application/data_actions.cpp; screenshot generator-wave-arbitrary-706; screenshot generator-wave-arbitrary-703; screenshot generator-browser-703 !#}
An arbitrary waveform is a shape you draw yourself. You write down one number for each point of the shape, put the
numbers in a text file, and the generator plays the shape over and over. Each number is a code from 0 to 4095, and
the codes set the height of the wave at each point, from the lowest to the highest.

{{ board.status }}

**What it is for.** Making any repeating shape that the six built-in shapes cannot give: a ramp with a bump, a burst,
a copy of a signal you recorded. For a copy, the oscilloscope can make the wave for you, with no file to write:
{{ ref("scope-measure/waveform-clone", "Waveform clone") }}.

**When would I use it?** You have a shape in mind that is not sine, square, triangle, half sine, positive sine or
sawtooth, and you want the generator to repeat it.

::: {.callout .jargon}
A **sample** is one point of the shape. The **sample rate** is how many points the generator moves through each
second. The **repetition frequency** is the sample rate divided by the number of points: the shape repeats that many
times a second.
:::

{% if board.id == "zt706s" %}
{{ shot("generator-wave-arbitrary-706", "The WAVEFORM panel with Arbitrary chosen, before a file is loaded. The AWG file row says None, and the sample rate is shown.") }}
{% endif %}{% if board.id == "zt703s" %}
{{ shot("generator-wave-arbitrary-703", "The WAVEFORM panel with Arbitrary chosen, before a file is loaded. The AWG file row says None, and the sample rate is shown.") }}
{% endif %}

### Make the file

The file is plain text with one code on each line. Use a spreadsheet or a text editor, and save it as a CSV file.

- Each line holds one code from 0 to 4095. Write a plain whole number, with no spaces or units.
- The first line may be a column heading, such as `code`.
- Lines that start with `#` are comments and are ignored. Blank lines are allowed.
- Both LF and CRLF line endings work.

This file has a heading and 20 points. It rises from the lowest code to the highest, in even steps. Both models accept
20 points: the ZT-703S accepts from 2 to 1024, and the ZT-706S from 20 to 255.

```csv
code
0
216
431
647
862
1078
1293
1509
1724
1940
2155
2371
2586
2802
3017
3233
3448
3664
3879
4095
```

At a sample rate of 20 000 S/s, this table repeats 1000 times a second on either model.

To have the rate suggested when you load the file, end its name with a number and `Sps`, `kSps` or `MSps` before the
`.csv`. `Sweep_8192Sps.csv` and `Sweep_8.192kSps.csv` both suggest 8192 samples per second. The suggestion comes only for a
whole number of samples per second that the clock supports and that differs from the current rate. It sets the sample
rate, not the repetition frequency.

### Put the file on the instrument

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F1") }} to open the Wave panel, and open the
   {{ says("AWG file") }} row once. This creates the folder for the files, which is named `/openosc/AWG`.
2. Open {{ ref("install/recovery", "Recovery") }}. Either hold {{ key("F2") }} while you switch the instrument on, or choose
   {{ menu("Settings", "Files & USB", "Recovery / USB files") }} from the application. Recovery shows the storage as a
   USB drive on the computer.
3. Copy your `.csv` file into `/openosc/AWG`, or into a folder inside it, on that drive. Eject the drive on the computer,
   then start the application again. How Recovery is used for updates is in {{ ref("install/updating", "Updating later") }}.

### Play the file

1. Hold {{ key("MODE") }} to open the generator screen, and press {{ key("F1") }} to open the Wave panel.
2. Choose the shape {{ says("Arbitrary") }}. The Wave card shows it as AWG.
3. Choose the {{ says("AWG file") }} row and press {{ key("MENU") }}. The file list opens. Press {{ key("MENU") }} on a folder
   to open it, or on `../` to go up. Highlight a CSV to see its name, its curve and its point count, or the error in the
   file. Browsing leaves the loaded table and the running output as they are.

{% if board.id == "zt703s" %}
{{ shot("generator-browser-703", "The AWG FILES list on the ZT-703S, with a file highlighted and its curve in a small box beside it.") }}
{% endif +%}

4. Press {{ key("MENU") }} on your CSV to load it. With the output off, loading selects {{ says("Arbitrary") }} and leaves the
   output off. With the output on, the screen asks {{ says("Change live output?") }}. Answer it to replace the waveform;
   {{ says("Cancel") }} or {{ key("F4") }} returns to the file list and keeps the current one.
5. If the screen offers a rate from the file name, choose it. Otherwise keep {{ says("Use current rate") }}. You can change
   the rate later with {{ key("F2") }} on the generator screen.
6. Press {{ key("F4") }}, which reads {{ says("Back") }} here, to go back to the generator screen. There, press
   {{ key("F4") }}, which reads {{ says("Output") }}, if the output is off. The shape starts to repeat.

In the Wave list, highlighting a shape previews it beside its name. Highlight {{ says("Arbitrary") }} to see the table you
loaded. Press {{ key("MENU") }} to use it, or {{ key("F4") }} to keep the current waveform.

The repetition frequency is the sample rate divided by the number of points.

### The limits for each model

{% if board.id == "zt703s" %}
| | ZT-703S |
| --- | --- |
| Points in one file | 2 to 1024 |
| How the codes are sent | 12-bit DAC, one code for each output update |
| Sample rate | 1 S/s to 6.25 MS/s at 200 MHz; 10 MS/s at 280 or 360 MHz |

The rate that the instrument applies can be a little different from the one you set, because the DAC timer has steps.
{% endif %}{% if board.id == "zt706s" %}
| | ZT-706S |
| --- | --- |
| Points in one file | 20 to 255 |
| How the codes are sent | Each code is sent as the nearest 8-bit value, from 0 to 255 |
| Sample rate | 1 S/s to 200 MS/s, nominal |

::: {.callout}
OpenOSC is in active development. The firmware's own hardware check of this output was made on a ZT-706S with a GD32H737
processor: a 32-point waveform at 32 and 64 kS/s, with CH1 measuring about 1 and 2 kHz at 25 % duty. The module's voltage
scale and its maximum sample rate are not verified. The sources record no run on the STM32 instrument this manual describes.
:::
{% endif %}

What the codes give in volts, as far as we know it, is in
{{ ref("scope-measure/waveform-clone#how-high", "How high the output goes") }}. Measure the output before you connect it to a circuit.

### What happens at a restart

- **The loaded CSV is read again.** After a successful load, OpenOSC saves the file's path, relative to `/openosc/AWG`, with
  the other settings when you switch off. At power-up it reads that file again and keeps its shape and sample rate. Keep the
  CSV on the drive: if you replace it, the new file plays after the next start.
- **An uploaded table is not kept.** A table sent over SCPI with `SOUR:ARB:DATA` lives in memory only. After a restart, upload
  it again. An upload clears the saved CSV name.
- **A cloned wave** that you sent and did not save behaves like an upload: the {{ says("AWG file") }} row reads
  {{ says("USB data, {points} pts") }}, with your number of points, and the saved CSV name is cleared. Saved as an AWG file
  straight after sending, before you leave the panel, it is read again like any CSV.
- **Restore last.** With {{ menu("Settings", "Device", "Power", "Generator", "Generator at startup") }} set to
  {{ says("Restore last") }}, an active Arbitrary output comes back only after its file passes the check. A missing or
  invalid file gives a warning that begins AWG file not loaded, and leaves Arbitrary unloaded and the output off.

### When it goes wrong

- **The file is refused.** The instrument says why. The reasons are the ones the screen uses, for example that a line is
  not a code from 0 to 4095, that a code is above 4095, that there are too few or too many codes for the model, that the
  file is not a text file, or that it is larger than 64 KiB. Fix the file and copy it again.
- **Nothing comes out.** Check that the output reads {{ says("On") }} on the generator screen, and that the AWG file row
  shows the file's name, not {{ says("None: MENU to load") }}.
- **The warning AWG file not loaded appears at start-up.** The saved file was moved, renamed or made invalid.
  Copy it back, or load another file.
- **The shape repeats too fast or too slowly.** The repetition frequency is the sample rate divided by the number of
  points. Change the sample rate with {{ key("F2") }}, or the file's number of points.

::: {.callout .try}
Make the 20-point file above, and copy it to the instrument as shown. Load it, set the sample rate to 20 000 S/s, and
turn the output on. The wave should repeat 1000 times a second. Look at it on the oscilloscope, with the probe on the
output as in {{ ref("generator/what-for", "What a signal generator is for") }}.
:::
