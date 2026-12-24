{#! sources: wiki:Oscilloscope; wiki:Settings-Menu; src:src/ui/scope/cursor_control.cpp; src:src/ui/scope/cursor_drawing.cpp; src:src/application/instruments/scope_keys.cpp; src:include/openosc/ui/editors/scope_actions.hpp; release:v0.23.17; locales/en.json !#}
**Cursors** are two rulers you slide over the picture. The oscilloscope tells you the distance
between them. Use them to measure exactly the part you care about: one pulse, the delay between two
edges, the height of one step. Automatic {{ ref("scope-measure/readouts", "readouts") }} cannot know
which part that is.

**Time cursors** are two upright lines, {{ says("A") }} and {{ says("B") }}. **Voltage cursors** are
two level lines, {{ says("a") }} and {{ says("b") }}.

Both pairs of cursors share one colour. Its lines, their letters and their readouts are drawn in the colour of the
{{ says("Cursors") }} element, which you set in {{ menu("Analyze", "Display", "Colors") }}.

### Measure with time cursors

1. Get the signal on screen. {{ key("HOLD") }} keeps it still while you measure.
2. Hold {{ key("F4") }}. The {{ says("Cursor settings") }} page opens. (This is what holding
   {{ key("F4") }} does unless you changed it in {{ menu("Settings", "Keys & tips", "Scope shortcuts", "F4 hold") }}.)
3. Choose {{ says("Channel") }}, then switch {{ says("Time cursors") }} on with {{ key("MENU") }}.
4. Press {{ key("F4") }} to go back. The {{ says("Cursor") }} card opens on {{ says("Time A") }}.
5. Press {{ key("←") }} or {{ key("→") }} to move line A to the start of what you measure. A short
   press moves it a little, holding moves it faster.
6. Press {{ key("F4") }} to select line B, and move it to the end. {{ says("F4 pairs A/B") }}, on the same page, is off by default. When it is on, one press of {{ key("F4") }} selects A or B on both kinds of cursor at once; it works only with both time and voltage cursors on.
7. Read the bottom left of the grid: {{ says("dT") }} is the time between the lines, and
   {{ says("1/dT") }} is one divided by it. If the lines are exactly one repeat apart,
   {{ says("1/dT") }} is the frequency.

### Measure a height

Switch {{ says("Voltage cursors") }} on in the same place. Press {{ key("F4") }} until the card says
{{ says("Level a") }}, move that line with {{ key("↑") }} and {{ key("↓") }}, then do the same for
{{ says("Level b") }}. {{ says("dV") }} at the bottom left is the voltage between them. The
voltage is read on the channel you chose in step 3, so choose the channel your signal is on.

::: {.callout .tip}
Each tap of {{ key("F4") }} on the {{ says("Cursor") }} card steps to the next line that is on. The
{{ says("Cursor") }} card is the F4 card at the bottom of the screen.
:::

### Turn them off

With the {{ says("Cursor") }} card showing, press {{ key("MENU") }}. It opens {{ says("ANALYZE") }}
at {{ says("Cursors") }}; choose {{ says("Off") }}. The same row offers {{ says("Time") }},
{{ says("Level") }} and {{ says("Time+Level") }}.

### What can go wrong

- **No cursors in X-Y, the Waterfall or the eye diagram.** The message says {{ says("Cursors need a Y-T or FFT view") }}.
- **The numbers look wrong by a factor of ten.** The probe ratio does not match the switch on the
  probe. See {{ ref("scope-first/probe", "The probe") }}.
- **On a spectrum view** the lines are called frequency and level cursors, and read
  {{ says("dF") }} and {{ says("dL") }}. The spectrum picture in
  {{ ref("scope-measure/math-fft", "MATH and FFT") }} shows two level cursors.

::: {.callout .try}
Put the two time cursors on two neighbouring rising edges of the test signal and read
{{ says("1/dT") }}. Compare it with the {{ says("f") }} readout.
:::
