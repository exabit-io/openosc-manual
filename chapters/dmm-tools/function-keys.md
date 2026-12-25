{#! sources: src:src/application/instruments/meter_keys.cpp; src:include/openosc/settings/instrument_preferences.hpp; src:src/ui/editors/meter_properties.cpp; src:src/application/settings_actions.cpp; docs/DMM_CURRENT_LOOP.md; wiki:Settings-Menu; wiki:Multimeter; notes-0.23.27 (F2 priority) !#}
The multimeter has four function keys under the screen, {{ key("F1") }} to {{ key("F4") }}. Each one opens a group of
related functions, and pressing the same key again steps through that group. {{ key("F4") }} has two groups: milliamps
while a current function shows, and millivolts otherwise. Holding the key of the function on the screen for a second is something
else: it starts or ends a {{ ref("dmm-tools/qc-check", "pass/fail check") }}. While a check runs, a first tap of any of
the four only ends it.
The Function keys page of the Measurement
list changes how the keys choose a function. Its rows are below. The same page opens from
{{ menu("Settings", "Keys & tips", "DMM function keys") }}.

**You need:** the {{ board.label }}, with the multimeter screen showing.

1. Press {{ key("MENU") }} briefly to open the Measurement list.
2. Go down the list, past {{ says("More ↓") }} at the foot of a page, to {{ menu("Measurement", "Function keys") }}, and press {{ key("MENU") }} to open it.

{{ shot("dmm-measurement-1", "The first page of the Measurement list: Range, Hold, Relative and Display. Function keys is further down the list, past More at the foot.") }}

{{ shot("dmm-function-keys-1", "The FUNCTION KEYS page with Remember function off, F2 priority Default, and F4 Temperature and F4 4-20 mA both on.") }}

### Remember function

**The choices.** {{ choices("panel/meter/measurement/meter-remember-function") }}.

With Remember function on, a group key returns to the function you last used in that group. Without it, a group key
starts on that group's first function. For example, with both leads lifted, press {{ key("F2") }} until the diode function
shows, then {{ key("F1") }} for voltage. Pressing {{ key("F2") }} again then returns to the diode function, not to that
group's first function. The remembered functions last only until the instrument is switched off.

### F2 priority

**The choices.** {{ choices("panel/meter/measurement/meter-f2-priority") }}.

Choose a function here, and pressing {{ key("F2") }} from another group starts on it, even with Remember function
on. Once inside the resistance group, {{ key("F2") }} steps through that group as usual. Choose Default to leave F2
as it was.

### F4 Temperature

**The choices.** {{ choices("panel/meter/measurement/meter-f4-temperature") }}.

With this on, a third press of {{ key("F4") }} in its millivolt group reaches the thermocouple temperature, after DC and AC
millivolts. The Temperature page appears in the Measurement list only while this is on. The thermocouple itself is
described in {{ ref("dmm-functions/temperature", "Temperature") }}.

### F4 4-20 mA

**The choices.** {{ choices("panel/meter/measurement/meter-f4-loop") }}.

With this on, {{ key("F4") }} in its milliamp group cycles through mA DC, mA AC and the 4-20 mA loop. The 4-20 mA loop
row appears in the Measurement list only while this is on. The loop is described in
{{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}.

::: {.callout .tip}
Turn a row off when you do not need it. The F4 cycle then has fewer stops, and the Measurement list is shorter.
:::

### What can go wrong

- **F4 does not reach temperature or the loop.** Check the F4 Temperature and F4 4-20 mA rows: each stop of the F4 cycle
  appears only while its row is on.
- **A group key starts on the wrong function.** Check Remember function and F2 priority. With F2 priority set, the
  chosen function wins over the remembered one.

::: {.callout .try}
Turn on Remember function. Press {{ key("F2") }} until the diode function shows, then {{ key("F1") }} for voltage, then
{{ key("F2") }} again. The meter should return to the diode function you left.
:::
