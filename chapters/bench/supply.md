{#! sources: circuits/parts.yml (bt-9v, a-nano, hook-leads, cellholders); the owner's notes of 2026-12-10 (the AA and AAA holders with wire leads, joined in series); course/examples.yml (aa-short-150m, aa-short-300m from datasheet:Energizer E91, Form E91NA0323, p1, and Energizer's bulletin "Battery Internal Resistance" v1.1.0 for its condition; six-aa-short-900m, six-aa-short-1800m); datasheet:Energizer 522, Form 522GL1019 (no internal resistance or short-circuit figure); course/datasheets.yml uno_r3_usb (Arduino A000066 schematic, UNO-TH_Rev3e) and nano_usb (Arduino A000005 schematic, NanoV3.3); DECISIONS.md P2, R7, R22; this manual: practice/building, dmm-first/battery, safety/usb-not-isolated, generator/background !#}
{% set a1 = ex("aa-short-150m") %}{% set a2 = ex("aa-short-300m") %}{% set s1 = ex("six-aa-short-900m") %}{% set s2 = ex("six-aa-short-1800m") %}
{% set u = ex("ds-uno-r3-usb") %}{% set n = ex("ds-nano-usb") %}
A circuit needs a source of power, and every circuit in this manual uses one of three: a 9 V battery, a USB power bank
for the small computer board, or the instrument's own generator. None needs mains, and nothing from a wall socket
belongs on a breadboard. This section says how each one is connected, and how you check the battery before you rely
on it.

### The 9 V battery

The 9 V battery takes either of two forms, and this part means either when it says "the 9 V battery". The first is six
AA or AAA cells in series, in plain holders with wire leads: a holder of four and a holder of two, for example, or two
holders of three. Join the holders plus to minus, so that the six cells are in one chain, and put the chain's two end
wires into the long rails at the edge of the breadboard: the wire from the plus end into the rail you use as +9 V, the
wire from the minus end into the rail you use as ground. Most homes can fill the holders from a drawer. The second form
is a 9 V block, which snaps into a clip with two wires.

{{ figure("battery-clip", "The 9 V block on the breadboard. The clip's red wire goes to the rail you use as +9 V, its black wire to the ground rail.") }}

The clip's red wire is the block's plus side and the black wire its minus side. Its two wire ends go into the same
two rails, the red one into +9 V and the black one into ground. Whichever form you use, use the same two rails every
time.

A battery is rarely exactly 9 V. A new one reads a little more, and the reading falls as it is used. Measure it
before you build, as in {{ ref("dmm-first/battery", "Measure a battery") }}, and again when a circuit behaves
strangely: a flat battery is the most common fault of all.

What a short can draw from the supply is why two rules come first: look for a short before the supply goes on, and
connect it last ({{ ref("bench/safe", "Stay safe while you build") }}). Energizer's sheet for its AA cell gives a
nominal internal resistance of {{ a1.ohms }} to {{ a2.ohms }} for a fresh cell (E91, page 1); Energizer's own bulletin
takes that figure with a short pulse and calls it "a general guideline and not a precise value". Six such cells in
series are {{ s1.volts }} behind {{ s1.ohms }} to {{ s2.ohms }}, so a dead short across the chain could draw something
like {{ s2.current }} to {{ s1.current }} and turn {{ s2.power }} to {{ s1.power }} into heat in the wires and the cells.
Take those as an order of size: a dead short loads the cells far harder than the pulse the figure was taken with.
Energizer's sheet for its 9 V block gives no such figure, so we do not compare the two. The rules are the same for
both.

### The USB power bank

The small computer board runs from a USB power bank while you measure, not from a computer. The instrument's USB
port is not isolated from its inputs, and neither is a computer's: read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before a computer is connected to anything on
the breadboard. {{ ref("practice/building", "The small computer board") }} says how the board sits beside or in the
breadboard.

The power bank runs the small computer board through the board's USB socket; it does not feed the breadboard's rails.
Between that socket and the board's 5 V rail, each of Arduino's own two boards carries a resettable fuse. On the Uno
R3 its schematic shows a fuse, {{ u.fuse }}, on the USB supply, and then a transistor switch, {{ u.switch }}, to the
5 V rail. On the Nano its schematic shows a fuse, {{ n.fuse }}, and then a diode, {{ n.diode }}. Neither schematic
gives a limit for what the board's 5V pin may give or take. A compatible board is another design: its own
schematic says what it carries.

### The instrument's generator

The generator is a source too: it makes the signal that many circuits are fed with. How its leads are connected, and
why its signal lead goes on last, is in {{ ref("practice/building", "Connect the generator") }}. While the
oscilloscope is in use and the generator's output is off, the instrument puts a 1 kHz square on the generator's
signal terminal, unless {{ ref("settings/device/power/generator-reference", "1 kHz reference") }} is switched off.
So switching the output off does not take that source away: unclip the signal lead.

### The order

The supply goes on after the wiring is finished, and the generator's signal lead goes on last of all, as steps 5 to 8
of {{ ref("practice/building", "Build it") }} say. A supply comes off before a part or a wire is changed, as
{{ ref("bench/safe", "Stay safe while you build") }} says.

### Measure it

1. Build nothing yet. Join the holders into a chain of six cells, or put the clip on the block, and put the two end
   wires into the two rails.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both meter leads in the air, select DC
   volts and check it as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
3. Put the black lead in a hole of the ground rail first, then the red lead in a hole of the +9 V rail. Read the
   voltage, then lift both leads.

A reading close to nine volts, with no minus sign, shows that the battery is good and its wires are in the rails you
meant. A minus sign means the red and black wires are the other way round: take the clip off and put them right. A
reading far below nine volts means a flat battery, a cell that is loose or the wrong way round in its holder, or a
clip that is not pressed onto the block. Each of these is
what a wrong setup looks like, so the reading checks itself.

**Read more.** {{ book() }}.
