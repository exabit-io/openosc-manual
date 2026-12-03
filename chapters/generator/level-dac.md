{#! sources: wiki:Signal-Generator; wiki:Supported-Devices; src:include/openosc/generator/waveform.hpp; src:src/generator/waveform.cpp:69-78; src:src/ui/editors/generator_editor.cpp:24-25; src:src/ui/editors/generator_editor.cpp:136-146; src:src/application/instruments/generator_keys.cpp; zoyi:generator (ZT-703S manual, PDF p24-25); locales/en.json; screenshot generator-screen-703; screenshot generator-wave-703 !#}
On the ZT-703S, the output level is set by a level profile, not in volts. Each profile is a range of DAC codes. A DAC
code is a number from 0 to 4095 that the digital-to-analog converter turns into an output level. The four profiles are
{{ says("Dedicated") }}, {{ says("Low") }}, {{ says("High") }} and {{ says("Custom") }}.

**What it is for.** Choosing how strong the output is, in the terms the instrument uses for it: the profile, and for
Custom, the codes.

**When would I use it.** You want the factory's standard level, or a level you set yourself, for a circuit or a probe
check.

{{ shot("generator-wave-703", "The Wave panel of the generator on the ZT-703S. The Level row reads Dedicated, and the Wave row is set to Sine.") }}

::: {.callout .jargon}
A **DAC code** is a step number for the digital-to-analog converter that makes the output. Code 0 is the lowest step and
code 4095 the highest. The levels are codes, not volts.
:::

### Choose a level profile

1. Hold {{ key("MODE") }} to open the generator screen. Press {{ key("F1") }} to open the Wave panel.
2. Choose the {{ says("Level") }} row with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to open the list.
3. Choose a profile with {{ key("↑") }} or {{ key("↓") }}, and press {{ key("MENU") }} to keep it.
4. Press {{ key("F4") }} to go back.

The Params card on the generator screen shows the current level. Under the picture of the wave, a preview line says what
sets the level. For a sine at 1 kHz or above on the Dedicated profile, it reads
{{ says("DAC 600-3600, factory label 2.5V") }}.

On the generator screen, with any shape other than a square wave, {{ key("↑") }} and {{ key("↓") }} also step through the
profiles.

### What each profile sets

| Profile | Sine | Other shapes | Factory label |
| --- | --- | --- | --- |
| Dedicated | codes 600 to 3600 from 1 kHz up, 0 to 4000 below 1 kHz | 0 to 4000 | 2.5 V |
| High | 0 to 4000 | 0 to 4000 | 2.5 V |
| Low | 0 to 1600 | 0 to 1500 | 1.0 V |
| Custom | the DAC min and DAC max you set | the same codes | none |

The volts in the last column are the factory's captions for each profile. They are not measured amplitudes. The
manufacturer's manual for the ZT-703S does not give the output voltage of any profile, and the voltage at the signal
generator output port has not been measured.

### Custom codes

With {{ says("Custom") }}, the two rows {{ says("DAC min") }} and {{ says("DAC max") }} set the codes. They are on the Params
panel.

1. Press {{ key("F3") }} to open the Params panel.
2. Choose the {{ says("DAC min") }} row, and press {{ key("MENU") }} to start editing.
3. Press {{ key("↑") }}, {{ key("↓") }}, {{ key("←") }} or {{ key("→") }} to change it. Each step moves the code by 25.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to put back the value you had.
5. Repeat the steps for {{ says("DAC max") }}.

Changing either row switches the level to Custom. The minimum cannot go above the maximum, and the maximum cannot go above
4095.

### Square waves

The Params panel also has the row {{ says("Square out") }}. The row is always listed. You can change it only for a
Dedicated square wave. For other outputs it shows the path in use and cannot be changed.

- **{{ says("Factory: DAC <1kHz") }}** is the default. Below 1 kHz the square is made from DAC samples. From 1 kHz up, a timer
  makes it with PWM, a logic-level signal.
- **{{ says("PWM always") }}** makes every Dedicated square wave with PWM, at every frequency.

A Dedicated square wave made with PWM uses no DAC codes.

The preset {{ says("Reference 1kHz") }}, also on the Params panel, sets a Dedicated square wave at 1 kHz with 50 % duty,
made with PWM.

### When it goes wrong

- **The output is not the voltage the label says.** The label is a factory caption. Measure the wave on the oscilloscope to
  know its size, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.
- **A Custom level is not what you expected.** Check the two codes, DAC min and DAC max. The preview line shows the codes in
  use.

::: {.callout .try}
Look at the preview line for Dedicated, then change the level to Custom. The preview line now shows the codes you have set.
Set the codes back to what they were, and choose Dedicated again.
:::
