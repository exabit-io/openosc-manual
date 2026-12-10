{#! sources: physics: a comparator's output is high or low as one input is above or below the other, and positive feedback from the output to the reference input gives two switching levels, one rising and one falling; datasheet:Texas Instruments, LM358 and family, SLOS068AB, revised October 2024 (p3: pins; p5: the recommended common-mode voltage, V− to V+ − 2 V over 0 to 70 °C; p10: at 5 V, the positive rail at most 1.5 V below V+ with a load of 2 kΩ or more, the negative rail at most 20 mV with a load of 10 kΩ or less; ds-lm358); datasheet:onsemi, MC78L00A Series, MC78L00A/D, Rev. 21, July 2025 (p2: the standard application's input and output capacitors, cin and co; p3: the 5 V output over the whole temperature range, and 4.75 V to 5.25 V over it, the lower limit used for the low-rail levels; ds-mc78l05a); circuits/parts.yml (u-opamp; u-reg, the 78L05; the potentiometer; the resistors; c-330n and c-100n); course/examples.yml (comparator-levels and comparator-levels-low, worked out from these values); this manual: switching/opamp, practice/relaxation, chips/inputs-outputs, power/regulator, dmm-functions/dc-voltage, dmm-first/battery, practice/building, bench/safe, bench/kit, bench/breadboard !#}
{% set c = ex("comparator-levels") %}
{% set cl = ex("comparator-levels-low") %}
{% set d = ex("ds-lm358") %}
{% set r = ex("ds-mc78l05a") %}
A comparator compares two voltages and says which is higher. Its output is high when the input on one side is above the input on the other, and low when it is below. Noise near the level makes such a switch chatter, so the usual cure is hysteresis: positive feedback from the output to the reference input, which gives two levels, one rising and one falling. {{ ref("switching/opamp", "Feedback") }} gives the op-amp's own gain, and {{ ref("practice/relaxation", "An oscillator from one op-amp") }} uses one op-amp as a comparator in this way.

**What it teaches.** That a comparator switches at a level, that noise near the level makes it chatter, and that hysteresis gives two levels with a gap between them.

### What you need

You need the multimeter and its two test leads, two clip leads ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}, from {{ ref("bench/kit", "What to buy") }}), the kit's 9 V battery with its clip, the LM358, the kit's 78L05 regulator, the potentiometer, four resistors of {{ c.r_top }} (the series resistor, the divider's top and its two bottom resistors), one of {{ c.r_fb }} for the feedback, a 330 nF and a 100 nF ceramic capacitor for the regulator, and the breadboard.

### The supply: 5 V from the 78L05

The 78L05 takes the 9 V battery at its input, which is inside its sheet's {{ r.vi_range }}, and gives 5 V at its output ({{ ref("power/regulator", "The linear regulator") }} explains the part). Its sheet gives the output as {{ r.vo_all }} over the whole temperature range. The sheet's standard application puts {{ r.cin }} at the input, which it needs if the regulator is an appreciable distance from the supply filter, and {{ r.co }} at the output, which is not needed for stability and improves the transient response. We fit both, as the regulator section draws them. We run the comparator from that 5 V, because the LM358's own output swing is printed for 5 V, and the levels below are bounded by that printed swing.

### The inputs and the output

The LM358 has two op-amps; we use the first. Its pins are {{ d.pins }}. Pin 8 goes to the 5 V rail and pin 4 to the ground row.

The LM358's recommended common-mode input range is {{ d.vcm_rec }} ({{ d.vcm_rec_condition }}, page {{ d.vcm_rec_page }}). At 5 V that is 0 V to {{ c.vcm_hi }}, so both inputs must stay inside it.

The potentiometer's wiper goes to pin 2, the negative input, and its top leg goes to the 5 V rail through a series resistor of {{ c.r_top }}. The wiper's span is therefore {{ c.span_lo }} to {{ c.span_hi }}, inside the range above. The reference goes to pin 3, the positive input: a divider from the 5 V rail: one resistor of {{ c.r_top }} on top, and below it two of the same in parallel. That gives {{ c.ref }}. The feedback resistor of {{ c.r_fb }} goes from pin 1, the output, to the divider's junction.

The second op-amp is not used. A floating input reads whatever the stray fields around it set, so tie it off as {{ ref("practice/relaxation", "An oscillator from one op-amp") }} does at its step 6: join pin 7 to pin 6, and join pin 5 to pin 3, which sits at {{ c.ref }}. {{ ref("chips/inputs-outputs", "An input must be held") }} gives the reason.

{{ figure("comparator-levels", "The output against the wiper's voltage as the knob turns: two switching levels with a gap between them, and the output high below the lower level.") }}

### Measure it: the supply and the reference

1. With the battery off, build the circuit: the potentiometer with one end in the ground row and its top leg to the series resistor, the series resistor from the 5 V rail, the wiper to pin 2, the divider to pin 3, the feedback resistor from pin 1 to the divider's junction, and the second op-amp tied off as above. Put the 78L05 with its input from the battery's plus and its output to the 5 V rail, its 330 nF capacitor from the input to the ground row, and its 100 nF capacitor from the output to the ground row. Before the battery is clipped on, check the 78L05's three legs ({{ r.pins }}) against the drawing in {{ ref("power/regulator", "The linear regulator") }}. Clip the battery on last, as {{ ref("practice/building", "How to build a circuit") }} says.
2. With both leads lifted, select DC volts, check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}, and clip the black lead on the ground row and the red lead on the 5 V rail. Read it. It should be close to {{ c.supply }}, within the regulator's sheet figure. Lift both leads.
3. Clip the black lead on the ground row and the red lead on the divider's junction. Read the reference. Without the feedback resistor it would be close to {{ c.ref }}, worked out from the resistors. With the feedback resistor in place, it sits between the two levels below, which depend on the output. Lift both leads.

### Measure it: the switch

4. Clip the black lead on the ground row and the red lead on the row of pin 1, the output. The leads stay where they are while you turn the knob.
5. Turn the knob slowly from one end to the other. The output is high while the wiper is below the reference, and it drops to near 0 V as the wiper passes the rising level, {{ c.vh }}.
6. Turn it back. The output rises again as the wiper falls past the falling level, {{ c.vl }}. The gap between the two is {{ c.gap }}.

**Check.** The output high is {{ d.vout_high_max }}, so it reads no lower than the supply you read in step 2 less that drop (LM358, page {{ d.vout_high_max_page }}, {{ d.vout_high_max_condition }}). The output low is {{ d.vout_low_max }} (page {{ d.vout_low_max_page }}, {{ d.vout_low_max_condition }}). Our load is the feedback resistor of {{ c.r_fb }} with the divider behind it. That is lighter than the sheet's 2 kΩ on the high side, and a lighter load gives a high output at least as high, so the printed figure still bounds it. On the low side it is lighter than the sheet's 10 kΩ, and a lighter load gives a lower low level, so the printed figure still bounds it.

### Hysteresis

The feedback resistor makes the level depend on the output. While the output is high, the reference is raised slightly, and while it is low, lowered. The wiper must go past the raised level to switch the output low, and back past the lowered level to switch it high.

One meter cannot read the output and the wiper at the same time, so read them in turn, and keep every lead on its clip.

7. Clip the red lead on the row of pin 1, and turn the knob up slowly until the output drops low. Stop there.
8. Clip the red lead on the row of pin 2, and read the wiper. This is the rising level, about {{ c.vh }}.
9. Clip the red lead back on the row of pin 1, and turn the knob down slowly until the output rises high. Stop there.
10. Clip the red lead on the row of pin 2, and read the wiper again. This is the falling level, about {{ c.vl }}. The difference between the two readings is the gap, {{ c.gap }}. The levels are worked for {{ c.supply }}. At the lower limit of the regulator's output, {{ cl.supply }}, the rising level is {{ cl.vh }} and the falling level is {{ cl.vl }}, from the same resistors. A lower supply lowers both, so use your reading from step 2.

### Noise near the level

Clip the battery off first, as {{ ref("bench/safe", "Stay safe while you build") }} says, and take the feedback resistor out. Clip the battery on last, set the knob so that the wiper sits near the reference, and touch the insulation of the wiper's jumper wire with a finger. The noise comes in through the body's capacitance all the same, and the output chatters between high and low. Clip the battery off, put the feedback resistor back, and clip the battery on last. Touch the same wire again: the output stays steady, because the wiper must move through the whole gap, {{ c.gap }}, before the output switches back.

### How it fails, and how the instrument shows it

- **A comparator with no feedback** chatters near its level, as above.
- **An output that stays high or low** whatever the knob does: check that the wiper is on pin 2 and the reference on pin 3, the right way round.
- **A 5 V rail that is not near 5 V** means the 78L05 is not working: check its three legs ({{ r.pins }}) against its drawing before the comparator is blamed.

We have not measured a comparator inside either instrument, so the levels above come from this circuit alone.

**Read more.** {{ book() }}.
