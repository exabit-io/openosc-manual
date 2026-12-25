{#! sources: circuits/circuits.yml (transistor-switch, led); circuits/parts.yml (q-npn, led-red, r-10k, r-1k); tools/circuits.py (switch facts, draw_switch); course/examples.yml (ohm-loop-10k: the battery over R1); book citations are printed by book() from the manual's data, and the writer of this amendment opened neither book; this manual: practice/building, generator/waveforms, generator/level-dac, generator/level-module, scope-first/auto-setup, scope-first/probe, scope-trigger/edge, scope-controls/vertical, scope-controls/horizontal, scope-measure/readouts, scope-measure/cursors, dmm-functions/continuity-diode !#}
{% set c = circuits["transistor-switch"].facts %}
{% set drive = c.drive_dac if board.id == "zt703s" else c.drive %}
{% set base_current = c.base_current_dac if board.id == "zt703s" else c.base_current %}
{% set led = circuits["led"].facts %}
{% set x = ex("ohm-loop-10k") %}
{% set q = ex("ds-2n3904") %}
A transistor can work as a switch. A small current into its base lets a much larger current flow from its collector
to its emitter, and when the base current is large enough the transistor is fully on. Here the generator's square
wave drives the base current through R1. While the wave is high, the transistor conducts and the LED lights. While it is low, the
LED goes out.

**What it teaches.** How a transistor is switched fully on and off by its base, what its collector does in each
state, and why the LED lights only while the transistor conducts.

{{ circuit("transistor-switch", "A transistor as a switch. The generator's signal goes to the base through a resistor. The LED and its resistor run from the supply to the collector, with the LED's longer leg towards the resistor. Channel 1 shows the signal, and channel 2 shows the collector.") }}

### What you need

{{ bom("transistor-switch") }}

You also need both probes.

### Test the LED first

Do this before anything else is built or powered. You need the two clip leads from the kit and two jumper wires
({{ ref("bench/kit", "What to buy") }}): see {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}. Push the LED into two rows that the circuit will not use, its longer leg, usually the
anode, in one row and its shorter leg in the other.

If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, plug the black lead
into COM and the red lead into VΩHz, and turn the multimeter to the diode test, not to continuity: the hint at the top
reads {{ says("COM+V") }}. Continuity beeps for a path and cannot tell you which way round an LED is. The diode test shows
the LED's forward voltage when current can pass, and {{ says("OL") }} when it cannot.

1. Clip the black lead on the row of the LED's shorter leg first. Then clip the red lead on the row of its longer leg.
   Check that neither clip touches the other. A forward voltage shows.
2. Lift both clips, and clip them on the other way round, the black one first: {{ says("OL") }} shows. See
   {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.
3. Lift both clips, take the LED and the jumpers out, and press {{ key("MODE") }} to go back to the scope.

### Build it

Check the transistor's pins before anything is connected to the generator. The 2N3904's sheet numbers its legs {{ q.pins }}
({{ q.pins_condition }}, page {{ q.pins_page }}): with the flat face towards you and its legs pointing down, they run in that order from
the left. Other transistors have a different order, so read the marking on yours before you use this order.

1. Push **Q1** into the breadboard with its three legs in three different rows. Join the emitter's row to the ground
   row with a wire.
2. Put **R1** with one leg in the row of the base leg of Q1 and its other leg in a free row. The generator's signal
   will join that free row.
3. Put **D1** from the collector row, with its longer leg towards **R2** and its shorter leg in the collector row.
4. Put **R2** between the +9 V rail and the longer leg of D1.
5. Clip the channel 2 probe to the collector row. Clip the channel 1 probe to the free row where the signal enters R1.
   Clip both ground clips to the ground row, and connect the generator's ground there too.
6. Check every wire against the drawing, and check Q1's legs once more: the emitter, the base and the collector, from
   left to right with the flat face towards you. If the base and the collector are swapped, the supply reaches the
   generator's output through the LED, R2 and R1. R1 alone bounds that current: at most {{ x.current }}, the battery's
   {{ x.volts }} over R1's {{ x.ohms }}. That is why the check comes before the battery.
7. Connect the battery: its red wire to the +9 V rail and its black wire to the ground row.
8. Last of all, connect the generator's signal lead to the point marked GEN, as in
   {{ ref("practice/building#generator", "How to build a circuit") }}.

### Measure it

1. Start with channel 1, as in every circuit that uses the generator. Set the channel 2 probe to X10 before you measure,
   as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. Set a square wave, as in
   {{ ref("generator/waveforms", "Waveform and frequency") }}, with {{ says("Duty") }} at 50 %, as in
   {{ ref("generator/waveforms", "Set the duty of a square wave") }}: the instrument keeps a duty you set for another circuit, and with another duty the edges you need may not be there. Switch the generator's output on, and let Auto Setup find
   the picture: {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
2. Set the high level of the wave to about {{ drive }}, and check it on channel 1 before you look at the LED. The
   generator's level is not the same on every board, so check the number on the screen, not only in this text.

{% if board.id == "zt703s" %}
   - On this model, the level is set by the Level row. Choose Dedicated, and read its high level on channel 1 at the slow
     rate of step 3. If it is far from {{ drive }}, choose Custom and move DAC max until channel 1 reads about that, or as
     high as it goes. By the firmware's own scale the highest code gives {{ ex("firmware").gen_dac_full_scale }}: that figure comes from one instrument, and
     we have not measured it. At the slow rate, the square is made from DAC codes, so DAC max changes it. Check channel 1 again after each change of rate:
     {{ ref("generator/level-dac", "Output level") }}.
{% else %}
   - On this model, the level is the amplitude. Raise the Amplitude until channel 1's high level reads about {{ drive }}:
     {{ ref("generator/level-module", "Output level") }}.
{% endif %}
   - The figures below assume that level. The collector's low level in step 5 shows whether it
     turns your transistor fully on.

3. Set the wave to {{ c.blink }}, so the LED can be seen to blink. Watch it light while the wave is high and go out while the
   wave is low.
4. Set the generator to {{ c.scope_rate }}. Trigger on channel 1, as in {{ ref("scope-trigger/edge", "The edge trigger") }},
   and give both channels the same volts per division, as in
   {{ ref("scope-controls/vertical", "Volts per division") }}. Channel 2 is the opposite of channel 1: when the base is high,
   the collector is low.
{% if board.id == "zt703s" %}
   - At this rate the Dedicated square is made with PWM, which uses no DAC codes, so it has a high level of its own.
     Read it on channel 1 again. With Custom, the square is still made from the codes you set.
{% endif %}
5. Read the collector's two levels, as in {{ ref("scope-measure/readouts", "Automatic measurements") }}, or with the cursors.

| State | Signal into R1, channel 1 | Collector, channel 2 | LED |
|----|-----|-----|-----|
| Transistor off | low | about {{ c.collector_off }} | dark |
| Transistor on | high | about {{ c.collector_on }} | lit |

- With the transistor on, the LED carries about {{ c.led_current }}, from the supply, through R2 and the LED, into the
  collector. The figure assumes a forward voltage of {{ led.forward }} for the LED. Your LED may differ: compare with
  what the diode test showed before you built the circuit.
- With the transistor on, the base carries about {{ base_current }} through R1. That figure assumes the high level of
  about {{ drive }} from step 2.
- The collector's low level depends on your transistor. Write down what yours reads. The sheet gives {{ q.vce_sat }}
  ({{ q.vce_sat_condition }}, page {{ q.vce_sat_page }}). Our base current is smaller for the collector current, {{ base_current }} for {{ c.led_current }}, so
  yours can read above that. If it is far above {{ c.collector_on }} while the signal is high, the transistor is not fully on.
- The collector does not reach the full supply when the transistor is off. The LED still drops part of the supply, even
  at the tiny current the probe takes, so the collector reads about {{ c.collector_off }}.

Then use two cursors to measure the delay from the edge on channel 1 to the edge on channel 2, as in
{{ ref("scope-measure/cursors", "Cursors") }}. Take each edge halfway up. Make the time per division faster until the
two edges are well apart: see {{ ref("scope-controls/horizontal", "Time per division") }}.
The sheet gives the transistor's own times: delay {{ q.td }}, rise {{ q.tr }}, storage {{ q.ts }} and fall {{ q.tf }} ({{ q.td_condition }}, page {{ q.td_page }}).
That is the sheet's circuit, not ours: our delay adds R1 charging the base, so expect a longer one.

Channel 1 is on the generator's side of R1, so this is the delay from the drive to the collector. To time from the
base itself, first unclip the generator's signal lead, then take the battery off and check for 0 V, as in
{{ ref("bench/safe", "Stay safe while you build") }}: press {{ key("MODE") }} for the multimeter if the
oscilloscope is showing. Lift the meter leads, move the channel 1 tip to the base row, check it against
the drawing, connect the battery and, last, the generator's lead, and press {{ key("MODE") }} to go back to the scope.
The wave at the base is much smaller.

{{ figure("switch-trace", "Expected, over two periods of the generator's square: channel 1 above, the square; channel 2 below, the collector, low while the square is high and high while it is low. Drawn from the circuit's numbers, not measured.") }}

### When it goes wrong

Before you move a part or a wire for any of these, disconnect every source, the generator's
signal lead first and then the battery, and check for 0 V on DC volts as in
{{ ref("bench/safe", "Stay safe while you build") }}: if the oscilloscope is showing, press {{ key("MODE") }}
for the multimeter. When you have made the change, check the circuit against the drawing, connect the battery and, last, the generator's
signal lead. Each time you have used the meter, lift its leads and press {{ key("MODE") }} to go back to the scope.

- **Channel 1 shows a 1 kHz square whatever you set.** The generator's output is off, and that square is the
  {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}, not a fault. Switch the output on.
- **Channel 1 is flat.** The output is off with 1 kHz reference switched off, or the signal lead is not on the
  terminal or not on R1.
- **The LED stays dark, and channel 1 shows your square.** The high level is too low for the base to turn the
  transistor on. Check the high level on channel 1 again: it should be about {{ drive }}. Check that R1 is in the
  base row and that the LED's longer leg is towards R2.
- **The transistor is warm, or at the slow rate the LED never goes out.** A transistor taking far more current than it should can get hot enough to burn. Unclip
  the generator's signal lead and take the battery off at once, and touch the transistor only after it has cooled. Then
  check its pins against its marking: with the base and the collector swapped, the supply reaches the generator's output
  through R1, at most {{ x.current }}.
- **Channel 2 has the same shape as channel 1.** The probe is on the wrong row. It must be on the collector row, where
  the LED's shorter leg meets the transistor.
- **The off edge of channel 2 is slow and curved, and the LED glows faintly.** An X1 probe loads the collector. Set
  the channel 2 probe to X10, as in step 1.
- **The collector stays high when it should be low.** The transistor is not on. Look at the base leg and R1 first.

::: {.callout .try}
Measure the delay with the cursors at {{ c.scope_rate }}, then at a faster rate, and say what changes. Work out the LED current or the
base current before you change R2 or R1. To change one, unclip the generator's
signal lead, take the battery off and check for 0 V on DC volts, as in {{ ref("bench/safe", "Stay safe while you build") }}:
press {{ key("MODE") }} for the multimeter if the oscilloscope is showing. Lift the meter leads, change the part, check the circuit, connect the battery and, last, the generator's lead, and press
{{ key("MODE") }} to go back to the scope. Do the same to put the old one back.
:::

**Read more.** {{ book("transistor-switch") }}.
