{#! sources: physics: negative feedback from an op-amp's output to its minus input through two resistors sets a gain of one plus the feedback resistor over the other, with an error of that gain over the op-amp's own gain; above a frequency the op-amp's own gain falls, the gain-bandwidth product being the gain times that frequency; the output cannot change faster than the slew rate, so a sine of peak A at frequency f is clean only while 2 pi f A is under it (standard relations; no figure copied); datasheet:Texas Instruments, LM358 and family, SLOS068AB, revised October 2024, p10 (the open-loop gain, the gain-bandwidth product, the slew rate), through ex("ds-lm358"); circuits/circuits.yml (opamp) through tools/circuits.py (opamp_facts: the gain, the test frequency, the input height and the expected output) and course/examples.yml (feedback); circuits/parts.yml (the LM358's gbw and gbw_b: typical, TI's two kinds); this manual: practice/opamp (the circuit, its build and what flows through the generator's output), scope-bode/run, scope-measure/readouts, inside/blocks; board: no op-amp identified by its marking; figure feedback-loop !#}
{% set c = circuits["opamp"].facts %}
{% set l = ex("ds-lm358") %}
{% set f = ex("feedback") %}
### An op-amp's own gain

An op-amp amplifies the difference between its two inputs by a very large factor, its open-loop gain. The LM358's is {{ l.aol }} ({{ l.aol_condition }}, page {{ l.aol_page }}). A volt per millivolt is a thousand, so the typical is a hundred thousand, and the minimum a quarter of that. The part's own gain is huge and it differs from one part to the next, so no circuit can rest on it. The sheet states it for a 15 V supply, and ours runs on the 9 V battery.

### Feedback trades it for a steady gain

{{ figure("feedback-loop", "An op-amp with its output joined to its minus input through a feedback resistor R2, and from the minus input to the common through R1; the signal goes to the plus input. The gain is one plus R2 over R1.") }}

Join the output back to the minus input through R2, and the minus input to the common through R1. The op-amp then adjusts its output until its two inputs are nearly equal, and the gain from the plus input to the output is one plus R2 over R1. For the circuit of {{ ref("practice/opamp", "An op-amp amplifier") }} that is {{ c.gain }}. The op-amp's own gain enters only as an error, the circuit's gain over the op-amp's: {{ f.error_min }} at the sheet's minimum. The resistors set the gain, and the kit's are 1 %, so the gain lies between {{ f.gain_low }} and {{ f.gain_high }}.

### Two limits

The op-amp's own gain falls as the frequency rises. Its gain-bandwidth product is the gain times the frequency at which the gain falls: {{ l.gbw }} ({{ l.gbw_condition }}, page {{ l.gbw_page }}), typical only, with no minimum given. With feedback, a circuit of gain {{ c.gain }} holds it up to about {{ f.corner }}, and above that its gain is about the product over the frequency. The LM358B is another part: {{ c.gbw_b }} typical, and so {{ f.corner_b }}. Parts of other makers differ.

The output cannot change faster than the slew rate, {{ l.sr }} ({{ l.sr_condition }}, page {{ l.sr_page }}). A sine of peak A at frequency f changes at up to 2π f A, so it is clean only while its peak is under the slew rate over 2π f. Above that the output turns into a triangle. At the frequency of step 3 that peak is {{ f.slew_peak }}.

### Measure it

You need the amplifier of {{ ref("practice/opamp", "An op-amp amplifier") }}, built as that section says with the generator last, both probes at X1, and its meter. That section says what flows through the generator's output.

1. Set a sine wave of {{ c.f_test }}. {% if board.id == "zt703s" %}The ZT-703S has no amplitude in volts: its level is a profile of codes, so start with Low, as {{ ref("practice/opamp", "An op-amp amplifier") }} does. {% else %}Set the ZT-706S's amplitude to about {{ c.gen_start }}, as that section does. {% endif %}The gain is a ratio, so the input need not be any one height. What matters on both boards is that channel 2 stays under the slew bound this section prints for the frequency, and well above the trace's noise. Read both heights, as {{ ref("scope-measure/readouts", "Choose the readouts") }} explains, and divide the output's by the input's. That is the gain at {{ c.f_test }}: the circuit's corner is at {{ c.low_cutoff }}, far below it, so the frequency is in the flat part.
2. Raise the frequency to {{ f.f_high }}. {% if board.id == "zt703s" %}The ZT-703S makes it in either profile ({{ ref("generator/waveforms", "Waveform and frequency") }} gives its limits). If even the Low profile puts channel 2 over the slew bound, the ratio reads low, and the try box shows why.{% else %}The ZT-706S makes it at the low amplitude used here ({{ ref("generator/level-module", "Output level") }} gives its table).{% endif %} Adjust the level if you must, since the generator's level need not hold, keep channel 2 under the slew bound and well above the noise, and read both heights.
3. Divide again. This is the gain at {{ f.f_high }}.

**Check.** At {{ c.f_test }} the gain is {{ c.gain }}, between {{ f.gain_low }} and {{ f.gain_high }} for 1 % resistors. At {{ f.f_high }} the gain is about the product over the frequency: {{ f.gain_hi_freq }} for the LM358 and {{ f.gain_hi_freq_b }} for the LM358B, so for an input of {{ c.ch1_target }} the output is about {{ f.out_high }} peak to peak for the LM358 and {{ f.out_high_b }} for the LM358B. That is under the slew limit of {{ f.slew_pp }} peak to peak at that frequency, so the limit that acts is the gain-bandwidth product, not the slew rate. The sheet gives the product as typical only, so expect only a rough match, and read your chip's kind from its marking.

::: {.callout .try}
At {{ f.f_high }}, raise the generator's amplitude until channel 2's peaks turn into straight slopes. The limit that acts is now the slew rate. Measure the slope with two cursors, as {{ ref("scope-measure/cursors", "Cursors") }} explains: it should be near that slew rate.
:::

### In the instrument

{% if board.inside is defined %}The instrument's two input channels pass through a front end before the converter ({{ ref("inside/blocks", "What the drawing shows") }}). We have not identified an op-amp on our board by its marking.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
