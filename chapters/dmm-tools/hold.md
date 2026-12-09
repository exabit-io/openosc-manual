{#! sources: src:include/openosc/measurement/dmm/session.hpp; wiki:Multimeter; wiki:Controls; src:include/openosc/measurement/dmm/hold.hpp; src:src/ui/screens/meter_screen.cpp; release:v0.23.9; src:src/measurement/dmm/hold.cpp; src:src/application/instruments/meter_hold.cpp; src:src/ui/editors/meter_hold_properties.cpp; screenshots dmm-hold !#}
{{ key("HOLD") }} freezes the reading on the screen, so you can take the probes away and still read the number. It works
on the multimeter's own screen. Four hold modes decide what the key does: the simple
freeze, and three more. Delayed freezes the first valid reading after its countdown. Stable and Auto wait for the reading to
settle before they freeze it. The simple freeze is the mode the meter
starts in.

**You need:** the {{ board.label }}, the test leads, and anything to measure, such as a battery.

### Manual: the simple freeze

In **Manual** mode, a press of {{ key("HOLD") }} freezes the reading at that moment. The green {{ says("LIVE") }} badge at
the top left turns into a red {{ says("HOLD") }} badge, and the number stops. Press {{ key("HOLD") }} again to go back to
live readings.

While the digits are held, the bar graph, the analog needle and the range freeze with them.

1. Select DC volts, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Then connect the black probe to the thing
   you want to measure first, touch the red probe to it, and read the number.
2. Press {{ key("HOLD") }}. The badge turns red and reads {{ says("HOLD") }}.
3. Lift both probes away. The number stays on the screen.
4. Press {{ key("HOLD") }} again. The badge turns green and the readings are live.

{{ shot("dmm-hold", "HOLD on the multimeter: the red HOLD badge at the top left, and the reading frozen at 12.345 V.") }}

While the reading is held, the trend and the statistics pause as well. A held reading is one value, so nothing new is
added to them.

::: {.callout .tip}
In Manual, {{ key("HOLD") }} is the quickest way to write a value down. Press it, read the number, and press it again to release the value.
:::

### The other three modes

Choose the mode in the meter's menu: press {{ key("MENU") }} briefly, go down to Hold, the {{ row_number("panel/meter/measurement/hold-row") }} row, after {{ says(row_after("panel/meter/measurement/hold-row")) }} (More ↓ at the
foot of a page means more rows below), and then choose {{ menu("Measurement", "Hold", "Mode") }}. The modes are named **Manual**,
**Delayed**, **Stable** and **Auto**. The other rows of the Hold page set how each mode behaves.

**Delayed** starts a countdown when you press {{ key("HOLD") }}. The badge shows {{ says("DELAY") }} with the seconds left,
and when the countdown ends the meter holds the next valid reading. It does not check that the reading is steady. The
countdown is the **Delay** row, from one to sixty seconds; the default is six seconds. Press {{ key("HOLD") }} during the
countdown to cancel it.

**Stable** waits for a steady reading after you press {{ key("HOLD") }}. The badge shows {{ says("WAIT") }} while it looks,
and then {{ says("HOLD") }} once it has held one steady reading. The meter counts a reading as steady when the last few
readings stay inside the **Stable band**, and have spanned the **Stable time**. The stable time runs from 200 milliseconds to
ten seconds; the default is one second. The stable band is in digits: units of the last digit the reading shows. The default is 5.
The **Min readings** row sets how many readings must be in the window, from 2 to 16; the default is 3.

**Auto** works like Stable, but it keeps going. After you press {{ key("HOLD") }}, the meter holds every new steady reading
in turn. The badge shows {{ says("A-WAIT") }} while it looks for a steady reading, and {{ says("A-HOLD") }} while it holds one.
A held reading stays on the screen until the value moves away from it by more than the **Rearm threshold**, which is in
digits; the default is 20. For voltage, current and capacitance, a reading inside the **Zero threshold** (default 50 digits) counts as the probes
being disconnected. Auto then takes no new reading: the held value stays on the screen, and the search starts again when the reading comes back.

While Auto holds a reading, the bar graph, the analog needle and the range keep following the live measurement, so you
still see the reading move when you move the probes. Manual HOLD, or the meter's own HOLD, freezes them with the
digits.

::: {.callout .jargon}
**Digits** here means units of the last digit the screen shows. On a reading of 12.345 V the last digit is thousandths of a
volt, so a band of 5 digits is 0.005 V. The same band is a wider change on a reading that shows fewer digits.
:::

### What the badge means

| Badge | Meaning |
| --- | --- |
| {{ says("LIVE") }} | The meter is reading live. |
| {{ says("HOLD") }} | A reading is held. |
| {{ says("DELAY") }} with a number | Delayed is counting down, in seconds. When the countdown ends, the meter holds the first valid reading. |
| {{ says("WAIT") }} | Stable is waiting for a steady reading. |
| {{ says("A-WAIT") }} | Auto is looking for a steady reading. |
| {{ says("A-HOLD") }} | Auto is holding a steady reading. |

### What can go wrong

- **Pressing {{ key("HOLD") }} does nothing.** The meter has no valid reading yet. Wait until a number appears, then press
  {{ key("HOLD") }} again. The screen says {{ says("HOLD needs a valid reading") }} when that is the cause.
- **The held value is not the one you wanted.** In Manual, {{ key("HOLD") }} takes the reading at the moment you press it. In Delayed,
  it takes the first reading after the countdown. Check the mode.
- **Stable or Auto never holds.** The readings are not steady inside the band. Make the stable band wider, or steady the
  probes.
- **The overload badge while holding.** An overload is not a reading, so the windows of the stable modes start again.

::: {.callout .try}
Set the mode to Delayed in the panel, and press {{ key("HOLD") }} on a battery. Watch the badge count down, then read the
number it holds. Press {{ key("HOLD") }} again to release it. Repeat with Manual and compare how the two behave.
:::

For what the statistics and the trend do in each mode, see {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}:
Manual HOLD pauses them, and the other three modes keep counting the live readings.
For the keys in general, see {{ ref("tour/keys", "The keys") }}.
