{#! sources: wiki:Signal-Generator; wiki:Controls; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/capabilities.hpp:18-19; src:src/ui/editors/generator_editor.cpp; src:src/application/instruments/generator_keys.cpp; docs/GENERATOR_SWEEP_BURST.md; locales/en.json; screenshot generator-wave-706; screenshot generator-wave-703 !#}
The generator makes six built-in shapes, and you choose the shape and the frequency. The shape is chosen in the
Wave panel. The frequency is set with the Frequency editor, one digit at a time. Duty is the share of each cycle
that a square wave spends high, and it is set in the Params panel.

**What it is for.** Choosing the shape and the speed of the signal you send out.

**When would I use it?** You need a sine for a test, or a square wave to check a probe, or a particular frequency
to match a circuit you are checking.

::: {.callout .jargon}
{{ says("Duty") }} is the share of one cycle that a square wave spends at its high level. A duty of 50 % means the high and
low parts are the same length.
:::

{% if board.id == "zt706s" %}
{{ shot("generator-wave-706", "The Wave panel of the generator: the Wave row is set to Sine, Duty is not available for a sine, and Amplitude is 3.0 V (max 5.0) nominal.") }}
{% endif %}{% if board.id == "zt703s" %}
{{ shot("generator-wave-703", "The Wave panel of the generator: the Wave row is set to Sine, Duty is not available for a sine, and Level is Dedicated.") }}
{% endif %}

### Choose the shape

1. Hold {{ key("MODE") }} to open the generator screen, as in {{ ref("generator/what-for", "What a signal generator is for") }}.
2. Press {{ key("F1") }}. The Wave panel opens, with the Wave row selected.
3. Press {{ key("MENU") }} to open the list of shapes. Choose one with {{ key("↑") }} or {{ key("↓") }}.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }}, which reads {{ says("Back") }}, to go back to the generator screen.

The six shapes are named on the screen as {{ says("Sine") }}, {{ says("Square") }}, {{ says("Triangle") }},
{{ says("Half sine") }}, {{ says("Positive sine") }} and {{ says("Sawtooth") }}.

### Set the frequency

1. Press {{ key("F2") }}. The frequency editor opens. The large digits are the frequency you are setting.
2. Press {{ key("←") }} or {{ key("→") }} to choose a digit. Press {{ key("↑") }} or {{ key("↓") }} to change it.
3. Press {{ key("F2") }} again to switch the unit between Hz, kHz and MHz.
4. Press {{ key("MENU") }} to apply the frequency. Press {{ key("F4") }} to cancel.

On the generator screen itself, {{ key("←") }} and {{ key("→") }} step the frequency along a fixed list: 1, 2 to 9,
then 10 times larger, and so on. So 900 Hz is followed by 1 kHz, then 2 kHz.

The generator screen shows the frequency it is making, after the word Applied. The frequency you set and the
frequency applied can differ when the instrument cannot make your value exactly.

### Set the duty of a square wave

Duty is set only for a square wave. For the other shapes the Duty row reads {{ says("Not available") }}.

1. Press {{ key("F3") }} to open the Params panel. Its {{ says("Duty") }} row is there. The Wave panel has no Duty row.
2. Choose the {{ says("Duty") }} row and press {{ key("MENU") }} to start editing.
3. Press {{ key("←") }}, {{ key("→") }}, {{ key("↑") }} or {{ key("↓") }} to change the value.
4. Press {{ key("MENU") }} to keep it, or {{ key("F4") }} to put back the value you had.

{% if board.id == "zt706s" %}
On the ZT-706S, the duty of a square wave can be set from 1 % to 100 %, and each step is 1 %. At 100 % the output
stays at its high level and does not go low.
{% endif %}{% if board.id == "zt703s" %}
On the ZT-703S, the duty of a square wave can be set from 0 % to 100 %, and each step is 0.5 %.
{% endif %}

### How high the frequency can go

{{ place("highest") }}Each shape has a highest frequency. The instrument will not go above it. The Frequency row of the Wave
panel shows the highest frequency of the shape in brackets, as the pictures above show.

{% if board.id == "zt706s" %}
| Shape | Highest frequency on the ZT-706S |
| --- | --- |
| Sine | 10 MHz, at a low amplitude |
| Square | 2 MHz |
| Triangle | 2 MHz |
| Half sine | 2 MHz |
| Positive sine | 2 MHz |
| Sawtooth | 200 kHz |

The sine's figure holds only at a low amplitude: the highest sine depends on the amplitude as well. That is explained in
{{ ref("generator/level-module", "Output level") }}.
{% endif %}

{% if board.id == "zt703s" %}
| Shape | Highest frequency on the ZT-703S |
| --- | --- |
| Sine | 344 kHz |
| Square | 1 MHz, with the Dedicated level; 100 kHz otherwise |
| Triangle | 100 kHz |
| Half sine | 129 kHz |
| Positive sine | 294 kHz |
| Sawtooth | 100 kHz |

In the 200/100 profile, the sine and the positive sine go no higher than 223.2 kHz. The profiles are explained in
{{ ref("scope-controls/performance", "Performance profiles") }}.
{% endif %}

If you set a frequency above the highest one for the shape, the instrument lowers it to that highest frequency. The
note {{ says("Frequency clamped to shape maximum") }} says so.

### When it goes wrong

- **The frequency is not the one you set.** Look for the note {{ says("Frequency clamped to shape maximum") }}. The
  shape's highest frequency is lower than your value.
- **The square wave looks like a different shape on the scope.** Check the shape in the Wave panel. Then check the
  time per division, as in {{ ref("scope-first/what-it-shows", "What the grid means") }}.

::: {.callout .try}
Set a square wave at 1 kHz. Look at it on the oscilloscope, count the divisions across one wave, and note the number.
Then set 2 kHz on the generator and count again. The second count should be about half the first.
:::
