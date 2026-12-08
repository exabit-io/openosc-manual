{#! sources: zoyi:safety instructions (ZT-703S and ZT-706S manuals, PDF p5-6), probe safety (both, PDF p13); wiki:USB-and-Remote-Mode; src:include/openosc/measurement/dmm/voltage_warning.hpp; docs/SCPI_DESKTOP.md (Multimeter voltage warning); release:v0.23.7; board:manual.caution_dc, board:manual.caution_ac (the manufacturer's caution, PDF p5-6) !#}
**Mains** is the electricity in the wall sockets of a building, and in the wiring behind them. It is
not a place to learn with this instrument, and this manual contains no mains measurements. Whatever
the markings beside the jacks allow, do not measure mains while you are learning.

The reasons:

- Mains is far above the level at which the manufacturer warns of serious harm to the body:
  {{ board.manual.caution_ac }} AC or {{ board.manual.caution_dc }} DC.
- The ground clips of the two oscilloscope probes are joined to each other. In the manufacturer's
  words: "The ground line between the two channels is the same, and during measurements, the ground
  clip is always grounded or connected to the same potential."
- With the USB cable plugged into a computer, the ground clips of both probes are joined to the
  computer's ground. See {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

::: {.callout .jargon}
**Ground** is the point that voltages in a circuit are measured from. On this instrument it is the
ground clip of each probe; the two clips are joined inside. It is not the same as **earth**, the
protective wire of a building's mains wiring. A **live** point is one that has a voltage on it,
measured from ground.
:::

### The ground clip and a live point

The ground clip is not just a second contact that you may put anywhere. It is joined to the other
channel's clip, and to the USB port. Clip it to a point that is not at ground, and current can flow
through the instrument and whatever it is plugged into.

::: {.callout .safety}
**Never** let a probe's ground wire touch high voltage. The manufacturer forbids it while the USB
cable is connected for charging: it can damage the instrument and injure you. Measuring a circuit
with a different ground, such as mains-powered equipment, with the USB cable connected to a computer
can short that voltage through the instrument and the computer. That can damage both and is
dangerous. **Never measure mains voltages with the USB cable connected.**
:::

Do not read this as permission to probe mains on battery power. Nothing in the manufacturer's
manual or in OpenOSC says that it is safe.

The multimeter can also show a warning triangle when a voltage reaches a threshold you set, as in
{{ ref("dmm-tools/voltage-warning", "Voltage warning") }}. The triangle is an aid, not a test. No triangle does not mean
that a point is free of voltage: check that with a suitable method before you touch it.

### What to practise on instead

These give you real signals and real readings, with no mains wiring in reach:

1. **Batteries.** AA, AAA or a 9 V block. Start with
   {{ ref("dmm-first/battery", "Measure a battery") }}.
2. **USB power from a power bank**, through a small breakout board that brings its wires out.
3. **The DC output of a plug-in adapter**, the low-voltage cable, never its plug or the socket. Read
   the label first. Use it only if all four are true: you know that its output is separated from mains, its
   case and cable are undamaged, the label gives a DC output below {{ board.manual.caution_dc }}, and the label's
   drawing shows which wire is negative. The label says what the output is meant to give; it does not show that the
   output is separated from mains. If you do not know that it is, use a battery instead. An adapter with an AC output
   has no negative wire: it belongs only to the exercise in {{ ref("dmm-functions/ac-voltage", "AC voltage") }}, with
   the conditions given there.
4. **The instrument's own generator**, into its own oscilloscope. See
   {{ ref("generator/what-for", "What a signal generator is for") }}.

::: {.callout .safety}
Before you probe the output of an adapter or any other powered circuit, unplug the instrument's USB
cable and run on battery. Put every ground clip on one point: the output's negative wire, as the drawing on the label
shows. If the label does not show which wire is which, or you do not know that the output is separated from mains,
do not connect. Running on battery takes the computer out of the path, nothing more: it does not make the circuit
safe.
:::

### Cautions for any voltage above {{ board.manual.caution_ac }} AC or {{ board.manual.caution_dc }} DC

Keep your fingers behind the protective collar of the probe, and do not touch the metal tip. When you
use an oscilloscope probe, make sure the cover of the USB port is firmly closed, so that you cannot
touch its bare metal.

::: {.callout .try}
Collect the plug-in adapters you own and read their labels. For each, find the line that gives the
output and whether it is DC or AC. For a DC output, find the drawing that shows which wire is negative; an AC output
has none. Then note what the label does not tell you: whether the output is separated from mains.
:::
