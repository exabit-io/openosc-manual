{#! sources: circuits/parts.yml (bt-9v, a-nano, hook-leads); DECISIONS.md P2, R7, R22; this manual: practice/building, dmm-first/battery, safety/usb-not-isolated, generator/background !#}
A circuit needs a source of power, and every circuit in this manual uses one of three: a 9 V battery, a USB power bank
for the small computer board, or the instrument's own generator. None needs mains, and nothing from a wall socket
belongs on a breadboard. This section says how each one is connected, and how you check the battery before you rely
on it.

### The 9 V battery

{{ figure("battery-clip", "The 9 V battery on the breadboard. The clip's red wire goes to the rail you use as +9 V, its black wire to the ground rail.") }}

The battery snaps into a clip with two wires. The red wire is the battery's plus side and the black wire its minus
side. Both wire ends go into the long rails at the edge of the breadboard: the red one into the rail you use as
+9 V, the black one into the rail you use as ground. Use the same two rails every time.

A battery is rarely exactly 9 V. A new one reads a little more, and the reading falls as it is used. Measure it
before you build, as in {{ ref("dmm-first/battery", "Measure a battery") }}, and again when a circuit behaves
strangely: a flat battery is the most common fault of all.

### The USB power bank

The small computer board runs from a USB power bank while you measure, not from a computer. The instrument's USB
port is not isolated from its inputs, and neither is a computer's: read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before a computer is connected to anything on
the breadboard. {{ ref("practice/building", "The small computer board") }} says how the board sits beside or in the
breadboard.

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

1. Build nothing yet. Put the battery's clip on the battery, and its two wires into the two rails.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both meter leads in the air, select DC
   volts and check it as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
3. Put the black lead in a hole of the ground rail first, then the red lead in a hole of the +9 V rail. Read the
   voltage, then lift both leads.

A reading close to nine volts, with no minus sign, shows that the battery is good and its wires are in the rails you
meant. A minus sign means the red and black wires are the other way round: take the clip off and put them right. A
reading far below nine volts means a flat battery, or a clip that is not pressed onto the battery. Each of these is
what a wrong setup looks like, so the reading checks itself.

**Read more.** {{ book() }}.
