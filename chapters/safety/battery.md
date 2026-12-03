{#! sources: zoyi:battery charging, storage and replacement (PDF p33-34), safety instructions (PDF p6), specifications (PDF p35); wiki:Settings-Menu (Battery display); wiki:FAQ (CHG); src:include/openosc/power/battery.hpp; src:src/application/power_policy.cpp; src:src/ui/components/battery_indicator.cpp !#}
The instrument runs on a rechargeable lithium battery. Charge it before your first session, look at
the indicator now and then, and read this page before you put the instrument away for months.

{% if board.id == "zt706s" %}
It takes one **18650** lithium battery.
{% endif %}

### Reading the indicator

The battery indicator sits at the right of the top bar. Choose how it is shown with
{{ menu("Settings", "Display", "Battery") }}:

Icon
:   A small battery whose bars show the level. A **+** means charging, **?** that the level is not
    known yet, and a red outline that the battery is low.

Volts or Percent
:   An estimated voltage or charge, in place of the icon. It normally reads {{ says("CHG") }} while charging
    and turns red when the battery is low. Both figures are estimates worked out from the voltage.

### Charge it

1. Plug the USB-C cable into the instrument.
2. Plug the other end into a 5 V USB adapter, or into a USB port of a computer.
3. Watch the indicator: it shows charging.

{% if board.id == "zt706s" %}
The manufacturer also says that the red light in the power key is on while charging, and flashes or
goes out when the battery is full.
{% endif %}

::: {.callout .safety}
While the USB cable is connected for charging, the probe's ground wire must never touch high voltage.
It may damage the instrument or injure you. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### When the battery runs low

Recharge as soon as the indicator shows low: a low battery can make readings less accurate.

If you carry on, the instrument switches itself off. Once the voltage has stayed below about 3.4 V
for a few seconds, it waits about 40 seconds and then shows
{{ says("Low battery: power off in 20 seconds") }}. After those 20 seconds it switches off in the
same orderly way as when you hold the power key, so your settings are saved. Plugging in the charger
stops the countdown at once.

::: {.callout .tip}
The **Battery gain** and **Battery offset** settings change the figure you see, not the point at
which the instrument switches itself off.
:::

### Putting it away

If you will not use it for a long time, such as more than six months:

1. Charge it to between 50 % and 70 %.
2. Store it somewhere cool and dry.
{% if board.id == "zt706s" %}
3. Keep the storage temperature between -20 °C and 60 °C, and the humidity below 80 %.
{% endif %}

::: {.callout .safety}
If the lithium battery shows rust, leaks or swells, remove it at once and dispose of it.
:::

### Replacing the battery

{% if board.id == "zt706s" %}
A lithium battery wears out. If the time it lasts has dropped noticeably, the manufacturer says to
replace it with the same model of 18650 lithium battery. Open the back as for a fuse
({{ ref("safety/current-jacks", "The current jacks") }}), and fit the new one the right way round.

Do not use the instrument with the front or back cover open.
{% else %}
No manufacturer's manual for the {{ board.label }} was available, so the battery type and how to
change it are not given here. Do not use the instrument with the front or back cover open.
{% endif %}

::: {.callout .try}
Change {{ menu("Settings", "Display", "Battery") }} to **Volts** and note the number. Charge for ten
minutes, unplug, and look again. Switch back to **Icon** if you prefer it.
:::
