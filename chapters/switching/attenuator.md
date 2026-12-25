{#! sources: physics: two resistors in series across a voltage give across the lower one the voltage times the lower over the sum, and an input that draws current loads the lower one (standard relations; no figure copied); course/examples.yml (attenuator-divider: the 9 V battery over 1 MΩ and 100 kΩ); circuits/parts.yml (bt-9v, r-1m, r-100k); board:probe (the leaflet of the P2060 probe: input_resistance, input_capacitance, max_input; one ZT-706S's photographs), board:manual.scope_impedance, scope_x1 and scope_x10 (the makers' manuals, PDF p39, the same table: input impedance, and limits in DC + AC peak), board:observed.probe_reference (one reading, on one ZT-706S, seen once, at X10 and 1:1); this manual: scope-first/probe, scope-first/first-signal, safety/limits, analysis/thevenin (a meter is a load), dmm-functions/dc-voltage (the ranges), dmm-first/battery, bench/breadboard (clip leads), settings/device/power/generator-reference; figure attenuator !#}
{% set x = ex("attenuator-divider") %}
{% set s = ex("probe-split") %}
{% set p = board.observed.probe_reference if board.observed is defined and board.observed.probe_reference is defined else none %}
### A divider brings a voltage down

Two resistors in series across a voltage make a **divider**. The voltage across the lower one is the whole voltage times the lower resistance over the sum. With {{ x.volts }} across {{ x.top_ohms }} above {{ x.bottom_ohms }}, the lower resistor has {{ x.out_volts }}: one part in {{ x.ratio }}. The current through the pair is only {{ x.current }}.

{{ figure("attenuator", "A divider of two resistors across a voltage, its output across the lower one; beside it the probe and the instrument's input drawn as a divider of ratio ten. No values inside.") }}

Whatever reads the output is a load across the lower resistor, and it draws some current, so the output falls. {{ ref("analysis/thevenin", "One source and one resistance in place of a network") }} works that out for the meter. The manufacturer gives no input resistance for the meter's volts, so we give no figure for it, and a reading across the lower resistor may come out lower than the worked one.

### The probe is a divider

An X10 probe is a divider of ratio ten, built into the probe, so that the instrument's input sees a tenth of the voltage at the tip. The channel's Probe row must say 10:1 for an X10 probe, or the readings are a tenth of the voltage at the tip ({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}).

{% if board.manual is defined and board.manual.scope_x1 is defined %}These figures are the makers', not ours. The manufacturer's manual gives the oscilloscope's input impedance as {{ board.manual.scope_impedance }} and its input limit as {{ board.manual.scope_x1 }} at X1 and {{ board.manual.scope_x10 }} at X10 ({{ ref("safety/limits", "What the inputs can take") }} says more). They are the oscilloscope's, not the meter's: the manuals give no input resistance for the meter's volts, so none may be carried over to it.{% endif +%}

{% if board.probe is defined %}The probe's leaflet gives its input resistance as {{ board.probe.input_resistance }}, for X1 and X10, its input capacitance as {{ board.probe.input_capacitance }}, and its limit as {{ board.probe.max_input }}, falling with frequency above about 50 kHz. It gives no internal resistances. Worked from the two sources, and printed by neither: the probe's {{ s.probe_x10 }} at X10 less the input's {{ s.scope_in }} leaves about {{ s.inside }} in the probe, over the input's {{ s.scope_in }}, which is one part in {{ s.ratio }}.{% else %}No leaflet of this edition's probe gives us its resistances, so we work none out.{% endif +%}

The meter's ranges are listed in {{ ref("dmm-functions/dc-voltage", "DC volts") }}. No source of ours says how they are made.

### Measure it

You need the probe, the 9 V battery, a {{ x.top_ohms }} and a {{ x.bottom_ohms }} resistor, the test leads, two clip leads ({{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }}) and the breadboard.

1. With the generator's output off, the instrument puts a 1 kHz square wave on the signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off. Connect the probe to channel 1 and its hook to the signal terminal, as {{ ref("scope-first/first-signal", "Put a signal on the screen") }} says. Set the probe's switch to X10 and the channel to {{ says("1:1") }}, and read the peak-to-peak height.
2. Set the channel to {{ says("10:1") }}, and read it again.
3. Set the probe's switch to X1 and the channel to {{ says("1:1") }}, and read it again.
{% if p is not none %}
On one ZT-706S, with the probe at {{ p.probe_switch }} and the channel at {{ p.channel_setting }}, the screen read {{ p.screen_read }}, and the signal was {{ p.peak_to_peak }}. That is one reading, on one instrument, seen once.
{% endif %}
4. With the battery off, push the {{ x.top_ohms }} resistor in from row A to row B, and the {{ x.bottom_ohms }} from row B to row C. Put the battery's red wire in row A and its black wire in row C, and connect the battery last.
5. With both leads lifted, select DC volts, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Clip the black lead on row C and the red lead on row B, and read. Then clip the red lead on row A, and read again. Lift both clips, and disconnect the battery.

**Check.** In step 1 the height is about a tenth of step 2's, and step 3 reads about the same as step 2. It is "about": {% if board.probe is defined %}an X1 probe loads the source with 1 MΩ and an X10 with 10 MΩ, by the leaflet, and{% else %}the two positions load the source differently, and{% endif %} the source's own resistance is unknown. In step 5 the second reading divided by the first is close to {{ x.ratio }}, and the first reading is close to {{ x.out_volts }}. If it is lower, the meter's own input is loading the lower resistor, which the manufacturer gives no figure for.

### In the instrument

{% if board.inside is defined %}The instrument's two input channels pass through a front end before the converter ({{ ref("inside/blocks", "What the drawing shows") }}). We have not identified an attenuator in it by any marking.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
