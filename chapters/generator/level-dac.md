{#! sources: wiki:Signal-Generator; wiki:Supported-Devices; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/dac_scale.hpp; src:src/generator/waveform.cpp; src:src/ui/editors/generator_editor.cpp; src:src/application/instruments/generator_keys.cpp; docs/GENERATOR_SWEEP_BURST.md; locales/en.json; zoyi:generator (ZT-703S manual, PDF p24-25); screenshot generator-params-703; screenshot generator-level-703; screenshot generator-fullscale-703; screenshot generator-choice-drive-703 !#}
On the ZT-703S, the output level is set by a level profile and by DAC codes, not directly in volts. A DAC code is a
number from 0 to 4095 that the digital-to-analog converter turns into an output level. The four profiles are
{{ says("Dedicated") }}, {{ says("Low") }}, {{ says("High") }} and {{ says("Custom") }}. The volts you see on the
screen are worked out from the codes and from one setting, {{ says("Full scale") }}.

**What it is for.** Choosing how strong the output is: the profile, the codes behind it, and the volts shown for them.

**When would I use it?** You want the factory's standard level, or a level you set yourself, for a circuit or a probe
check.

{{ shot("generator-params-703", "The PARAMETERS panel of the generator on the ZT-703S. The Level row reads Dedicated, and Amplitude and Offset are in volts.") }}

::: {.callout .jargon}
A **DAC code** is a step number for the digital-to-analog converter that makes the output. Code 0 is the lowest step and
code 4095 the highest. The levels are codes, and the volts are their estimate.
:::

### Choose a level profile

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F3") }} to open the Params panel.
2. Choose the {{ says("Level") }} row with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to open the list.
3. Choose a profile with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to keep it. A small
   {{ says("<") }} marks the profile in force.
4. Press {{ key("F4") }} to go back.

{{ shot("generator-level-703", "The Level list on the PARAMETERS panel of the ZT-703S, with Dedicated marked as the value in force.") }}

On the generator screen, the preview line under the wave shows the range of volts that the codes in use reach, with the
word {{ says("DAC") }} in front of it. With any shape other than a square wave, {{ key("↑") }} and {{ key("↓") }} also step
through the profiles.

### What each profile sets

| Profile | Sine | Other shapes |
| --- | --- | --- |
| Dedicated | codes 600 to 3600 from 1 kHz up, 0 to 4000 below 1 kHz | 0 to 4000 |
| High | 0 to 4000 | 0 to 4000 |
| Low | 0 to 1600 | 0 to 1500 |
| Custom | the DAC min and DAC max you set | the same codes |

The profiles carry no factory voltage for the DAC. The volts on the screen come from the codes and the Full scale setting
below. We have not measured the output of any profile, and the manufacturer's manual for the ZT-703S does not give one.

### Amplitude and Offset

On the Params panel, {{ says("Amplitude") }} is the height of the wave, from its lowest point to its highest, in volts.
{{ says("Offset") }} is the middle of the range. Changing either one by a step (about 50 mV) selects {{ says("Custom") }},
and then the two rows {{ says("DAC min") }} and {{ says("DAC max") }} appear below Offset. Each step of Offset moves the whole
range. Each step of Amplitude widens or narrows it around its middle, until one end reaches a limit.

### Custom codes

With {{ says("Custom") }}, the rows {{ says("DAC min") }} and {{ says("DAC max") }} set the codes directly.

1. Press {{ key("F3") }} to open the Params panel, and choose the {{ says("DAC min") }} row.
2. Press {{ key("MENU") }} to start editing.
3. Press {{ key("←") }} or {{ key("→") }} to move the code one step, about 50 mV at the default Full scale. {{ key("↑") }}
   and {{ key("↓") }} move it further.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to put back the value you had.
5. Repeat the steps for {{ says("DAC max") }}.

The minimum cannot go above the maximum, and the top of the range cannot go above the highest code.

### Full scale

{{ says("Full scale") }} is the last row before Layout on the Params panel. It is the voltage at code 4095, taking 0 V at
code 0. Its default, 2.54 V, comes from one instrument. Every volt on the screen is an estimate until you measure it.

To set it on your own instrument, measure the output with the probe and the load you will use:

1. Set the level to {{ says("Custom") }}, with {{ says("DAC min") }} at 0 and {{ says("DAC max") }} at 4095.
2. Set a square wave at a frequency below 1 kHz, so that it is made from the DAC. Look at it on the oscilloscope, with DC
   coupling, and read its high level.
3. Press {{ key("F3") }}, choose {{ says("Full scale") }}, and press {{ key("MENU") }}. Use {{ key("←") }} or {{ key("→") }} to set
   the voltage you read, in 10 mV steps from 1.00 V to 2.60 V. Press {{ key("MENU") }} to keep it.
4. Set the level back to the profile you want.

Full scale changes the volts shown and the size of later steps. It does not change the codes, the running program, or the
codes that SCPI and CSV files use, which still run from 0 to 4095.

{{ shot("generator-fullscale-703", "The last page of the PARAMETERS panel of the ZT-703S, with the row Full scale at 2.54 V and Layout below it.") }}

### Square waves

The Params panel also has the row {{ says("Square out") }}. It is listed for every shape, but you can change it only for a
Dedicated square wave. For other outputs it shows the path in use and cannot be changed.

- **{{ says("Factory: DAC <1kHz") }}** is the default. Below 1 kHz the square is made from DAC samples. From 1 kHz up, a timer
  makes it with PWM, a logic-level signal.
- **{{ says("PWM always") }}** makes every Dedicated square wave with PWM, at every frequency.

A Dedicated square wave made with PWM uses no DAC codes. Its preview line gives a PWM logic level with the factory
caption, which is not a measured voltage.

{{ shot("generator-choice-drive-703", "The Square out list on the PARAMETERS panel of the ZT-703S, with Factory: DAC <1kHz marked as the value in force.") }}

The preset {{ says("Reference 1kHz") }}, also on the Params panel, sets a Dedicated square wave at 1 kHz with 50 % duty,
made with PWM.

### When it goes wrong

- **The output is not the voltage the screen says.** The volts are estimates from the Full scale setting. Measure the wave on
  the oscilloscope to know its size, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.
- **A Custom level is not what you expected.** Check the two codes, DAC min and DAC max. The preview line shows the volts of
  the codes in use.
- **Every volt changed after you edited Full scale.** That is what the setting does. Set it again from a measurement, or
  set it back to 2.54 V.

::: {.callout .try}
Press {{ key("F3") }} and look at the Level row. Then choose {{ says("Custom") }} and read the preview line on the generator
screen, which now shows the volts of the codes you have set. Set the level back to {{ says("Dedicated") }}.
:::
