{#! sources: physics: superposition (in a network of resistors and capacitors with several sources, the voltage at any point is the sum of the voltages that each source would make alone, the others replaced by their own resistance; it holds for parts that follow Ohm's law and does not hold for power); this manual: analysis/kirchhoff, analysis/thevenin, electricity/resistance ("The voltage across one part"), electricity/dc-ac, scope-controls/vertical (coupling), generator/waveforms, practice/rectifier and practice/amplifier (a series capacitor between the generator and a circuit at its own steady level), safety/limits (the generator's caution, Z11), safety/usb-not-isolated (R12: one common); board:observed.generator_sine (one ZT-706S, seen once); course/examples.yml (superposition-node); figure superposition !#}
{% set x = ex("superposition-node") %}
Some circuits have more than one source. **Superposition** says how to work them out: find what each source does to a point on its own, with the other sources replaced by their own resistance, and then add the effects. It holds for parts that follow Ohm's law, and for the capacitors of this section. It does not hold for power, which goes as the square of the voltage and so does not add.

### One circuit, two sources

{{ figure("superposition", "A 9 V battery through R1 to a node N, R3 from N to ground, and the generator through C1 and R2 to N. Channel 1 is on the generator's side of C1, channel 2 on N.") }}

The battery makes a steady voltage. The generator makes a sine that changes. Between them sits the node N: the battery's plus reaches it through R1, ground through R3, and the generator through C1 and R2. R1, R2 and R3 are {{ x.ohms }} each, and C1 is a ceramic capacitor of {{ x.farads }}. C1 passes no steady voltage, so the generator adds none of its own steady part to N, and, once C1 has charged, the battery's voltage does not reach the generator's output port.

### What reaches the generator's output

Do not apply any external voltage to the signal generator output port.{% if board.manual.generator_caution %} That is the ZT-706S manual's caution ({{ ref("safety/limits", "What the inputs can take") }} shows its wording).{% else %} The ZT-706S manual says so and the ZT-703S manual does not mention it ({{ ref("safety/limits", "What the inputs can take") }} shows the wording); the prohibition stands for both.{% endif %} C1 keeps the battery's steady voltage off the output once it has charged, but the current that sets C1's charge flows through the output. In this circuit:

- **Charging.** The battery is on, C1 is empty, and the lead is clipped on. Current flows into the output, at most {{ x.charge_peak }}, through R2 and the divider behind it, R1 and R3 side by side. Its time constant is {{ x.charge_tau }}, so it is over in about {{ x.charge_five }}.
- **Emptying.** After a run the lead comes off first and then the battery, so C1 keeps its charge. Clip the lead on again with the battery clip's wires apart, and C1 empties through R2 and R3 into the output, which is pulled the other way, below ground: at most {{ x.empty_peak }}, a time constant of {{ x.empty_tau }}, over in about {{ x.empty_five }}. With the clip's wires joined, as in step 4 below, R1 is in the path as well and the current is as when charging.
- **One bound** covers both: no more than the node's voltage across R2, {{ x.bound }}, by Ohm's law.

R2, and the divider behind it, limit these currents. The rule to keep is this: between any voltage in a circuit and the point marked GEN there is a capacitor and a resistor in series, never a wire and never a capacitor alone. With a capacitor alone, only the output itself limits the first current.

### Each source alone

**The battery alone.** Replace the generator by its own resistance. C1 blocks the steady voltage, so no current flows in R2, and R1 and R3 divide the battery's {{ x.volts }}: N sits at {{ x.steady }}.

**The generator alone.** Replace the battery by its own resistance, which is so small that a wire stands for it. R1 and R3 are now side by side from N to ground, {{ x.r_parallel }}. In series with them are R2 and C1, whose reactance to a {{ x.freq }} sine is {{ x.x_c }}. The node takes the share {{ x.gain }} of what the generator gives. For a generator height of {{ x.vpp_gen }}, an illustration, that is {{ x.vpp_node }} at N, centred on zero.

**Both.** Add them. N sits at {{ x.steady }} with a sine of {{ x.vpp_node }} on it, so it runs from {{ x.bottom }} up to {{ x.top }}. All of this is worked out from the parts. The generator's own resistance is not established, and the working leaves it out: that is why R2 is large beside it. A resistance of the generator comparable to R2 would change the share.

### Measure it

You need the test leads, both probes, the 9 V battery with its clip, three resistors of {{ x.ohms }}, a ceramic capacitor of {{ x.farads }}, the generator's two hook leads and a breadboard.

1. Build the circuit of the figure. Put both ground clips and the generator's ground hook on the ground row. Channel 1 goes on the generator's side of C1, channel 2 on N. Leave the battery and the generator's signal lead off.
2. **Battery alone.** Clip the battery on. With both leads lifted, select DC volts, check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}, and put the black lead on ground first, then the red lead on N ({{ ref("electricity/resistance", "The voltage across one part") }}). Read it, and lift both leads. Channel 2 on DC coupling is a flat line at the same level.
3. **Both.** Set the generator to a sine at {{ x.freq }}, with a height near {{ x.vpp_gen }} ({{ ref("generator/waveforms", "Waveform and frequency") }}), and clip its signal lead on last. Read channel 1's peak to peak, then channel 2's, on DC coupling and on AC coupling ({{ ref("scope-controls/vertical", "Open the channel panel") }}). The meter, put on N again, still reads about the battery's alone.
4. **Generator alone.** Unclip the generator's lead first and then the battery, and check as in {{ ref("bench/safe", "Stay safe while you build") }}. Take the battery off its clip, then join the clip's two wires to each other: never with the battery on it. Clip the generator's lead on last. On DC coupling channel 2 shows the sine centred on zero.

**Check.** The whole of step 3 is the sum of steps 2 and 4: its centre is the battery's alone, and its height equals the generator's alone. Channel 2 over channel 1, peak to peak, comes to about {{ x.gain }}, whatever height you set, within the readings' accuracy and the resistors' tolerance ({{ ref("reference/specifications", "Reading an accuracy figure") }}).

### In the instrument

DC coupling draws the whole voltage and AC coupling only the part that changes, the same split as DC volts and a wave on top ({{ ref("electricity/dc-ac", "Direct and alternating current") }}).{% if board.observed is defined %} On one ZT-706S a sine set to {{ board.observed.generator_sine.setting }} stood on the zero line, its lowest point about {{ board.observed.generator_sine.lowest }}, seen once. That steady part is what C1 stops from reaching N.{% endif +%}

**Read more.** {{ book() }}.
