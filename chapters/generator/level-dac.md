{#! sources: wiki:Signal-Generator; wiki:Supported-Devices; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/capabilities.hpp; locales/en.json; screenshot generator-screen-703; screenshot generator-wave-703 !#}
On the ZT-703S, the output level is not set in volts. It is set by a level profile, and each profile is a set of
DAC codes. A DAC code is a number from 0 to 4095 that the converter turns into an output level. The four profiles
are {{ says("Dedicated") }}, {{ says("Low") }}, {{ says("High") }} and {{ says("Custom") }}.

{{ board.status }}

**What it is for.** Choosing how strong the ZT-703S output is, in the only terms the instrument uses for it: the
profile, and for Custom, the codes.

**When would I use it.** You want the output to be the factory's standard level, or a level you choose yourself.

{{ shot("generator-wave-703", "The Wave panel of the generator on the ZT-703S. Level reads Dedicated, and the Wave row is set to Sine.") }}

::: {.callout .jargon}
A **DAC code** is a step number for the digital-to-analogue converter that makes the output. Code 0 is the lowest
step and code 4095 the highest. The sources give the codes, not volts.
:::

### Choose a level profile

1. Hold {{ key("MODE") }} to open the generator screen.
2. Press {{ key("F1") }} to open the Wave panel. The Level row is on the first page.
3. Choose the **Level** row with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to open the list.
4. Choose a profile with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to keep it.
5. Press {{ key("F4") }} to go back.

The Params card on the generator screen shows the current level. Under the picture of the sine, a preview line says
what sets the level. For the Dedicated profile with a sine, the picture reads {{ says("DAC 600-3600, factory label 2.5V") }}.

### What the profiles mean

- **Dedicated** is the factory's own level for each shape. It is the default.
- **Low** and **High** are two fixed levels of the factory's firmware.
- **Custom** uses the codes you set yourself, from 0 to 4095. When Custom is chosen, the two rows {{ says("DAC min") }}
  and {{ says("DAC max") }} set the codes.

The volts shown with a profile, such as 2.5 V in the preview, are the factory's labels. They are not measured. The
sources do not give the output voltage for any profile, and the voltage at the output jack has not been measured.

### Square waves

For a square wave at the Dedicated level, there are two ways to make it. The row {{ says("Square out") }} chooses.

- **{{ says("Factory: DAC <1kHz") }}** is the default. Below 1 kHz the square is made by the DAC. From 1 kHz up, it is
  made by the timer as a logic-level PWM signal.
- **{{ says("PWM always") }}** makes every square by PWM, at every frequency.

There is also a preset named {{ says("Reference 1kHz") }}. It sets a 1 kHz square wave with 50 % duty.

### When it goes wrong

- **The output is not the voltage the label says.** The label is a factory caption. Measure the wave on the
  oscilloscope to know its size, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.
- **A Custom level is not what you expected.** Check the two codes, DAC min and DAC max. The preview line shows the
  codes in use.

::: {.callout .try}
Look at the preview line for Dedicated, then change the level to Custom. The preview line now shows the codes you
have set. Set the codes back to what they were, and choose Dedicated again.
:::
