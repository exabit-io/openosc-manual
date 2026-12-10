{#! sources: physics: Ohm's law; in series the same current passes through each part and the resistances add; in parallel each part has the same voltage across it and the currents add; this manual: dmm-functions/resistance (the three checks), electricity/resistance ("The voltage across one part"), electricity/numbers (tolerance), practice/divider and practice/led (the words "across" and "in series" as they use them); circuits/parts.yml (the kit's resistors and their 1 % pack note); examples series-1k-10k and parallel-1k-10k (course/examples.yml); board:probe (the input resistance of the probe) !#}
{% set s = ex("series-1k-10k") %}
{% set p = ex("parallel-1k-10k") %}
Two parts are in series when one path leads through the first and then the second, so that the same current passes through both. Two parts are in parallel when both join the same two points, so that each has the same voltage across it.

### Series

In series, the current has one way round, and so the current is the same in every part. The resistances add: the total is the sum of the parts. {{ figure("series-pair", "A battery and two resistors in one loop, the same current through each. Drawn, not measured.") }}

The worked example uses the battery and the two resistors of the figure: a {{ s.r1 }} resistor and a {{ s.r2 }} resistor in series. Their total is {{ s.total }}, and the battery's current is {{ s.current }}. The {{ s.r1 }} takes {{ s.v1 }} of the battery's voltage and the {{ s.r2 }} takes {{ s.v2 }}. The larger resistor takes the larger share: {{ s.share2 }} of the voltage against {{ s.share1 }} for the smaller one. The two voltages add up to the battery's voltage.

### Parallel

In parallel, each part is connected between the same two points. Every part has the same voltage across it, and the currents from the two parts add up to the current the battery supplies. The combined resistance is smaller than the smallest part. {{ figure("parallel-pair", "A battery across two resistors side by side, each with its own current. Drawn, not measured.") }}

With the same battery across the {{ p.r1 }} and the {{ p.r2 }}, the {{ p.r1 }} takes {{ p.i1 }} and the {{ p.r2 }} takes {{ p.i2 }}. Together they take {{ p.current }} from the battery. Their combined resistance is {{ p.total }}, which is less than the {{ p.r1 }} alone.

The combined resistance follows from the reciprocals. For parallel parts, one over the total is the sum of the reciprocals:

$$\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}$$

For two parts this is the product over the sum:

$$R = \frac{R_1 \times R_2}{R_1 + R_2}$$

With the {{ p.r1 }} and the {{ p.r2 }} of the example, the product over the sum is {{ p.total }}, the figure the reciprocals give.

### Across

A voltage is measured across a part, or between two points, and the meter's leads are put on the two ends. "Across the button" or "across C1" in the practice circuits means exactly this. A part in parallel with another is across it.

### Measure it

You need the {{ s.r1 }} and the {{ s.r2 }} resistors of the kit and the meter. Disconnect every supply and take the parts out of any circuit, as {{ ref("bench/safe", "Stay safe while you build") }} says.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select resistance, as in {{ ref("dmm-functions/resistance", "Resistance") }}, and check the three things: the resistor symbol at the top left, the unit beside the number, and the hint, which reads {{ says("COM+V") }}.
2. Measure each resistor on its own, and write both readings down. Lift both leads.
3. Join the two resistors end to end, so that one leads into the other. Touch the black lead to one free end and the red lead to the other. Read the total. Lift both leads. It should be close to {{ s.total }}.
4. Join the two resistors side by side, both ends of each on the same two points. Touch the leads across the pair and read the total. Lift both leads. It should be close to {{ p.total }}.
5. Check the two totals against your own readings from step 2. The series total must equal the sum of the two readings, within a digit or two of the last place. The parallel total must be lower than the smaller of the two readings. Both checks use only the meter and the parts you measured, so they are a second way to the same answer.

### In the instrument

{% if board.probe is defined %}The probe's input resistance is in parallel with whatever its tip touches. The leaflet gives it as {{ board.probe.input_resistance }}, for the two positions of the switch. A circuit whose resistors are large therefore reads lower with the probe on it than without: {{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }} says that an X1 probe would load its resistor.{% endif +%}

**Read more.** {{ book() }}.
