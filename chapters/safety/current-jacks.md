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
while it runs: count that moment too. If you cannot work it out, do not measure current. If it could reach the
marking beside the **10A** jack{% if board.markings_seen == "instrument" %} (on the {{ board.label }} photographed for
this manual: {{ board.markings.a_jack }}){% else %} ({{ board.markings.a_jack }}){% endif %}, do not measure it. Within
that bound, the manufacturer says to start on the **10A** jack when you are not sure how big the current is, then
choose the jack and range from what you read.

The limit of the **mA** jack is what is printed beside it on your instrument.{% if board.markings_seen == "instrument" %} On
the {{ board.label }} photographed for this manual it reads {{ board.markings.ma_jack }}.{% else %} The manufacturer's
drawing shows {{ board.markings.ma_jack }}.{% endif %}{% if board.id == "zt706s" %} The
manufacturer's manual gives other figures for this jack. {{ ref("safety/limits", "What the inputs can take") }} says where
they come from: obey the marking on the case.{% endif %} {% if board.inside is defined %}On
{{ board.inside.seen }} (board marked {{ board.inside.board.revision }}), the fuse traced on photographs to this
jack is marked {{ board.inside.fuses.ma_jack.marking }}.{% if not board.inside.fuses.place_checked %} Which fuse sits behind which jack
is not confirmed.{% endif %} The marking on the case stays the limit, so keep mA measurements well below it.{% else %}No source gives the rating of the fuse behind the jack, so keep
mA measurements well below the marking.{% endif +%}

The screen tells you which jacks the selected function uses: {{ says("COM+10A") }} for the large
jack, {{ says("COM+mA") }} for the small one, and {{ says("COM+V") }} for everything else.

{{ shot("safety-current-a", "DC current on the large jack. The line above the reading, next to DC, names the jacks to use.") }}

### Measuring current, step by step

1. Switch off the power of the circuit you want to measure.
2. Take the probes off anything they are touching.
3. Plug the black lead into **COM** and the red lead into **10A**, or into **mA** only if the largest current you
   worked out above is well below the marking beside the **mA** jack.
4. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. Press {{ key("F3") }} for current. For the
   **mA** jack, press {{ key("F4") }} after that.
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
back is opened, the cell comes out first, and one fuse is changed at a time. It also says what is not known about the
fuses. If you cannot establish an equal fuse, do not use that jack. Apart from the battery and the fuses, the
manufacturer says not to repair or change the instrument unless you are qualified to do it and have the calibration,
testing and maintenance instructions.
{% else %}
{{ place("fuse") }}The manufacturer's warranty does not cover blown fuses. To replace one (manufacturer's manual,
page 30):

1. Remove the test leads, the probes, the generator leads and the USB cable, and switch the instrument off.
2. Unscrew the four screws on the back cover and take the cover off.
3. Take out the old fuse and fit a new one of the same model.
4. Refit the back cover and tighten the screws.

{% if board.markings.back is defined %}
The back of the case says: "{{ board.markings.back }}".
{% endif %}
The manufacturer's manual does not state the ratings of the fuses, so read the markings on the old
one and replace it with the same model. If you cannot read them, ask the seller or the manufacturer which fuse it is.
A fuse is rated for a current, a voltage, how large a fault it can safely break, and how fast it blows. Its size shows
none of these, so do not choose a fuse by its size. Apart from the battery and the fuses, the manufacturer says not to
repair or change the instrument unless you are qualified to do it and have the calibration, testing
and maintenance instructions.
{% endif %}

::: {.callout .try}
With no leads connected, press {{ key("F3") }} and read the jack line. Press {{ key("F4") }} and read
it again. Then press {{ key("F1") }} and see it return to {{ says("COM+V") }}. You now know what the
screen expects before you ever plug a lead in.
:::
