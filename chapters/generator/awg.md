{#! sources: docs/AWG.md; wiki:Signal-Generator; wiki:Recovery; locales/en.json; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/module_wave.hpp; release:v0.23.12; screenshot generator-wave-706; screenshot generator-wave-703 !#}
An arbitrary waveform is a shape you draw yourself. You write down one number for each point of the shape, put the
numbers in a text file, and the generator plays the shape over and over. Each number is a code from 0 to 4095, and
the codes set the height of the wave at each point, from the lowest to the highest.

{{ board.status }}

**What it is for.** Making any repeating shape that the six built-in shapes cannot give: a ramp with a bump, a burst,
a copy of a signal you recorded.

**When would I use it.** You have a shape in mind that is not sine, square, triangle, half sine, positive sine or
sawtooth, and you want the generator to repeat it.

::: {.callout .jargon}
A **sample** is one point of the shape. The **sample rate** is how many points the generator moves through each
second. The **repetition frequency** is the sample rate divided by the number of points: the shape repeats that many
times a second.
:::

{% if board.id == "zt706s" %}
{{ shot("generator-wave-arbitrary-706", "The Wave panel with Arbitrary chosen, before a file is loaded. The Amplitude row says the codes 0 to 4095 are sent as 8-bit values, and the Sample rate card shows the rate in use.") }}
{% endif %}{% if board.id == "zt703s" %}
{{ shot("generator-wave-arbitrary-703", "The Wave panel with Arbitrary chosen, before a file is loaded. The Level row says the file's codes go to the DAC as 0 to 4095, and the Sample rate card shows the rate in use.") }}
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


### Put the file on the instrument

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F1") }} to open the Wave panel, and open the
   {{ says("AWG file") }} row once. This creates the folder for the files, which is named `/openosc/AWG`.
2. Open {{ ref("install/recovery", "Recovery") }}. Either hold {{ key("F2") }} while you switch the instrument on, or choose
   {{ menu("Settings", "Files & USB", "Recovery / USB files") }} from the application. Recovery shows the storage as a
   USB drive on the computer.
3. Copy your `.csv` file into `/openosc/AWG` on that drive. Eject the drive on the computer, then start the application
   again. How Recovery is used for updates is in {{ ref("install/updating", "Updating later") }}.

### Play the file

1. Hold {{ key("MODE") }} to open the generator screen, and press {{ key("F1") }} to open the Wave panel.
2. Choose the shape {{ says("Arbitrary") }}. The Wave card shows it as AWG.
3. Choose the {{ says("AWG file") }} row and press {{ key("MENU") }}. Choose your file with {{ key("↑") }} or
   {{ key("↓") }}, and press {{ key("MENU") }} to load it.
4. Press {{ key("F2") }} to open the sample-rate editor. Set the sample rate to 20 000 S/s, and press {{ key("MENU") }} to apply it.
5. Press {{ key("F4") }}, which reads {{ says("Back") }} here, to go back to the generator screen. There, press
   {{ key("F4") }}, which reads {{ says("Output") }}, to turn the output on. The shape starts to repeat.

The repetition frequency is the sample rate divided by the number of points.

The table lives in the instrument's memory. After you restart the instrument, load the file again before you play it.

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
OpenOSC is in active development. The ZT-706S arbitrary waveform output has not been run on hardware yet. Its frames
follow the stock firmware's protocol, and its sample rates and levels are nominal.
:::
{% endif %}

### When it goes wrong

- **The file is refused.** The instrument says why. The reasons are the ones the screen uses, for example that a line is
  not a code from 0 to 4095, that a code is above 4095, that there are too few or too many codes for the model, that the
  file is not a text file, or that it is larger than 64 KiB. Fix the file and copy it again.
- **Nothing comes out.** Check that the output reads {{ says("On") }} on the generator screen, and that the file is loaded. A restart
  clears the table, so load it again.
- **The shape repeats too fast or too slowly.** The repetition frequency is the sample rate divided by the number of
  points. Change the sample rate with {{ key("F2") }}, or the file's number of points.

::: {.callout .try}
Make the 20-point file above, and copy it to the instrument as shown. Load it, set the sample rate to 20 000 S/s, and
turn the output on. The wave should repeat 1000 times a second. Look at it on the oscilloscope, with the probe on the
output as in {{ ref("generator/what-for", "What a signal generator is for") }}.
:::
