{#! sources: METHOD.md (the map's line "Building for real: ... what to do when a circuit does not work") and PLAN.md 9.4 and the owner's additions (the voltage across one part, measured while the circuit runs); physics: a series path across a supply (Kirchhoff's voltage law: the voltages across the parts add up to the supply; a larger resistance takes a larger share), an open part shows the whole supply and a shorted one none; circuits: circuits/circuits.yml and tools/circuits.py (divider: the parts, divider_facts), course/examples.yml (fault-ok, fault-top, fault-bottom: the divider's voltages worked from the parts; bands-1m and bands-10k: the resistors' bands; tools/course.py divider_out); board:inside through tools/blocks.py (the meter chip block); this manual: electricity/resistance (the voltage across one part), electricity/short-open, practice/divider, dmm-first/battery, dmm-first/resistor, dmm-functions/dc-voltage, parts/resistor-codes, bench/safe, bench/breadboard, faults/order (the first team's chapter, for the instrument's own faults), inside/blocks !#}
{#! open: The measurement was never run on a breadboard of ours. Its numbers are worked from the parts' printed values, and the reader's meter loads the 1 MΩ part a little (the meter's input resistance for volts is not stated), so a reading across it may be a little lower than the worked figure. !#}
{% set ok = ex("fault-ok") %}
{% set top = ex("fault-top") %}
{% set bot = ex("fault-bottom") %}
{% set big = ex("bands-1m") %}
{% set small = ex("bands-10k") %}
A circuit that does not work has a part that is wrong, a joint that is bad, or a place that is not joined. Look first, then measure, in this order.

1. **Look.** A leg in the wrong row, a lead in the wrong jack, a part turned round, a battery the wrong way round. The meter cannot see a leg in the wrong row, and looking costs nothing.
2. **The supply, where the part takes it.** Put the meter on the circuit's own supply rows, not on the battery: a clip, a lead or a row can lose some of it on the way. A battery rarely reads its printed voltage ({{ ref("dmm-first/battery", "Measure a battery") }}), so every figure you expect scales with the reading you take here.
3. **The voltage across each part,** from one end of the path to the other, against what the circuit should give. The meter goes across one part at a time, with the circuit running ({{ ref("electricity/resistance", "Resistance and Ohm's law") }}). The parts' voltages add up to the supply, so a wrong one shows against the rest.

A part that should conduct and shows the whole supply is open: a broken joint or a burnt part ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}). If one part shows none while the others show their shares, that part is shorted, or something joins its legs. If every part shows none, the supply is missing or the path is open somewhere, and the open place shows the whole supply, which step 2 would have told you. A loose probe, or a lead in the wrong jack, also reads none, so check the leads first. A resistor with more than its share is larger than it should be, or its partner is smaller.

### One divider, two readings

In {{ ref("practice/divider", "A voltage divider") }} two equal resistors share the supply, so each has half: {{ ok.out_volts }} of {{ ok.volts }}. Put a {{ top.top_ohms }} resistor in the place of R1, and the supply shares in proportion to the resistances: R1 takes {{ top.top_volts }} and R2 only {{ top.out_volts }}.

{{ figure("faults-shares", "The supply of the divider shared between its two resistors: on the left both are 10 kΩ, and on the right R1 is the 1 MΩ one. Worked from the parts, not measured.") }}

The voltages say which part is large: the one with more than its share. They cannot say whether a part with less than its share is small, or its partner large. The marking decides that.

### Measure it

You need the divider of {{ ref("practice/divider", "A voltage divider") }}, built as it says, the meter, and a {{ top.top_ohms }} resistor from the pack. Take the battery off before anyone touches a part ({{ ref("bench/safe", "Stay safe while you build") }}).

1. Have someone who tells you nothing swap R1 or R2 for the {{ top.top_ohms }} resistor, with the battery off. If you are alone, choose R1 or R2 yourself, swap it, and before you measure write down what each of the two should read. Connect the battery last.
2. Look at the board, as above, before the meter.
3. Select DC volts ({{ ref("dmm-functions/dc-voltage", "DC voltage") }}). Read the supply on the circuit's own rows, and write it down.
4. Read the voltage across R1, then across R2, each with the leads on its own two legs. Write both down.
5. Work out each part's share of your supply: half, for equal parts. The part with far more than its share is the large one.
6. Take the battery off, and read the bands of that part and of the other, as in {{ ref("parts/resistor-codes", "Reading a resistor's value") }}.

**Check.** The part you found by its voltage is the part that was changed. With the swap in R1, R1 shows {{ top.top_volts }} and R2 {{ top.out_volts }}. With it in R2, R2 shows {{ bot.out_volts }} and R1 {{ bot.top_volts }}. These are the worked figures for a {{ ok.volts }} supply, so scale them by your reading. A meter takes a little current from a large resistor, so the reading across the {{ top.top_ohms }} part may be a little lower. Its bands read {{ big.bands }}, the code of {{ big.ohms }}, and the other part's read {{ small.bands }}, the code of {{ small.ohms }}.

### In the instrument

{% if board.inside is defined %}A reading across a part is made by the **meter chip**, one of the blocks in {{ ref("inside/blocks", "How the parts work together") }}. When it is the instrument that does not work, see {{ ref("faults/order", "Two instruments, and the order of work") }}.{% else %}We have not examined the board of the ZT-703S. When it is the instrument that does not work, see {{ ref("troubleshooting/symptoms", "Symptoms and fixes") }}.{% endif +%}

**Read more.** {{ book() }}.
