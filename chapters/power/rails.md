{#! sources: physics: a source with its own resistance gives less voltage at its terminals as the current it supplies grows, the loss being that current times the resistance (analysis/source); physics: a USB supply is nominally 5 V; circuits/parts.yml (bt-9v: the 9 V battery; d-led: the red LED's forward voltage, typical at a few milliamperes); course/examples.yml (ohm-loop, ohm-loop-10k, heat-1k, led-5v); circuits/sketches/pin_pullup (its header: some power banks switch themselves off at a small load); boards/zt706s.yml inside.cell (rest_v_seen, one reading, with its state); this manual: analysis/source, dmm-first/battery, dmm-functions/dc-voltage, bench/kit, safety/usb-not-isolated, bench/safe !#}
{% set oh = ex("ohm-loop") %}
{% set lo = ex("ohm-loop-10k") %}
{% set h = ex("heat-1k") %}
{% set r5 = ex("led-5v") %}
{% if board.inside is defined %}{% set cell = board.inside.cell %}{% endif %}
A **rail** is a point held at one voltage, with every part that needs that voltage joined to it. On a breadboard it is one of the long rows along the edge, and the battery's red wire goes to it. A rail stays steady only while its source can keep it steady. A source with its own resistance gives less voltage at its terminals as the current it supplies grows. The loss is that current times that resistance, as {{ ref("analysis/source", "A source and its load") }} works out.

A logic level, a reference voltage and the reading of a converter each depend on the rail they are fed from. If the rail moves, each of them moves with it. A rail made from the optional adjustable module is loaded with the kit's resistors in {{ ref("power/rail-module", "A rail from the module, under load") }}.

{{ figure("rail-load", "A source with its resistance drawn in series, a load across the rail, and the rail's voltage marked at the load's terminals.") }}

### Measure it: the battery under a load

You need the test leads, the kit's 9 V battery with its clip, two resistors from the kit of {{ oh.ohms }} and {{ lo.ohms }}, two clip leads from {{ ref("bench/kit", "What to buy") }}, and the breadboard. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held.

The battery's load in this part is at most {{ oh.current }}, through the {{ oh.ohms }} resistor. That resistor takes {{ oh.power }} as heat, under its rating of {{ h.rating }}.

1. With the battery off, push a jumper wire into row A and another into row B.
2. With both leads lifted, select DC volts, check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then clip the black lead on row B and the red lead on row A, and check that rows A and B read close to 0 V.
3. Clip the battery on last: its red wire to row A and its black wire to row B. Read the voltage, with no load. Write it down.
4. Clip the battery off, and check as {{ ref("bench/safe", "Stay safe while you build") }} says. Push the {{ oh.ohms }} resistor across rows A and B, and clip the battery on last again. Read the voltage with the load. Write it down, and clip the battery off.
5. With the battery still off, check as {{ ref("bench/safe", "Stay safe while you build") }} says. Take the {{ oh.ohms }} resistor out, push the {{ lo.ohms }} resistor across rows A and B in its place, clip the battery on last, and read again. Write it down, and clip the battery off.

**Check.** The loaded reading is below the unloaded one, by the drop the battery's own resistance gives at the load's current. Divide each drop by its current: the two answers are the battery's resistance. Where a drop is above the meter's last digit, the two answers should agree within the meter's accuracy. The {{ lo.ohms }} load draws {{ lo.current }}, a tenth of the {{ oh.current }} of the other.

### Measure it: the USB bank's 5 V

A small computer board, fed from a USB power bank, has a 5 V pin. The power bank's output is nominally 5 V, and the resistance of the path from the bank to the pin, with its cable and the board's own parts, is not printed by any source we have, so we read the pin. Unplug the instrument's USB cable first: the instrument's USB is not isolated ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).

1. Feed the board from the power bank, with nothing else on it. Read the 5 V pin against ground, DC volts, with both leads lifted first. Write it down.
2. Unplug the bank's cable from the board. Run a jumper wire from the 5V pin to one breadboard row, and another from a GND pin to a second row. Between those two rows, put a red LED in series with its resistor of {{ r5.ohms }}, the LED's flat side toward the GND row. Plug the cable in last. The current is {{ r5.current }}, worked from 5 V less the LED's typical forward voltage, over the resistor ({{ ref("semiconductors/led", "The light-emitting diode") }}).
3. Read the 5 V pin again with the load on.

Many power banks switch themselves off at a small load. That is a general property of such banks, and we have not measured the one you use. If the reading falls to 0 V with the LED on, the bank has switched off, so the reading says nothing about the 5 V pin. Unplug the bank, and use a bigger load or a different bank.

**Check.** The loaded reading is below the unloaded one. The difference divided by {{ r5.current }} is the resistance of the path from the bank to the pin, with its cable and the board's own parts, at that load. A second load gives a second value; if the two agree, the measurements are consistent with one resistance.

### How it fails, and how the instrument shows it

- **A flat battery** reads low, and its voltage falls further under a load, because its own resistance has risen. The check above shows it: the drop divided by the current grows.
- **A power bank that switches off** reads 0 V under a small load, as above.
- **A short across a rail** leaves only the source's own resistance to limit the current. The wires and the battery then heat quickly. Take the battery's clip off first, and find the short before the battery is clipped on again.

### Where it sits in the instrument

{% if board.inside is defined %}
The instrument runs from its own cell, printed {{ cell.marking }}. We read {{ cell.rest_v_seen }} across it once: {{ cell.rest_v_seen_state }}. We have not measured the rails inside the instrument.
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
