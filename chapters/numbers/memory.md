{#! sources: datasheet:Texas Instruments, NE555 and family, SLFS022K, revised March 2026 (the pin functions, page 3; the functional block diagram, page 10), read through course/datasheets.yml (ds-ne555: reset_low, trig_low, thres_high); the block drawing ne555-block (tools/figures.py, from the sheet's block diagram, page 10); this manual: practice/timer-oneshot (the chip's build), practice/timer-astable (the control capacitor), practice/bounce (what a push button does), chips/inputs-outputs (what a pin does), numbers/levels (the input limits), dmm-functions/dc-voltage, scope-controls/horizontal, scope-measure/readouts, inside/blocks (the block diagram); book citations are printed by book() from the manual's data !#}
{% set n = ex("ds-ne555") %}
A bit is one of two states. A latch is a circuit that holds one: set it, and it stays set; reset it, and it stays reset.
It changes only when an input tells it to. Memory is many such bits, and some memory keeps its bits with the power off.

The NE555 has a latch inside it. Its inputs act on that latch, and the sheet gives what each one does to the output
and to the discharge pin, in its pin functions table:

- The trigger, pin 2, when it is pulled low: {{ n.trig_low }} ({{ n.trig_low_condition }}, page {{ n.trig_low_page }}).
- The reset, pin 4, when it is pulled low: {{ n.reset_low }} ({{ n.reset_low_condition }}, page {{ n.reset_low_page }}).
- The threshold, pin 6, when it is above the voltage on the control pin: {{ n.thres_high }} ({{ n.thres_high_condition }},
  page {{ n.thres_high_page }}).

The sheet's block diagram, drawn by us from it, shows the same thing: two comparators, one for the trigger and one for the
threshold, and a latch that the reset can clear.

{{ figure("ne555-block", "Our block drawing of the NE555 from the sheet's block diagram: the trigger comparator sets the latch, the threshold comparator and the reset clear it, and the latch drives the output and the discharge pin.") }}

### The 555 as a set-reset latch

The trigger sets the latch and the reset clears it. To use only those two, we tie the threshold pin to ground, so the
threshold comparator never sees a voltage above its level, and the only inputs that act are the two we press. A resistor
from each of those pins to the supply holds it high while its button is up. Pressing the button pulls the pin low.

The latch keeps its state between presses, so the output stays where the last button put it. The sheet says the reset can
override the trigger (page 10).

### Measure it

You need the NE555 on the breadboard, a 9 V battery, two push buttons, two resistors of the value R1 has in
{{ ref("practice/timer-oneshot", "One pulse from a push button") }}, a capacitor of the value C2 has on the control pin in
{{ ref("practice/timer-astable", "A 555 timer that runs by itself") }}, the clip leads, the meter and the probe. We do not
use the timing parts of the one-shot, or its LED.

1. Push the NE555 across the centre gap of the breadboard, with pin 1 in the ground row, as
   {{ ref("practice/timer-oneshot", "Build it") }} does for the chip.
2. Connect pin 8 to the supply row.
3. The reset: a resistor from pin 4 to the supply row, and a push button from pin 4 to the ground row.
4. The set: a resistor from pin 2 to the supply row, and a push button from pin 2 to the ground row.
5. Pin 6 to the ground row. The capacitor from pin 5 to the ground row. Pin 7 is left open.
6. The output, pin 3, to channel 1's probe. The probe's ground clip goes to the ground row. The meter's leads stay off the
   circuit until step 8.
7. Check every wire against these steps. Then connect the battery, last: its plus to the supply row, and its minus to the
   ground row. Check its polarity against the chip's pins before its leads touch anything.

8. Read the supply first: with both leads lifted, select DC volts, and check the three things in
   {{ ref("dmm-first/battery", "Measure a battery") }}. Put the black lead on the ground row, then the red lead on the supply row.
   Read it, lift the red lead, and put it on the output, pin 3. The black lead stays on the ground row.
9. Set channel 1 to DC coupling, and choose the volts per division so that the battery's voltage fits on the screen (the zero can move
   down, as {{ ref("scope-controls/vertical", "Vertical") }} explains). Set the time per division to one second, as
   {{ ref("scope-controls/horizontal", "Horizontal") }} shows.
10. Press the set button and hold it. The output goes high. Let it go: the output stays high. Read it on the meter, as
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }} shows, and on channel 1, with
   {{ ref("scope-measure/readouts", "Automatic measurements") }}.
11. Press the reset button and let it go. The output goes low, and stays low.
12. Press both buttons at once. The output goes low. Let go of the set button first, then the reset button: the output stays
   low through both. If you let go of the reset first, the set button is still pressed, and the output goes high.
13. Repeat the set and the reset a few times, pressing the buttons slowly, and read the output each time.

A push button bounces, as {{ ref("practice/bounce", "A push button and its bounce") }} shows. This section does not measure
the bounce of these buttons.

**Check.** The output stays where the last button put it: after the set button it reads high and stays high once the button is
let go; after the reset button it reads low and stays low. Press both, let go of the set button first, then the reset button,
and the output stays low through both. The meter and channel 1 show the same state. The check is about the state. This section
does not quote a level for the output.

### In the instrument

{% if board.inside is defined %}The block diagram in {{ ref("inside/blocks", "How the parts work together") }} names the external NOR flash, which keeps
its bits with the power off. The processor's working memory (RAM) loses its bits when the power goes.{% else %}We have not examined the board of the ZT-703S, so we do not say what its memory holds.{% endif +%}

**Read more.** {{ book() }}.
