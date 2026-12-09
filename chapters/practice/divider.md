{#! sources: circuits/circuits.yml (divider); tools/circuits.py (divider_facts); book: The Art of Electronics, third edition, sections 1.2.3 and 1.2.5 (read for the citation; nothing is copied); this manual: dmm-first/battery, dmm-first/resistor, dmm-first/which-jack, dmm-functions/dc-voltage, dmm-functions/resistance, dmm-functions/millivolts, dmm-tools/ranges, dmm-tools/relative, safety/current-jacks; zoyi:resistance (ZT-703S manual, PDF p30) !#}
{% set c = circuits["divider"].facts %}
Two resistors in a row across a battery share its voltage between them. The point where they meet sits at a
fraction of the battery's voltage, and that fraction depends only on the two resistors. Many circuits that need
a steady voltage smaller than the battery's start from a divider like this one.

**What it teaches.** How a battery's voltage is split between two resistors, why the split sags when something
is connected to the middle point, and how to measure a voltage in the millivolt range.

{{ circuit("divider", "A voltage divider. Two resistors share the battery's voltage. The multimeter reads the point between them, across the lower resistor.") }}

### What you need

{{ bom("divider") }}

You also need the multimeter and its two test leads.

### Measure the resistors first

Measure each resistor on its own, before you build anything. Resistance is measured with the power off: the
battery must not be connected, and no current may flow through the resistor.

1. Plug the black lead into COM and the red lead into VΩHz, as in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
   Then select resistance as in {{ ref("dmm-functions/resistance", "Resistance") }}: the top left shows the resistor symbol,
   the unit is Ω, kΩ or MΩ, and the hint reads {{ says("COM+V") }}.
2. Touch the two test leads to the two legs of **R1**, and read the value, as in
   {{ ref("dmm-first/resistor", "Measure a resistor") }}. A resistor from these packs is within a hundredth of its
   printed value, so the reading should agree closely with the parts list.
3. Do the same for **R2**, then lift both leads.
4. If you want the leads' own resistance taken out of the reading, press {{ key("REL") }} with the two leads touching,
   as in {{ ref("dmm-tools/relative", "Relative measurement") }}.

### Build it

How a breadboard joins its holes is in {{ ref("practice/building#holes", "How to build a circuit") }}.

1. Push **R1** into the breadboard, with one leg in one row and the other leg in a second row. Call the
   second row B.
2. Push **R2** in with one leg in row B, so that the two resistors share that row. Its other leg goes into a third
   row, C.
3. Connect the battery last. Its red wire goes to the free leg of **R1**, and its black wire to the free leg of
   **R2**, in row C.

### Measure it

1. Check the battery first, as in {{ ref("dmm-first/battery", "Measure a battery") }}. A battery is rarely exactly its
   rated voltage, and the output below moves in proportion to it, so use the reading you take here.
2. Set the multimeter to DC volts, as in {{ ref("dmm-first/battery#check", "Measure a battery") }} and
   {{ ref("dmm-functions/dc-voltage", "DC voltage") }}: the top left reads {{ says("DC") }}, the
   unit is {{ says("V") }}, and the hint reads {{ says("COM+V") }}. If not, move the red lead to the V jack and press {{ key("F1") }}
   until all three are right. The meter chooses its range
   by itself, as in {{ ref("dmm-tools/ranges", "Auto and manual range") }}. Touch the red test lead to row B, the middle
   point, and the black test lead to row C. With the battery at exactly its rated voltage, the
   reading is {{ c.out }}. Yours will be close to that figure, not the same.
3. Worked out from the parts, the current through the two resistors is {{ c.current }}. From the middle point, the
   rest of the circuit looks like one resistor of {{ c.thevenin }}. Do not measure this current: it needs the meter in
   the wire, and the circuit does not need it.

### Measure a millivolt

The same two resistors give a much smaller voltage when the top resistor is much larger. Use the resistor in the
row "for the variations" of the parts list in place of **R1**.

1. Lift both leads from rows B and C. Disconnect the battery: its red wire from the free leg of **R1**, and its black wire from the free leg of **R2**. Then
   select DC volts, as in {{ ref("dmm-first/battery#check", "Measure a battery") }} (the top left reads {{ says("DC") }},
   the unit {{ says("V") }}, the hint {{ says("COM+V") }}), and check that the points you will touch read close to 0 V. See
   {{ ref("practice/building#safe", "Stay safe while you build") }}.
2. Remove **R1**. Select resistance as in step 1 under **Measure the resistors first**, above: the resistor symbol, the unit
   and the hint must read as there. Measure the variations resistor on its own, lift both leads, then push it in where **R1** was.
3. Connect the battery last, as in {{ ref("practice/building#supply", "How to build a circuit") }}: its red wire to the free leg of **R1**,
   and its black wire to the free leg of **R2**.
4. With both leads lifted, select the millivolt function, as in {{ ref("dmm-functions/millivolts", "Millivolts") }}: the top left reads {{ says("DC") }}, the
   unit is {{ says("mV") }}, and the hint reads {{ says("COM+V") }}. Then put the test leads back: the red on row B and the black on row C.
5. The reading should be {{ c.mv_out }}.

The reading may be lower than that. The meter is connected across the lower resistor, and its own input resistance
may pull the reading down. The manufacturer's manual does not give that resistance for the volts functions, so this
section cannot say by how much. If the reading is far below the figure after you have checked the contacts, the meter
is loading the divider. The lower resistor is the one it loads.

### When it goes wrong

- **The reading is the battery's whole voltage, or it has a minus sign.** The red test lead is on the battery's end,
  not on row B, or the leads are the wrong way round. Disconnect the battery first, as in {{ ref("practice/building#safe", "Stay safe while you build") }}, then move the lead:
  the red lead belongs on the middle point.
- **There is no reading, or the reading is wrong.** Disconnect the battery first, as in {{ ref("practice/building#safe", "Stay safe while you build") }}. Then check that the red lead
  is in VΩHz and not in a current jack. A red lead left in a current jack is a low-resistance path across the divider,
  not only a wrong reading. Check the lead, then the fuse: see {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}.
- **A resistor reads differently with the battery on.** The battery is still connected. Disconnect it, check with DC
  volts that the points read close to 0 V, take the resistor out, and measure again. See
  {{ ref("practice/building#safe", "Stay safe while you build") }}.
- **The meter's range keeps changing.** The meter chooses its range by itself. {{ ref("dmm-tools/ranges", "Auto and manual range") }}
  explains when that matters.

::: {.callout .try}
Predict before you measure. Disconnect the battery and lift both leads. Then select DC volts and check that the points you
will touch read close to 0 V.
Put **R1** back on top, and the resistor from the variations row in
place of **R2**, so that the top resistor is the small one. Will the reading on row B rise or fall? Work out the answer
from the two resistors. Then reconnect the battery last. With both leads lifted, set DC volts (the top left reads {{ says("DC") }}, the unit
is {{ says("V") }}, and the hint reads {{ says("COM+V") }}), as in {{ ref("dmm-first/battery#check", "Measure a battery") }}, put the leads on rows B and C, and measure: the answer is far above what the millivolt function
can show.
:::

**Read more.** {{ book("divider") }}.
