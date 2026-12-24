{#! sources: wiki:Multimeter; wiki:Controls; src:src/application/instruments/meter_keys.cpp; src:src/ui/editors/meter_properties.cpp; src:src/ui/screens/meter_screen.cpp; src:docs/DMM_SESSION_LOGGING.md !#}
**Relative** measurement is a tare button for the meter. You take a reading, press {{ key("REL") }}, and that reading
becomes the reference. From then on the screen shows the difference between the live reading and the reference, so it
reads zero at the moment you pressed the key. Press {{ key("REL") }} again and the reference is cleared, and the meter
shows the plain reading again.

**You need:** the {{ board.label }}, the test leads, and something to measure, such as a resistor from a kit.

### When you would use it

Use {{ key("REL") }} when a small amount is in the way of the number you want. The three common cases are:

- **Lead resistance.** Every lead and probe adds a little resistance. On resistance, as in
  {{ ref("dmm-functions/resistance", "How to measure") }}, touch the probe tips together, press {{ key("REL") }}, and the leads' own
  resistance is taken away from every reading after that.
- **Comparing parts.** Set the reference on one part, then measure another part. The screen shows how much the second
  one differs from the first.
- **Drift.** Set the reference when a value is steady, then watch the difference as time passes. A slow change shows
  clearly, even when the total is large.

### How to use it

1. Select the function you want, and check its three things before the probes touch anything: for voltage, as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}; for resistance, as in {{ ref("dmm-functions/resistance", "How to measure") }}.
   Then connect the black probe to the thing that will be the reference first, touch the red probe to it, and wait until the reading
   is steady.
2. Press {{ key("REL") }}. The reading now shows zero, because the value on the screen is measured from the reference.
3. Lift both probes, then move them to the next thing you want to compare, connecting the black probe first. The screen shows the difference from the reference, with a
   sign: a minus sign means the new value is lower.
4. Give {{ key("REL") }} a short press again to clear the reference. The reading returns to the plain value. Hold the key
   for longer and the instrument switches off instead, so keep the press short.

While the reference is set, the status word at the top ends with {{ says("REL") }}, for example {{ says("LIVE") }} followed by {{ says("REL") }}.
The reference's own value is shown on the screen as well, so you can see what the reading is measured from.

### What {{ key("REL") }} does not change

{{ key("REL") }} changes what the screen shows. It does not change the live readings that the meter records. The session log, which
records a run of readings on the instrument, keeps the live readings without the offset from {{ key("REL") }}, as
{{ ref("dmm-tools/logging", "Logging to a file") }} explains.

While {{ says("REC") }} shows on the screen, a tap of {{ key("REL") }}/POWER does not change the reference. It stops the
recordings and saves their files instead, so the reference stays as it was. Outside a recording, the tap toggles REL as above.

Setting a reference restarts the statistics, so the MIN, MAX and AVG values begin again from the new reference. The
statistics are described in {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}.

### What can go wrong

- **The screen says {{ says("REL needs a valid current reading") }}.** The meter has no valid reading to use as the
  reference, so it refuses. Wait for a number on the screen, then press {{ key("REL") }} again.
- **The difference moves when you expect it to stay still.** The reference was taken on a reading that was still
  changing. Clear the reference with {{ key("REL") }}, wait for the reading to settle, and set the reference again.
- **The number is negative.** The new value is lower than the reference. That is the meaning of the minus sign, not a
  fault.
- **The reference disappears.** Changing the function clears it. Set the reference again after you change the function.

::: {.callout .try}
On resistance, as in {{ ref("dmm-functions/resistance", "How to measure") }}, touch the probe tips together and press {{ key("REL") }}. The screen should show zero. Then hold a
resistor between the probes and read the difference. Press {{ key("REL") }} again to clear it, and note what the
plain reading is when the leads are apart.
:::

For the lead resistance in the resistance function, see {{ ref("dmm-functions/resistance", "Resistance") }}.
