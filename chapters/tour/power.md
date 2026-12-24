{#! sources: zoyi:Panel Function Keys (ZT-706S and ZT-703S manuals, PDF p. 11); zoyi:Battery Charging (PDF p. 33); wiki:Controls; wiki:Settings-Menu; wiki:Troubleshooting; src:include/openosc/input/gestures.hpp; src:include/openosc/settings/preferences.hpp; src:src/application/power_policy.cpp; src:src/application/instruments/meter_keys.cpp; src:locales/en.json !#}
The red {{ key("POWER") }} key is also {{ ref("dmm-tools/relative", "REL") }}. A short press is {{ key("REL") }}.
While the multimeter writes a logging file or a session, a short press stops it and finishes its files. Holding the key is
how you switch the {{ board.label }} on and off. Switching off is the moment the instrument saves its settings, so it
matters how you do it.

### Switching on

1. Hold {{ key("POWER") }} for two seconds. The manufacturer's manual gives this time for switching on and off,
   on both models.

Keys held down while the instrument starts must be let go first. See
{{ ref("tour/keys", "The keys") }}.

### Switching off

1. Press and hold {{ key("POWER") }}.
2. After half a second, the screen shows {{ says("Hold to power off") }} with a bar. The bar fills
   while you keep holding.
3. Keep holding until the bar is full. The instrument switches off and saves its settings.

The time to hold is set in
{{ ref("settings/device/power/power-off-hold", "Power-off hold") }}: 1 s, 1.5 s or 2 s. The
default is 2 s.

Let go before the bar is full, and the instrument stays on. Let go before half a second has passed and
you have made a short press, which is {{ key("REL") }}, not a power-off.

### What is saved when you switch off

The settings are saved when you switch the instrument off, when you restart it and when you enter
{{ ref("install/recovery", "Recovery") }}. The theme is saved at the same times. The status line shows
{{ says("Saved at power-off") }} while changes wait to be saved.

A battery pull, a crash or a reset loses every change made since the last save. So switch off with the
key before you remove the battery, or before you reset the instrument.

### Switching off on its own

Settings can switch the instrument off after a period with no use. The row is
{{ ref("settings/device/power/auto-power-off", "Auto power off") }}. Its choices are Off, or 15, 30 or
60 minutes of inactivity. Off is the default. An active USB host, an active generator output, a Recorder recording
or a multimeter log keeps the instrument on.

When the battery runs low, the instrument warns you with {{ says("Low battery: power off in 20 seconds") }}
and then switches itself off. The battery chapter explains what to do:
{{ ref("safety/battery", "Battery and charging") }}.

### Restarting

{{ ref("settings/device/performance/restart-device", "Restart device") }} in Settings restarts the
instrument without switching it off. It asks you to confirm first. Like switching off, a restart saves
the settings.

::: {.callout .try}
Press {{ key("POWER") }} quickly, for less than half a second, and let go. The instrument stays on. On
the multimeter, relative measurement ({{ key("REL") }}) turns on or off. On the oscilloscope, the
measurements page changes. On the multimeter, press it again to turn {{ key("REL") }} off. On the oscilloscope, press
until you are back at the page you started on.
:::
