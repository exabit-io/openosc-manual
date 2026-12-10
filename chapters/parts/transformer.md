{#! sources: physics: electromagnetic induction (an alternating current in one winding induces a voltage in the other, in the ratio of their turns, for an ideal transformer); this manual: dmm-functions/ac-voltage (the AC volts exercise and its isolated source), safety/usb-not-isolated (its box, and what isolated means for the connection), safety/mains (no mains in this manual); board:inside (no transformer identified) !#}
### What it does

A transformer passes an alternating voltage from one winding to another, and the voltage it makes on the second winding is set by the ratio of the two windings' turns. It passes no steady voltage at all, because a steady current makes no changing field to induce a voltage in the other winding.

The voltage on the second winding is the voltage on the first times the number of turns on the second, divided by the number of turns on the first. That is the rule of an ideal transformer, and a real one comes close to it.

The two windings are separate wires, so no current passes directly from one to the other. That is what *isolated* means for a transformer. {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} gives the box for the case where the isolation matters. A label does not show that an adapter's output is isolated: {{ ref("safety/mains", "Mains electricity") }} and {{ ref("dmm-functions/ac-voltage", "AC voltage") }} say why.

### What it looks like

Two windings of insulated wire wound on one core. The core is of iron laminations or of ferrite, and it guides the changing magnetic field from one winding to the other. A small transformer, such as one in a mains adapter, has its windings and core inside a plastic or metal case, so the windings cannot be seen.

{{ figure("transformer-pair", "Two windings on one core, drawn beside the transformer symbol. Drawn, not measured.") }}

### Its symbol

Two coil symbols side by side, with a line between them that stands for the core. The drawing labels the winding that is connected to the supply as the primary and the other as the secondary, so that the reader knows which way the voltage is taken.

### How it is specified, and what may replace it

A transformer is specified by the turns ratio, or by its two voltages, which give the same thing. It is also specified by its power rating, which is the largest power the windings can carry, in volt-amperes; by the frequency it is made for; and by the isolation voltage, the voltage the insulation between the windings must withstand.

This manual measures no mains equipment: {{ ref("safety/mains", "Mains electricity") }} gives the reason. The rules that follow are for low-voltage parts, and they are not an invitation to open a mains adapter.

A replacement must have the same ratio or output voltage, and a frequency range that suits its supply. It may have a larger power rating, which gives more margin, and a higher isolation rating. It must not have a smaller isolation rating, because then the separation between the windings is less than the part was made for.

### How it fails, and how the instrument shows it

A winding can break. Its path is then open, and on resistance the meter shows {{ says("OL") }}, as in {{ ref("dmm-functions/resistance", "Resistance") }}. Turns can short together inside the winding, and then the part runs hot, hums, and gives a lower voltage than its ratio says. A core can saturate when the voltage is too high for it, and then the part heats and its output distorts. A warm or smelling transformer is taken off its supply at once, as {{ ref("bench/safe", "Stay safe while you build") }} says.

### Where it sits in the instrument

Our instrument's measurement side is not isolated from its USB side, as {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} sets out. A transformer is one of the parts that would separate the two, and we have identified none on our board.

### Measure it

The kit has no transformer. The AC volts exercise in {{ ref("dmm-functions/ac-voltage", "AC voltage") }} needs a low-voltage AC source that you know is isolated from its supply. A label alone does not show that, as the same section says, so without such a source, skip the exercise. Never use mains, as {{ ref("safety/mains", "Mains electricity") }} says.

The check is the reading against the label's voltage. The meter's AC reading of the source must agree with it, within the meter's accuracy, as {{ ref("reference/specifications", "Reading an accuracy figure") }} explains. A reading far from the label means the source is not what its label says, or the wiring is wrong.

**Read more.** {{ book() }}.
