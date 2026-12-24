{#! sources: wiki:Multimeter; zoyi:multimeter input terminals and jack labels (ZT-703S and ZT-706S manuals, PDF p28), current measurement (both, PDF p29-30), fuse replacement (both, PDF p34), warranty (both, PDF p2); src:src/application/instruments/meter_keys.cpp; src:include/openosc/measurement/dmm/terminals.hpp; screenshot safety-current-a; board:markings (the label on the back of the case); board:inside (the fuse marking, on the ZT-706S) !#}
**Current** is how much electricity flows through a wire. To measure it, the meter has to be part of
the wire: you break the circuit and let the current run through the meter. Measuring voltage is the
opposite: you touch two points and the circuit stays as it was.

That difference is why current is the easiest way to blow a fuse, or worse. If you hold the leads
across a battery or a supply, as you would to measure voltage, while a lead is in a current jack, you
are applying a voltage in current mode. The manufacturer strictly prohibits that.

::: {.callout .jargon}
Measuring **in series** means the meter sits in the path of the current, like a link added to a
chain. A **fuse** is a part that melts and opens the path when too much current flows.
:::

### The two current jacks

There are two current jacks: **mA** for small currents and **10A** for larger ones. The black lead
always stays in **COM**. What each is rated for is in
{{ ref("safety/limits", "What the inputs can take") }}.

Before you use either current jack, work out the largest current the circuit could draw, from its voltage and its
resistance. A motor, a lamp, or a circuit with large capacitors draws more for a moment when it is switched on than
while it runs: count that moment too. If you cannot work it out from the circuit, read the label of the device or of its
power supply: it gives the current, or the power. For a DC load, the power divided by the voltage is the current. For an AC load the label's power divided by the voltage can come out lower than the real current. A label gives the running current, not the surge at switch-on: for the surge, start on the **10A** jack, as set out below. If the current
could reach the marking beside the **10A** jack{% if board.markings_seen == "instrument" %} (on the {{ board.label }} we
photographed for this manual: {{ board.markings.a_jack }}){% else %} ({{ board.markings.a_jack }}){% endif %}, it is more
than this jack is made to carry: measure it with an instrument made for that current, such as a clamp meter, which
measures around one wire without becoming part of the circuit. Within that bound, the manufacturer says to start on the
**10A** jack when you are not sure how big the current is, then
choose the jack and range from what you read.

The multimeter's **4-20 mA loop** reads a sensor that sends its reading as a current between 4 and 20 mA over two wires.
That reading also uses the **mA** jack, so the same limit applies to it.

The limit of the **mA** jack is what is printed beside it on your instrument.{% if board.markings_seen == "instrument" %} On
the {{ board.label }} we photographed for this manual it reads {{ board.markings.ma_jack }}.{% else %} The manufacturer's
drawing shows {{ board.markings.ma_jack }}.{% endif %}{% if board.id == "zt706s" %} The
manufacturer's manual gives other figures for this jack. {{ ref("safety/limits", "What the inputs can take") }} says where
they come from: obey the marking on the case.{% endif %} {% if board.inside is defined %}On
{{ board.inside.seen }} (board marked {{ board.inside.board.revision }}), the fuse traced on photographs to this
jack is marked {{ board.inside.fuses.ma_jack.marking }}.{% if not board.inside.fuses.place_checked %} Which fuse sits behind which jack
is not confirmed.{% endif %} The marking on the case stays the limit, so keep mA measurements well below it.{% else %}No source gives the rating of the fuse behind the jack, so keep
mA measurements well below the marking.{% endif +%}

The screen tells you which jacks the selected function uses: {{ says("COM+10A") }} for the large
jack, {{ says("COM+mA") }} for the small one, and {{ says("COM+V") }} for everything else.

{{ shot("safety-current-a", "DC current on the large jack. The line above the reading, next to DC, names the jacks to use: COM+10A.") }}

### Measuring current, step by step

1. Switch off the power of the circuit you want to measure.
2. Take the probes off anything they are touching.
3. Plug the black lead into **COM** and the red lead into **10A**, or into **mA** only if the largest current you
   worked out above is well below the marking beside the **mA** jack.
4. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Press {{ key("F3") }} for current. For the
   **mA** jack, press {{ key("F4") }} after that. While {{ menu("Measurement", "Function keys", "F4 4-20 mA") }}
   is on, as it is on a new installation, {{ key("F4") }} also steps to the 4-20 mA loop after mA AC.
   Pressing the same key again switches between DC and AC. Check that the screen names the same jacks
   as the ones you plugged into.
5. Open the circuit: disconnect one wire where you want to measure.
6. Connect the two probes in the gap, so that the current has to pass through the meter.
7. Switch the circuit on and read the value.
8. Switch the circuit off, then take the probes away.
9. **Move the red lead back to the V jack.** Do this every time.

A red lead left in a current jack turns your next voltage measurement into a voltage applied across a
current jack.

For a full walk-through with a battery, a resistor and an LED, see
{{ ref("dmm-functions/current", "Current") }}.

::: {.callout .safety}
Never apply a voltage in current mode. Never let the current exceed what the jack is rated for. Both
can damage the instrument and endanger you.
:::

### If a fuse has blown

{% if board.inside is defined %}
{{ place("fuse") }}A fuse in a current jack can blow. The manufacturer's manual says to replace a blown fuse with a new one
of the same model (page 30). {{ ref("opening/fuse", "Replace a fuse") }} says how to do it on the {{ board.label }}: the
back is opened, the cell comes out first, and one fuse is changed at a time; it also says what to do with the old one.
{{ ref("opening/fuse-choice", "Choose a fuse") }} gives the specification that a new fuse has to meet. The manufacturer's
manual itself covers only the battery and the fuses: for any other repair, it asks for a qualified person with the
calibration, testing and maintenance instructions.
{% else %}
{{ place("fuse") }}The manufacturer's warranty does not cover blown fuses. To replace one (manufacturer's manual,
page 30):

1. Remove the test leads, the probes, the generator leads and the USB cable, and switch the instrument off.
2. Unscrew the four screws on the back cover and take the cover off.
3. Take out the old fuse and fit a new one of the same model. The five points below say what "the same" means.
4. Refit the back cover and tighten the screws.

{% if board.markings.back is defined %}
The back of the case says: "{{ board.markings.back }}".
{% endif %}
We have not opened a ZT-703S. If its battery sits in a holder on the board, take it out before you touch a fuse, and
put it back last: a metal tool that slips on a board with its battery in can short the battery.

The manufacturer's manual says "the same model" and does not state the ratings of the fuses, so read them off the old
fuse: they are printed on its end caps or its body. A fuse is described by five things, and the new one matches the old
one in all five:

- the current: the same, or the next lower value if the same cannot be had, and never a higher one;
- the voltage: the same or more;
- the speed: the same; catalogues mark a quick-acting fuse F and a slow one T. If the old fuse gives no speed, choose
  quick acting, which opens sooner on an overload;
- the size: the same; measure the old fuse's length and its diameter;
- the breaking capacity, the largest fault current it can still switch off: the same or more. Catalogues mark a high
  one H and a low one L. A ceramic fuse is usually filled with sand and built for a high one; a glass fuse has a low
  one. If the old fuse gives none, choose a ceramic fuse marked H, never a glass one.

The size shows none of the other four, so a fuse that fits the clips is not yet the right one. If the print on the old
fuse cannot be read, ask the seller or the manufacturer which fuse it is: the manufacturer's manual gives no ratings,
so only the print or the maker can settle the current and the voltage. Put the blown fuse with small electrical waste,
where your area collects it. The manufacturer's manual itself covers only the battery and the fuses: for any other
repair, it asks for a qualified person with the calibration, testing and maintenance instructions.
{% endif %}

::: {.callout .try}
With no leads connected, press {{ key("F3") }} and read the jack line. Press {{ key("F4") }} and read
it again. Then press {{ key("F1") }} and see it return to {{ says("COM+V") }}. You now know what the
screen expects before you ever plug a lead in.
:::
