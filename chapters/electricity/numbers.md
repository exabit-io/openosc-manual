{#! sources: physics: powers of ten and the names of the SI prefixes (given in words); this manual: dmm-first/resistor ("Kilo and mega"), dmm-functions/millivolts (the box "Milli"), dmm-tools/ranges (counts and the decimal point), reference/specifications ("Reading an accuracy figure"), scope-controls/horizontal ("Time per division"), scope-first/first-signal (the 1 kHz square while the scope is in use); circuits/parts.yml (the kit's resistors and capacitors, their pack notes); examples ohm-loop-10k, tol-10k and tol-104 (course/examples.yml); board:dmm (counts) and board:observed.probe_reference (the reference read on one ZT-706S); the screens dmm-ohms, dmm-ohms-mega and dmm-capacitance-pico !#}
{% set k = ex("ohm-loop-10k") %}
{% set t = ex("tol-10k") %}
{% set u = ex("tol-104") %}
Every number in electronics has a unit, and most have a prefix: a letter in front of the unit that says how many times to multiply it. The instrument shows the prefix on its readings, so you can read a value without converting it.

### Units

- **Volt (V)** measures voltage, the push between two points. {{ ref("electricity/voltage", "Voltage: a difference between two points") }}
- **Ampere (A)** measures current, the flow of charge round a circuit. {{ ref("dmm-functions/current", "Current") }}
- **Ohm (Ω)** measures resistance, how hard a path makes it for current to pass. {{ ref("dmm-functions/resistance", "Resistance") }}
- **Farad (F)** measures capacitance, how much charge a capacitor can hold. {{ ref("dmm-functions/capacitance", "Capacitance") }}
- **Watt (W)** measures power, the heat a part makes each second. {{ ref("parts/resistor", "The resistor") }}
- **Hertz (Hz)** counts the waves in one second. {{ ref("scope-first/what-it-shows", "What the grid means") }}
- **Second (s)** measures time, such as the time per division of the oscilloscope. {{ ref("scope-controls/horizontal", "Time per division") }}

### The prefixes

A power of ten says how many times ten is multiplied by itself. Ten cubed, written $10^3$, is ten times ten times ten, a thousand. A negative power divides instead: $10^{-3}$ is one over $10^3$, a thousandth. Each prefix names one power of ten:

- **pico** (p) is $10^{-12}$, a millionth of a millionth.
- **nano** (n) is $10^{-9}$, a thousandth of a micro, or a thousand-millionth.
- **micro** (µ) is $10^{-6}$, a millionth.
- **milli** (m) is $10^{-3}$, a thousandth.
- **kilo** (k) is $10^3$, a thousand.
- **mega** (M) is $10^6$, a million.

{{ figure("prefix-scale", "The prefixes from pico to mega on one line of powers of ten. Each step to the right multiplies by a thousand.") }}

The letter is only a convenience: a thousand nanofarads is one microfarad, whichever prefix you write. Two rules help you read a value written with its letter. A letter in the middle of a value takes the place of the decimal point, so 4k7 means 4.7 kilo-units. When there is no prefix, R takes that place, so 4R7 means 4.7 of the unit.

### Tolerance

A part is rarely exactly the value printed on it. Its **tolerance** is the allowed distance from that value, written as a percentage. A part may be a little above or a little below its marking by that percentage, and the pack states it: the kit's resistors carry a tolerance of {{ t.tolerance }}.

{{ figure("tolerance-band", "A marked value, the band of its tolerance on either side, and one reading inside the band. Drawn, not measured.") }}

The kit's resistor of {{ k.ohms }} has its band from {{ t.low }} to {{ t.high }}. A reading anywhere in that band is within tolerance; a reading outside it is not.

Capacitors are less exact. The ceramic capacitor of {{ u.value }} in the kit may be {{ u.tolerance }} away from its marking, so its band runs from {{ u.low }} to {{ u.high }}.

### How exact a reading is

Two things limit a reading, and they are not the same.

The first is the step. The display of the instrument counts up to {{ board.dmm.counts_text }}, and a count is one step of its last digit. Each range fixes where the decimal point falls, so the step on a range is the smallest change the meter can show on that range. {{ ref("dmm-tools/ranges", "Auto and manual range") }} explains the ranges.

The second is the accuracy of the instrument itself. A figure written ±(0.5 %+3) means the true value is within half a per cent of the number shown, plus three steps of its last digit. {{ ref("reference/specifications", "Reading an accuracy figure") }} works one example.

Keep the two apart. The tolerance is the part's: the resistor may not be exactly its marking. The accuracy is the meter's: the number it shows may not be exactly the true value of what it measured. A reading that you compare with a marking carries both errors, and a difference smaller than the two errors together proves nothing.

### Measure it

You need the instrument and one 10 kΩ resistor from the pack, out of any circuit.

1. Lift both meter leads. Plug the black lead into COM and the red lead into VΩHz. Press {{ key("MODE") }} to get the multimeter if the screen shows the scope. Select resistance as in {{ ref("dmm-functions/resistance", "Resistance") }}, and check the three things: the resistor symbol at the top left, the unit beside the number, and the hint, which reads {{ says("COM+V") }}.
2. Put the black lead on one end of the resistor and the red lead on the other. Read the number and its unit at the top right. The prefix in the unit is what you are checking: the unit should read {{ says("kΩ") }} for a value of {{ k.ohms }}.
3. Lift both leads. Check the reading against the band from the tolerance section. It should lie inside the band from {{ t.low }} to {{ t.high }}, widened by the meter's own figure for its range, as in {{ ref("reference/specifications", "Reading an accuracy figure") }}. That is the check: a part whose marked value lies within its tolerance, and a meter whose error you know.
4. Now the time. Press {{ key("MODE") }} to get the oscilloscope, and show the 1 kHz square the instrument puts on the generator terminal while the scope is in use, as in {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. Set the time per division so that a few waves cross the grid. Read the time per division on the F1 card, the Scale card, the number after the volts, with its unit, {{ says("us") }} or {{ says("ms") }}, as in {{ ref("scope-controls/horizontal", "Time per division") }}.
5. Count the divisions across one whole wave, and multiply that count by the time per division. The check: a wave of 1 kHz lasts one millisecond, so the product should be close to 1000 µs or to 1 ms, depending on the unit you read.{% if board.observed is defined and board.observed.probe_reference is defined %} The reference is nominal. On one ZT-706S it read {{ board.observed.probe_reference.frequency }}, which gives a period a little longer than one millisecond.{% endif +%}

### In the instrument

The meter shows these prefixes on its readings: kΩ in the picture below, MΩ in the next, and pF on the capacitance screen for a small part.

{{ shot("dmm-ohms", "Resistance in kilohms. The reading is a test value; yours will differ.") }}

{{ shot("dmm-ohms-mega", "Resistance in megohms. The reading is a test value; yours will differ.") }}

{{ shot("dmm-capacitance-pico", "A small capacitor in picofarads, with the range label beside AUTO. The reading is a test value; yours will differ.") }}

The oscilloscope's time scale uses µs and ms. The prefixes k and M are explained in the box of {{ ref("dmm-first/resistor", "Measure a resistor") }}, and milli in the box of {{ ref("dmm-functions/millivolts", "Millivolts") }}. Those boxes stay where they are.

**Read more.** {{ book() }}.
