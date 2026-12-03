{#! fingerprint: e037c9245245cc8a !#}
{#! sources: wiki:USB-and-Remote-Mode; wiki:Settings-Menu; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:include/openosc/usb/clock_policy.hpp; src:locales/en.json !#}
Whether the USB port carries data to a computer. The choices are:

- {{ says("Disabled") }}: the USB data controller is off. The cable still supplies power and ground.
- {{ says("Enabled (200 MHz only)") }}, the default: USB data works while the instrument runs at 200 MHz.
- {{ says("Auto (200 MHz only)") }}: the controller turns on when a computer is connected. If no computer appears
  within five seconds, it turns off again and tries later.

"200 MHz only" means the 200/100 run mode, the one run mode that carries USB data. The run modes are described in
{{ ref("scope-controls/performance", "Performance profiles") }}. If the run profile is not 200 MHz, the row shows
the choice and the reason, such as {{ says("Enabled, off at 280 MHz") }}.

**When to change it.** Choose {{ says("Enabled (200 MHz only)") }} if a computer cannot see the instrument when the
row is on {{ says("Auto (200 MHz only)") }}. Choose {{ says("Disabled") }} to keep the data controller off altogether.

How the connection is used is taught in {{ ref("computer/usb-modes", "USB modes") }}.
