{#! sources: docs/DMM_CURRENT_CLAMP.md; src:include/openosc/measurement/dmm/current_clamp.hpp; src:include/openosc/measurement/dmm/terminals.hpp; src:src/measurement/dmm/session.cpp; src:src/application/instruments/meter_keys.cpp; src:src/application/data_actions.cpp; src:src/ui/screens/meter_screen.cpp; src:src/scpi/meter.cpp; screenshots dmm-current-clamp !#}
{#! open: Neither the author of the firmware nor we have tried the current clamp setting with a clamp. It is described from the firmware's source and documentation; the picture is drawn by the firmware's screen test, with no clamp connected. !#}
A **current clamp** is a tool whose jaws close around a wire and sense the current in it, without touching the metal.
This section is about a clamp with a **voltage output**: it gives a voltage in step with the current, on two plugs.
You tell the multimeter how many millivolts stand for one ampere, and the screen shows amperes. Neither the author of
the firmware nor we have tried it with a clamp.

Use a clamp when you do not want to cut the circuit to put the meter in it, as
{{ ref("dmm-functions/current", "Current") }} does, or when the current is more than the **10A** jack is made to carry.

**You need:** the {{ board.label }}, a current clamp with a voltage output, its own instructions, and a low-voltage
circuit with one wire you can get the jaws around.

::: {.callout .safety}
- Clamp only an **insulated** wire, and leave it insulated. Never strip or split a cable to get at one conductor, above
  all a cable that carries mains. This manual teaches no mains measurement: see
  {{ ref("safety/mains", "Mains electricity") }}.
- The clamp's own limits for current and voltage decide what you may clamp it on. Read them on the clamp and in its
  instructions. The meter's range on the screen says nothing about them.
:::

::: {.callout .safety}
**The scale stays after you switch off.** Until you set {{ says("Current clamp") }} back to {{ says("Off") }}, every
voltage you measure shows as a current. With 100 mV/A, a 5 V supply reads 50 A, and a high voltage no longer looks like
one.
:::

### Set it up and measure

1. Lift the test leads off whatever they touch, then unplug them from the meter. With the clamp's jaws around nothing,
   plug its black plug into **COM** and its red plug into the jack marked **VΩHz** (the screen calls it **V**).
2. Switch the instrument on. If the screen shows a grid with waveforms, press {{ key("MODE") }} once.
3. Press {{ key("MENU") }} briefly, move down to {{ says("Current clamp") }} with {{ key("↓") }} and press
   {{ key("MENU") }}.
4. Choose the scale printed on the clamp and press {{ key("MENU") }}. Press {{ key("F4") }} to close the list.
   The choices are {{ choices("panel/meter/measurement/meter-current-clamp") }}.
5. Press {{ key("F1") }} until the top left reads {{ says("DC") }} or {{ says("AC") }}, to match the current. Not every
   clamp measures DC: its instructions say. Then check the words beside it: the scale and the jacks, such as
   {{ says("100 mV/A") }} {{ says("COM+V") }}. The unit is A, mA or kA (1 kA is 1000 A). That unit alone is not
   enough: the meter's own current functions show {{ says("DC") }} and A too, but with another jack and no scale.
6. For DC, with the clamp switched on and nothing in the jaws, take out its small offset: use the clamp's own zero
   control, or press {{ key("REL") }} ({{ ref("dmm-tools/relative", "Relative measurement") }}).
7. Switch the circuit off. Close the jaws fully around **one** insulated wire. Then switch the circuit on.
8. Read the number. A minus sign on DC means the current runs the other way through the jaws.
9. Switch the circuit off and take the clamp off the wire.
10. Set {{ says("Current clamp") }} to {{ says("Off") }}, as in steps 3 and 4, and check that the unit is V (or mV)
    again. Then unplug the clamp.

{{ shot("dmm-current-clamp", "DC with a scale of 100 mV/A: the scale stands before the jacks and the reading is in amperes. No clamp was connected for this picture.") }}

::: {.callout .why}
**Why one wire?** In a two-wire cable the current goes out on one wire and comes back on the other. Around both, the
two cancel and the clamp shows about nothing, although current flows.
:::

A small signal shows more digits on millivolts: after step 5, press {{ key("F4") }} until the top left again reads
{{ says("DC") }} or {{ says("AC") }}, as you need. The unit is still A or mA, but the {{ key("F4") }} card at the bottom
is now the highlighted one. The red plug stays in the **V** jack. If the screen shows {{ says("OL") }}, the signal is
too big for millivolts: go back with {{ key("F1") }}.

| Setting | 1 mV from the clamp means | 1 V means |
|:--|--:|--:|
| 100 mV/A | 10 mA | 10 A |
| 10 mV/A | 100 mA | 100 A |
| 1 mV/A | 1 A | 1000 A |

So 0.250 V from a 100 mV/A clamp reads 2.50 A. If your clamp has another scale, leave the row
{{ says("Off") }} and work it out from the volts.

### What changes while a scale is set

The setting acts on DC and AC volts and millivolts. The other functions are as before.

- The unit is A, mA or kA. The meter's digits are the same, and only the decimal point moves.
- The range, bar graph, dial, {{ says("MIN") }}, {{ says("MAX") }}, {{ says("AVG") }}, {{ key("REL") }},
  {{ key("HOLD") }} and the trend chart are all in amperes. Changing the scale restarts hold, relative, the statistics
  and the chart.
- The dBm figure of AC volts is not shown.
- The {{ ref("dmm-tools/voltage-warning", "voltage warning") }} still compares the **volts** at the jacks with its
  limits.
- A {{ ref("dmm-tools/qc-check", "QC check") }} takes its limits in amperes. You still hold {{ key("F1") }}, or
  {{ key("F4") }} for millivolts.
- {{ ref("dmm-tools/logging", "Logging") }} and the {{ ref("recorder/record", "Recorder") }} store amperes. If you
  change between volts and amperes during a session, the later rows are marked {{ says("other_function") }}.
- Readings read from a computer are in amperes too
  ({{ ref("computer/remote-meter-generator", "Remote commands: the multimeter and the generator") }}).
{% if board.id == "zt703s" %}
- The serial output of the ZT-703S keeps sending the volts.
{% endif %}

### What can go wrong {.checks}

- **No scale stands beside the jacks.** The row reads {{ says("Off") }}, or the meter is on another function, such as
  its own amperes. Set the scale and press {{ key("F1") }}.
- **A reading near zero with current flowing.** Both wires are in the jaws, the jaws are not closed, the clamp is
  switched off or its battery is flat, or DC is selected for an AC current, or the other way round.
- **The number is ten times too big or too small.** The scale chosen is not the one on the clamp, or the clamp has a
  switch of its own that is set to another scale.
- **A DC reading with nothing in the jaws.** That is the offset: repeat step 6.
- **Amperes where you expected volts.** The scale is still set, from today or an earlier day. Set it to
  {{ says("Off") }}.
