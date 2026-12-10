{#! sources: circuits/sketches/program_loop (HALF_US, the wait at each level, and the sketch's own NOT RUN note); course/examples.yml (program-half: the wait as a number, its bytes and bits, by circuits.constant; program-period: the period it makes, the frequency, the period once the wait is changed, and the scope setting that shows four divisions a period, from the timebases of the firmware); the Arduino core's HIGH and LOW (1 and 0) and the sixteen-bit int of the ATmega328P (standard, as the core and the sheet give them); this manual: install/firmware (the firmware is a program of numbers) !#}
{% set n = ex("program-half") %}
{% set p = ex("program-period") %}
### A processor runs numbers in order

A processor does not know what a program means. It fetches a number from memory, does what that number says, and fetches the next one. A **program** is a list of such numbers, and the firmware that runs the instrument is one of them ({{ ref("install/firmware", "The firmware") }}). A sketch is written as text, and the Arduino tools turn it into the same kind of list before the board runs it.

The sketch program_loop sets its pin high, waits, sets it low, waits, and starts again. Its wait is one constant, {{ n.dec }} microseconds, and the processor does the same steps in the same order each time round.

{{ figure("numbers-program-loop", "The loop as its five steps, and the same loop as the numbers it holds: the high level as 1 and the low as 0, the wait as its number and as two bytes. Worked from the sketch's constant, not read off a screen.") }}

The levels are numbers too: a pin set high is a 1, and a pin set low is a 0. The wait is the number {{ n.dec }}, which is {{ n.hex }} in hexadecimal. On this board an int is sixteen bits, so the wait is written as two bytes, the high one first, and its bits are {{ n.bits }}.

### The period is two waits

Each time round the loop the pin is high for one wait and low for one wait. So the period is two waits: {{ p.half }} each, {{ p.period }} in all, which is a frequency of {{ p.freq }}. The loop's own instructions take some time too. The sketch does not print that time, and no one of ours has measured it: it is what is left over when the period is read on a board.

### Measure it

This sketch is NOT RUN. Its host check compiles it against stand-ins, and we have not loaded it onto a board, so the readings below are the ones it should give. You need the kit's board, the sketch program_loop from circuits/sketches, the probe on D9 and the ground clip on GND. Load each version from the computer as {{ ref("practice/sketches", "Load a sketch") }} says. Then unplug the board, power it from a USB power bank, and only then clip the probe on D9, as {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} requires.

1. Set the time per division to {{ p.division }}, which shows four divisions a period, and the channel to 2 V per division, so that the pin's whole swing fits the screen. Set the trigger on the rising edge of channel 1, as {{ ref("scope-trigger/edge", "The edge trigger") }} describes, so that the trace starts at the same point each time.
2. Put the two cursors on two rising edges one period apart, and read the period. It should be {{ p.period }} plus the loop's own time.
3. Change HALF_US to {{ p.to_us }} (microseconds, which is {{ p.to }}) in the sketch, load it again the same way, and read the period.

**Check.** Subtract the first period from the second. The difference must be {{ p.moved }}, to within the cursor's step: each reading is good to a pixel, {{ p.pixel }}, so the difference is good to about two. It is twice the change in the wait: the wait goes from {{ p.half }} to {{ p.to }}, and two waits make a period. The loop's own time is the same in both readings, so it cancels. If the difference is half of {{ p.moved }}, the cursors were half a period apart, not a whole one.

### In the instrument

{% if board.inside is defined %}The instrument's processor runs its firmware, which is such a list of numbers ({{ ref("install/firmware", "The firmware") }}). The drawing of the blocks names the external NOR flash, which keeps its bits without power, and a USB link ({{ ref("inside/blocks", "How the parts work together") }}). We have not traced which numbers are held where.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
