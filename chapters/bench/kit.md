{#! sources: circuits/parts.yml; tools/build.py (shopping) !#}
All the circuits in this chapter are made from one small collection of parts. Buy it once. The parts
are the most common ones there are, and they are sold in assortment packs: a pack costs little more
than a handful of single parts and leaves you with spares.

**What it is for.** Knowing what to order before you start, so that no circuit stops for a missing
part.

Any shop's pack of the kind named will do. The middle column is what to type into the shop's search
box. No shop and no price is named here, because both change faster than a manual.

{{ shopping() }}

You also need the instrument with its two probes and its test leads. The circuits with a small computer
board also need a USB power bank, and a computer with a USB data cable to load the sketches. The remote-control
circuit needs an infrared remote control: {{ ref("practice/infrared", "Signals from a remote control") }} says which
kind its decoder reads.

### Check the pack when it arrives

1. Find the resistors you will use most: 1 kΩ, 10 kΩ and 100 kΩ. Measure one of each, as in
   {{ ref("dmm-first/resistor", "Measure a resistor") }}. A reading within a hundredth of the value is
   normal for these.
2. Find the capacitors marked **103** and **104**. They are 10 nF and 100 nF. Measure one of each, as
   in {{ ref("dmm-functions/capacitance", "Capacitance") }}. Capacitors are less exact than resistors:
   a reading a fifth away from the value is common.
3. Test one LED with the diode test, as in
   {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.

::: {.callout .tip}
Keep the resistors on their paper strips and write the value on each strip. Sorting loose resistors by
their colour bands is slow. Measuring them is quick.
:::
