{#! sources: datasheet:Texas Instruments, "NE555 and family" (NA555, NE555, SA555, SE555), SLFS022K, revised March 2026, p1 (the two levels, about two thirds and about one third of the supply), p3 (the pin functions: TRIG, THRES, RESET, CONT, OUT and DISCH), p4 (the supply and the output current), p10 (the functional block diagram), p11 (monostable operation: the pulse width), p12 (astable operation: equations 1 to 6), printed through ex("ds-ne555") from course/datasheets.yml; circuits/parts.yml (u-timer: the NE555, and the CMOS kinds named as fitting its pins); circuits/circuits.yml (timer-astable, timer-oneshot) through tools/circuits.py (astable_facts, oneshot_facts); course/examples.yml (timer-spread, the spread of the astable's timing from the parts' tolerances); this manual: practice/timer-astable and practice/timer-oneshot (the circuits), chips/pins (the lead numbers), scope-measure/readouts (the frequency and duty readouts) !#}
{% set n = ex("ds-ne555") %}
{% set s = ex("timer-spread") %}
{% set a = circuits["timer-astable"].facts %}
{% set o = circuits["timer-oneshot"].facts %}
The NE555 is a timer: a chip that switches its output high or low at moments set by a resistor and a capacitor outside
it. Two comparators inside it watch the capacitor's voltage, against two levels. The sheet puts the levels at
{{ n.thres_share }} for the threshold and {{ n.trig_share }} for the trigger (page {{ n.thres_share_page }}).

### What it does

The parts outside the chip set its times. The capacitor charges or discharges through the resistors. When its voltage crosses
one of the two levels, the chip changes its output. The chip also has a transistor that can pull the capacitor's pin to
ground, which empties the capacitor. Between those moments the output stays where it is.

### What it looks like

The kit's NE555 is an eight-lead DIP. The sheet's pin table gives its pins as {{ n.pins }} (page {{ n.pins_page }}), with
the lead numbers counted as in {{ ref("chips/pins", "How the leads of a chip are counted") }}.

### Its symbol

The block drawing below stands for the chip: it shows the parts inside, and its pins are drawn at its edge. The sheet's own
block diagram, on page {{ n.block_page }}, names these groups: {{ n.block }}. Our drawing is drawn from that description,
not copied from the sheet's figure.

{{ figure("ne555-block", "The NE555's parts as its sheet describes them: a resistor divider that sets two levels, a trigger comparator, a threshold comparator, a latch, an output stage, and the discharge transistor. Drawn from the sheet's description, not measured.") }}

### How it is specified, and what may replace it

The sheet's recommended supply is {{ n.vcc_rec }} (page {{ n.vcc_rec_page }}). The sheet rates the output at most
{{ n.io_max }} (page {{ n.io_max_page }}); beyond that the chip may be damaged. A replacement must have the same eight
pins, a supply range that covers the circuit's supply, and an output current that covers its load.

The parts list names the CMOS kinds TLC555, LMC555 and ICM7555 as fitting the same pins. This section does not carry any
of their figures over, since we have read the NE555's sheet only. The sheet advises running the NE555
at {{ n.freq_max }} to hold distortion down, and names the TLC555 CMOS timer for higher frequencies (page
{{ n.freq_max_page }}).

### How it fails, and how the instrument shows it

We expect a failed timer to hold its output high or low whatever the resistors and the capacitor do. On the
oscilloscope we expect that as a flat line, at the supply or at 0 V. We have not measured a failed NE555 on purpose.

### Inside: the latch and the discharge transistor

The trigger comparator sets a latch when the trigger goes below {{ n.trig_share }}. That drives the output high, and it
turns the discharge transistor off, so that the capacitor can charge. The threshold comparator resets the latch when the
threshold goes above {{ n.thres_share }}. That drives the output low, and it turns the discharge transistor on: the
transistor conducts, and it pulls the discharge pin to the ground, as the pin functions say (page {{ n.pins_page }}). The
reset pin overrides both: it drives the output low while it is held low. The output stage supplies the current the load
needs. The discharge transistor is the part that empties the timing capacitor between cycles.

### Where it sits in the instrument

{% if board.inside is defined %}We have not identified a 555 timer on our board.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

### Astable: a timer that runs by itself

In the astable connection the two resistors and the capacitor set the period. The capacitor charges through both resistors
until it reaches {{ n.thres_share }}, and then discharges through the second resistor until it falls to {{ n.trig_share }}.
At our supply of {{ a.supply }} those levels are about {{ a.two_thirds }} and about {{ a.third }}.
The sheet gives the formulas on page {{ n.astable_th_page }}, with its own symbols: {{ n.astable_th }}; {{ n.astable_tl }};
{{ n.astable_t }}; and {{ n.astable_f }}. The sheet's RA is our R1, the resistor from the supply to the discharge pin, and its
RB is our R2, the resistor from there to the threshold and trigger pins. The duty cycle of the output is the high time over
the period. {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }} builds it, where it runs at
{{ a.frequency }}, with a duty of {{ a.duty }}.

{{ figure("timer-astable-wave", "The capacitor's voltage swings between the two levels, and the output is high while the capacitor charges. Computed from the formulas of the section, not measured.") }}

### One-shot: a pulse on a trigger

In the monostable connection the output goes high when the trigger is pulled below {{ n.trig_share }}, and stays high for a
time the timing resistor and capacitor set. The sheet gives it as {{ n.monostable_tw }} (page {{ n.monostable_page }}): its
RA is our R2 and its C is our C1. The {{ ref("practice/timer-oneshot", "One pulse from a push button") }} section builds it,
and its pulse comes out at {{ o.pulse }}.

### Measure it

You need the astable of {{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the oscilloscope and both probes.
Build it as that section says, and read its output on channel 1.

1. Read the frequency and the duty on the oscilloscope, as {{ ref("scope-measure/readouts", "Choose the readouts") }}
   explains. The duty is the share of each period that the output spends high.
2. Check the frequency against the spread of the parts. The parts' tolerances alone put the frequency between
   {{ s.f_low }} and {{ s.f_high }}, and the duty between {{ s.duty_low }} and {{ s.duty_high }}. The sheet's level ranges can
   move the frequency further than that: the threshold is {{ n.thres_5v_range }} at a 5 V supply
   (page {{ n.thres_5v_range_page }}) and {{ n.thres_15v_range }} at 15 V (page {{ n.thres_15v_range_page }}), and the
   trigger is {{ n.trig_5v_range }} at 5 V (page {{ n.trig_5v_range_page }}). Our supply is {{ a.supply }}, from the battery,
   which is not one of those. If the reading lies outside the parts' spread, the level ranges can account for it.
3. Put channel 2 on the capacitor, with the probe at X10 and the channel's probe row at 10:1, as
   {{ ref("switching/transistor-switch", "Switching a coil") }} step 5 does, and its ground clip on the common point. At X10
   the probe loads the timing node least. The wave should run between about {{ a.third }} and about
   {{ a.two_thirds }}. The output on channel 1 changes state as the capacitor reaches each level.

**Check.** The output changes state each time the capacitor reaches about {{ a.third }} or about {{ a.two_thirds }},
and the frequency and the duty lie between the bounds of step 2. A reading outside those bounds is what step 2
explains, not by itself a fault.

**Read more.** {{ book() }}.
