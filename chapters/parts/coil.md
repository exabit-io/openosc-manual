{#! sources: physics: the voltage across a coil is its inductance times the rate at which the current through it changes, a coil stores energy in the magnetic field of its current, and a core saturates when its field can grow no more; this manual: practice/tank (the kit's coil, its ringing), dmm-functions/resistance, dmm-tools/relative; board:inside.parts ids 4r7 and 220 (marking, count, where, what and known_from: R25) and photographs part-charger and part-coil-220; circuits/parts.yml (the kit's 1 mH coil and its typical wire resistance); circuits["tank"].facts (coil_resistance, resonance); course/examples.yml (coil-kit); figure coil-pair !#}
{% set k = ex("coil-kit") %}
{% set tank = circuits["tank"].facts %}
### What it does

A **coil**, also called an **inductor**, is a length of wire wound into turns. It opposes any change in the current through it and stores energy in a magnetic field. How strongly it opposes is its **inductance**, in henries (H): the voltage across a coil is its inductance times the rate at which the current through it is changing, and one henry makes one volt for a current that changes at one ampere each second.

A steady current meets only the wire. A changing current meets the opposition. So a coil passes a steady current and holds back a quick change, the opposite of a capacitor ({{ ref("parts/capacitor", "The capacitor") }}).

Cut the current through a coil and it does not stop at once. The coil drives a voltage of its own, of the polarity that
tries to keep the current flowing. That voltage is the inductance times how fast the current is falling, so a current cut
in a very short time gives a voltage far larger than the supply's. You meet it first in the coil of a relay
({{ ref("parts/relay", "The relay") }}), and later in every circuit that switches a coil.

::: {.callout .safety}
That voltage can damage the part that cut the current, a transistor or the contacts of a switch, and it can arc across
contacts as they open. The way it is handled is to give the coil's current somewhere else to go the moment the switch
opens: a diode across the coil is the usual way, and a later part of this manual explains it. When you switch a coil in a
circuit of your own, add that protection first, and keep your fingers off the contacts and leads while its current is cut.
:::

### What it looks like

{{ figure("coil-pair", "A coil of wire with two leads and a small chip coil printed 4R7, each drawn beside the symbol of a coil.") }}

A coil with wire leads is turns of wire on a former, often round a core of ferrite, a magnetic ceramic that makes the field stronger, in a shape like a barrel or a ring. A chip coil is a small block for fixing to a board, and carries a printed code. The kit has one coil of {{ k.value }}, with wire leads ({{ ref("practice/tank", "A coil and a capacitor that ring") }}).

### Its symbol

A row of loops, drawn as the turns of a wire. It is drawn beside the part in the figure, and in the legend of {{ ref("electricity/drawings", "How a circuit drawing is read") }}.

### How it is specified, and what may replace it

A coil is specified by its inductance, in microhenries (µH) or millihenries (mH); by the current it can carry before its core saturates; and by the resistance of its wire. **Saturation** is the point where the core can hold no more magnetic field, and the inductance then falls away. A replacement needs:

- **The same inductance**, within what the circuit tolerates.
- **The same or a higher saturation current.** A lower one saturates in use, and the coil stops doing its job.
- **The same or a lower wire resistance.** The wire's resistance turns current into heat and drops voltage.
- **The same kind of core and the same size,** where the circuit relies on them or the board has room for only one.

A chip coil prints its value as a code that counts in microhenries (µH), as a capacitor's code counts in picofarads and a
resistor's in ohms. An R stands for the decimal point; otherwise the first two digits are the value and the last digit says how many zeros follow. The codes on our board are under "Where it sits".

### How it fails, and how the instrument shows it

A coil fails open, when its wire breaks: on resistance the meter shows {{ says("OL") }}. Or it fails with some turns shorted together, which lowers its inductance and hardly shows on resistance. We have not tried either on an instrument. The instrument's multimeter has no inductance function; a coil's inductance shows itself in how a circuit behaves, as in {{ ref("practice/tank", "A coil and a capacitor that ring") }}, where the coil and a capacitor ring at {{ tank.resonance }}.

### Where it sits in the instrument

{% if board.inside is defined %}{% set a = onboard("4r7") %}{% set b = onboard("220") %}We found {{ a.count }} parts printed {{ a.marking }}, {{ a.where }}. Each is {{ a.what }}.
{{ photo("part-charger", "The part printed " ~ onboard("charger").marking ~ ", with a part printed " ~ onboard("ss34").marking ~ " and a coil printed " ~ a.marking ~ " beside it, on one ZT-706S, board " ~ board.inside.board.revision ~ ". A part is named by what is printed on it.") }}
On the display side there is one printed {{ b.marking }}, {{ b.where }}: {{ b.what }}.
{{ photo("part-coil-220", "The part printed " ~ b.marking ~ ", on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}
We know them from their shape and their marking. What each coil does in the instrument we have not established.{% else %}We have not examined the board of a ZT-703S.{% endif +%}

### Measure it

You need the kit's coil and the test leads.

1. With both leads lifted, plug the black lead into COM and the red lead into VΩHz, select resistance, and check the zigzag symbol, an Ω unit and {{ says("COM+V") }}. Touch the tips together and press {{ key("REL") }}: the leads' own resistance is taken away ({{ ref("dmm-tools/relative", "Relative measurement") }}).
2. Touch the black lead to one leg of the coil, then the red lead to the other. Read the number. Lift both leads, and press {{ key("REL") }} again to clear it.

**Check.** The reading is small and above zero: the coil's wire. For a small coil like this the typical figure is {{ tank.coil_resistance }}; we have not measured ours. {{ says("OL") }} means the wire is open, and a reading of zero means that the tips touched each other, or that the coil is shorted.

**Read more.** {{ book() }}.
