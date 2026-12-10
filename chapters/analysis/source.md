{#! sources: physics: a source with its own resistance gives a voltage that falls as the current it supplies rises (Ohm's law for the source's resistance in series with the load); this manual: parts/cell (the inner resistance of a cell, and its figures as cited there), electricity/resistance ("The voltage across one part"), dmm-functions/dc-voltage (the meter on volts), dmm-first/battery (the three checks), electricity/voltage; examples source-load (course/examples.yml); circuits/parts.yml (the kit's resistors, 1 kΩ, 10 kΩ and 100 kΩ, and the battery) !#}
{% set x = ex("source-load") %}
Every source has a resistance of its own, in series with the voltage it makes. A battery, a cell or a power supply gives a voltage that falls when it supplies more current, because the current drops some of that voltage across its own resistance. {{ ref("parts/cell", "Cells and batteries") }} gives the inner resistance of a cell and where its figures come from.

### The source in series with a load

The source is drawn as an ideal voltage with its resistance in series, and the load is whatever is connected to its two ends. With nothing connected, no current flows through the source's resistance, and the voltage at the ends is the voltage the source makes. With a load, the current through the load also passes through the source's resistance. The voltage across the load is then the source's voltage less the drop across that resistance.

The example stands for a battery whose own resistance is {{ x.rs }}. With nothing on it, the battery gives {{ x.open }} at its ends. The examples below show what three loads of the kit do with that resistance in series. The {{ x.rs }} is an illustration, not a measurement of a battery: the resistance of a real cell is far smaller, and {{ ref("parts/cell", "Cells and batteries") }} gives the figure for an AA cell.

### Light and heavy loads

A meter on volts is a light load, because it takes almost no current. A resistor across a source is a heavier load, and the more current it takes, the more the voltage at the ends falls. We have no figure for the meter's own resistance on its volts ranges, so a reading on volts is taken as the voltage at the ends, and the section does not claim more than that.

With a load of {{ x.ohms_1k }} the voltage at the ends is {{ x.v_1k }} and the current is {{ x.i_1k }}. With a load of {{ x.ohms_10k }} the voltage is {{ x.v_10k }} and the current is {{ x.i_10k }}. With a load of {{ x.ohms_100k }} the voltage is {{ x.v_100k }} and the current is only {{ x.i_100k }}. The lighter the load, the closer the voltage is to the open voltage. These figures are worked out from the parts, not measured.

{{ figure("source-load", "The battery with a resistor in series standing for its own resistance, and a load across its two ends. Drawn, not measured.") }}

### Measure it

You need the battery, the resistor of {{ x.rs }} that stands for the source's own resistance, and one load each of {{ x.ohms_1k }}, {{ x.ohms_10k }} and {{ x.ohms_100k }} from the kit. Connect the battery last, as {{ ref("bench/supply", "The order") }} says, and disconnect it before any part changes.

1. Plug the black lead into COM and the red lead into VΩHz. Select DC volts, and check the three things as in {{ ref("dmm-first/battery", "Measure a battery") }}. With the battery connected and no load, touch the black lead to the battery's minus and the red lead to its plus. Read the voltage: this is the open voltage. Lift both leads.
2. Connect the {{ x.rs }} resistor in series with the battery. It stands for the source's own resistance. Lift both leads.
3. Connect the load of {{ x.ohms_1k }} across the far end of the series resistor and the battery's minus. Read the voltage across the load, with the black lead on the minus and the red lead on the load's far end. Lift both leads.
4. Repeat step 3 with the {{ x.ohms_10k }} load, and then with the {{ x.ohms_100k }} load. Read each.
5. Check: for each load, the open voltage minus the load's voltage must equal the drop across the {{ x.rs }} resistor. Measure that drop across the {{ x.rs }} resistor, with the leads on its two ends, as in {{ ref("electricity/resistance", "The voltage across one part") }}. The two must agree within the meter's accuracy.

**Read more.** {{ book() }}.
