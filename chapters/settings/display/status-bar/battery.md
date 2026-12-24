{#! fingerprint: d07c2654c55cf2f4 !#}
{#! sources: src:src/ui/components/battery_indicator.cpp; src:include/openosc/power/battery.hpp; src:include/openosc/settings/preferences.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Battery chooses how the battery level is shown in the top bar: as bars in an icon, as an estimated voltage,
or as an estimated percentage of charge.

**When to change it.** Choose Volts or Percent when you want a number. Keep Icon for a quick look at how
much charge is left.

The choices are {{ says("Icon") }} (the default), {{ says("Volts") }} and {{ says("Percent") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Status bar", "Battery") }} and press {{ key("MENU") }}. The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

**What the choices show.**

- {{ says("Icon") }}: bars inside a battery symbol. While the instrument charges, the symbol shows a
  plus sign and the bars stay empty.
- {{ says("Volts") }}: the estimated battery voltage, with two decimal places.
- {{ says("Percent") }}: the estimated charge. It reads 100 % from an estimated 4.12 V.

While the instrument charges from a power supply, Volts shows CHG instead of the number until the charger reports the battery full. Percent shows CHG until its estimate reaches 100 %, and then shows 100 %.

The estimate is only an estimate. To match it to a reference voltage, use
{{ menu("Device", "Power", "Battery correction", "Battery gain") }} and {{ menu("Device", "Power", "Battery correction", "Battery offset") }}, on the {{ row_page("settings/device/power/battery-correction/battery-gain") }} and {{ row_page("settings/device/power/battery-correction/battery-offset") }} pages of the Power list.

{{ ref("settings/display/status-bar/battery-color", "Battery color") }} is a row of its own on the same page. It sets the colour of the number only; the icon and the low warning keep their colours.

To go back, choose Icon.
