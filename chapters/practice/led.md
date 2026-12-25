{#! sources: circuits/circuits.yml (led); tools/circuits.py (led_facts); datasheet:Vishay Semiconductors, TLHG540 series, High Efficiency LED, document 83012, Rev. 2.6, 09-Sep-2022 (p2: absolute maximum reverse voltage; ds-tlhg540 vr_max; the kit's LED names no maker); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this amendment opened neither book; nothing is copied); this manual: safety/limits, safety/current-jacks, dmm-first/which-jack, dmm-first/battery, dmm-functions/current, dmm-functions/dc-voltage, dmm-functions/continuity-diode, dmm-tools/hold !#}
{% set c = circuits["led"].facts %}
{% set d = ex("ds-tlhg540") %}
{% set oh = ex("ohm-loop") %}
A light-emitting diode lights when current passes through it in one direction only, and it needs a resistor in
series to limit that current. This circuit measures the current itself. The multimeter goes into the loop, where
it is part of the wire, so the current passes through it.

**What it teaches.** That current is measured in series, by putting the meter into the wire; why a diode needs a
resistor in series; and how the current in a loop follows from the battery's voltage and the resistor.

{{ circuit("led", "An LED and its resistor, in one loop with the battery. The gap in the loop is where the multimeter goes, so that the current passes through it.") }}

### What you need

{{ bom("led") }}

You also need the multimeter and its two test leads, and two clip leads from {{ ref("bench/kit", "What to buy") }}. {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} shows how the tips are held. The LED has a flat side on its rim. The flat side is the
cathode, which goes toward the battery's negative side. A shorter leg on that side marks it too; {{ ref("semiconductors/led", "The light-emitting diode") }} draws the flat side and the two leads.

### Build it

How a breadboard joins its holes is in {{ ref("bench/breadboard", "The breadboard") }}.

1. Push **R1** into the breadboard, with one leg in row A and the other in row B.
2. Push the LED in with its anode, the leg away from the flat side, in row C. Its cathode, on the flat side, goes into
   row D. If in doubt, test the LED alone with the diode test, as in
   {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}. Before you select the diode test, the battery
   must be disconnected and the points checked with DC volts, as in {{ ref("bench/safe", "Stay safe while you build") }}.
3. Leave rows B and C apart for now. With that gap open, no current flows and the LED stays dark.
4. Connect the battery last. Its red wire goes to row A, the free leg of **R1**, and its black wire to row D, the
   cathode of **D1**.

::: {.callout .safety}
A reversed LED can be damaged: the battery's {{ oh.volts }} is above the reverse limit of {{ d.vr_max }}, {{ d.vr_max_condition }} ({{ d.document }}, page {{ d.vr_max_page }}), one maker's figure: the kit's LED names no maker, and another's may differ. Check the LED's direction before you connect the battery; a reversed LED does not light.
:::

### Measure the current

The current is measured in series, so the circuit has to be opened where the meter goes. Read
{{ ref("safety/current-jacks", "Measuring current, step by step") }} before you start.

1. Disconnect the battery: its red wire from row A. Then select DC volts and check that rows B and C read close to 0 V, as
   in {{ ref("bench/safe", "Stay safe while you build") }}.
2. Plug the black lead into COM and the red lead into the mA jack, as in
   {{ ref("dmm-first/which-jack", "Which jack, which function") }}. Press {{ key("F3") }} for current, then
   {{ key("F4") }} for the mA jack, as in {{ ref("dmm-functions/current", "Current") }}. The top left shows
   {{ says("DC") }}, the unit is {{ says("mA") }}, and the hint reads {{ says("COM+mA") }}. Before you choose the jack, work out the current the loop would carry at the battery's nominal {{ oh.volts }}, if the LED were shorted and only the resistor limited it: about {{ oh.current }}. The LED's expected current is {{ c.current }}. The mA jack's marking is {{ board.markings.ma_jack }}, so the mA jack is the right one. What each jack takes is in {{ ref("safety/limits", "What the inputs can take") }}.
3. Clip the black lead on row C, then the red lead on row B. Together they close the gap, and the current
   now runs through the meter.
4. Reconnect the battery's red wire to row A. The LED lights, and the reading shows the current.
5. The current should be {{ c.current }}. If the reading keeps changing, press {{ key("HOLD") }} to freeze it, as in
   {{ ref("dmm-tools/hold", "The four HOLD modes") }}.
6. Disconnect the battery again, take the test leads out of the gap, and move the red lead back to the VΩHz jack, as in
   {{ ref("safety/current-jacks", "Measuring current, step by step") }}. Do this every time.

### What the numbers mean

The current is the battery's voltage, less the LED's forward drop, divided by the resistance of R1. The parts give:

| What | Worked out from the parts |
| --- | --- |
| Current through the LED and the resistor | {{ c.current }} |
| Voltage across the LED, its forward drop | {{ c.forward }} |

The forward drop is a typical figure for this kind of LED, not a measured one. It depends on the LED and on the
current through it. A lower drop gives a higher current, so your reading will differ from the figure above.

To measure the drop, first close the gap with a jumper wire between rows B and C, so that the loop is whole again.
Then reconnect the battery's red wire to row A, with the red lead in VΩHz. The LED lights. With both leads lifted, set DC volts as in
{{ ref("dmm-first/battery#check", "Measure a battery") }} (the top left reads {{ says("DC") }}, the unit is {{ says("V") }}, the hint reads
{{ says("COM+V") }}), and touch the black test lead to row D, the cathode, then the red test lead to row C, the anode. The reading is the LED's
forward drop. Compare it with {{ c.forward }} in the table below: at this current it should be close to that figure. A reading far from that figure points to an LED of another kind. Lift both leads, then disconnect the battery and take the jumper wire out. The diode test puts its own voltage on the points it touches. On a circuit with its battery connected, that is a second
voltage added to the battery's, so take the battery off before you test anything with it ({{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}). Use it on the LED alone, with the battery disconnected and checked as in
{{ ref("bench/safe", "Stay safe while you build") }}. For the test, see
{{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}.

### When it goes wrong

- **The LED stays dark.** Disconnect the battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}. Check the LED's direction: the flat side goes to
  row D, toward the battery's negative side. Check the gap too: the test leads must touch rows B and C. Then connect the
  battery last.
- **The reading is zero, or the screen shows no current.** Disconnect the battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then check that
  the gap is closed and the red lead is in the right jack. The hint at the top of the screen names the jacks in use, as in {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
- **The current jack stops giving a reading.** Disconnect the battery first, as in {{ ref("bench/safe", "Stay safe while you build") }}. Its fuse may have blown: read
  {{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}.
- **The battery is shorted through the meter.** A red lead in the mA jack across the battery is a short through the
  fuse. Take the battery off first, then move the red lead back to the VΩHz jack.
- **The current is much larger than you expect.** The resistor is missing. Without it nothing limits the current,
  and the fuse is at risk. Disconnect the battery, check with DC volts that the points you will touch read close to 0 V,
  put **R1** back, and connect the battery last. See {{ ref("bench/safe", "Stay safe while you build") }}.

::: {.callout .try}
Disconnect the battery. With both leads lifted, select DC volts (the top left reads {{ says("DC") }}, the unit {{ says("V") }}, the hint {{ says("COM+V") }}) and check the points you will touch, as in {{ ref("bench/safe", "Stay safe while you build") }}. Then replace **R1** with a larger resistor from the resistor pack in the shopping list, and leave the battery off. A
smaller one would let more current through the LED. Before you measure, work out the new current: the battery's voltage less the LED's forward
drop, divided by the new resistance. Then go through all six steps of "Measure the current" above: step 4 connects the battery, and step 6 takes it
off again and puts the red lead back in the VΩHz jack.
:::

**Read more.** {{ book("led") }}.
