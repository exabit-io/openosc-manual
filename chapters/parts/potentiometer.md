{#! sources: circuits/parts.yml (the kit's potentiometer, "linear (marked B103)", and the pack note: B means linear); examples ohm-loop-10k (course/examples.yml); practice/pot (the circuit and its readings); dmm-tools/analog; dmm-functions/resistance; board:inside (no potentiometer identified); the letters of the tapers are general practice among makers, not from a single maker's sheet !#}
{% set k = ex("pot-kit") %}
### What it does

A potentiometer is a resistor with a third terminal, the wiper, that slides along the resistor as the knob turns. The resistance between its two ends is fixed, and the wiper divides it between one end and the other. Turn the knob and the resistance from the wiper to one end grows as the resistance to the other end shrinks. The voltage at the wiper therefore follows the knob, as {{ ref("practice/pot", "A knob that sets a voltage") }} measures: it is a voltage divider that you can turn.

A **trimmer** is a small preset of the same kind. It is set once with a screwdriver and not turned in use. Some packs of three-leg trimmers fit a breadboard, as the kit's note says.

### What it looks like

A potentiometer has a shaft or a slot, and three legs or pins. The two outer legs are the ends of the track and the middle leg is the wiper. The kit's part is a {{ k.value }} potentiometer with pins that fit a breadboard, and its marking is B103. The 103 is a value code, read as in {{ ref("parts/resistor-codes", "Reading a resistor's value") }}: ten followed by three zeros, in ohms, which is {{ k.value }}. The B is its taper.

{{ figure("pot-pair", "A potentiometer with its three legs, drawn beside its symbol. Drawn, not measured.") }}

### Its symbol

A resistor's zigzag, with an arrow that touches it at one point. The arrow is the wiper. The symbol has three terminals, one at each end and one at the arrow, and the drawing labels the wiper where a circuit needs it.

### How it is specified, and what may replace it

A potentiometer is specified by its **value**, the resistance between its two ends. Its **taper** is the way the wiper's resistance changes as the knob turns. The letters differ between makers and regions: some use A for a logarithmic track and B for a linear one, and others use the letters the other way round, so the maker's own table must be read. The kit's note gives its part, marked B103, as linear. A linear track moves the voltage in step with the turn, and a logarithmic one changes the resistance unevenly, as a volume control needs. Its **power rating** is the heat the track can take, and the maker's sheet gives it.

A replacement must have the same value and the same taper. It may have a higher power rating, which gives more margin. A part of another taper changes the way the knob works, so it is not a replacement for a circuit that depends on the knob's movement.

### How it fails, and how the instrument shows it

The track wears, and then the reading jumps as the knob turns, or it drops out at one point. The wiper may be dirty, and then the reading is unsteady as you turn it. A broken track reads {{ says("OL") }} between the two ends, as the resistance function does in {{ ref("dmm-functions/resistance", "Resistance") }}. A worn or dirty part is not repaired by the meter: the reading only shows that it is worn.

### Where it sits in the instrument

We have not identified a potentiometer on our board.

### Measure it

You need the kit's {{ k.value }} potentiometer and the meter. The supply must be disconnected, and the part must be out of any circuit, as {{ ref("bench/safe", "Stay safe while you build") }} says.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select resistance, and check the three things: the resistor symbol at the top left, the unit beside the number, and the hint, which reads {{ says("COM+V") }}.
2. Touch the black lead to one outer leg, then the red lead to the other. Read the number. It should be close to {{ k.value }}, the value marked on the part. Lift both leads.
3. Touch the black lead to one outer leg first, then the red lead to the middle leg, the wiper. Set the knob at about the middle, and read that resistance. Lift both leads. Then touch the black lead to the other outer leg first, then the red lead to the wiper, and read again. Lift both leads.
4. Check the two wiper readings. Their sum is the resistance between the outer legs, which you read in step 2. The two readings must add up to that figure within a digit or two of the last place. This is the second way: the same track measured in two ways, with the wiper as the joint between them.

**Read more.** {{ book() }}.
