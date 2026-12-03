{#! fingerprint: 41fdfb0926e92e80 !#}
{#! sources: src:src/ui/settings/properties.cpp; src:include/openosc/acquisition/record_depths.hpp; src:src/ui/scope/format.cpp; src:src/application/settings_actions.cpp; wiki:Settings-Menu !#}
Record memory sets how many points one oscilloscope record can hold. It is one budget, shared by the
channels that are on.

**When to change it.** Choose a larger budget to keep a longer record of the signal. The smallest
budget is the default.

The choices are 64K, 128K, 256K and 512K total points. The row reads, for example, `64K total points`.
The K stands for 1024 points. Each channel gets its share of the total:

- with one channel on, that channel gets the whole budget;
- with both channels on, each channel gets half.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Performance", "Record memory") }} and press {{ key("MENU") }}.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the budget you want.
4. Press {{ key("MENU") }} to choose it.

Changing the budget starts the capture again, so the record on screen is replaced by a new one.

To go back, choose 64K again.

**What can go wrong.** If a data transfer is still running, the change is refused and the screen says
{{ says("Finish data transfer first") }}. Wait for the transfer to end, then try again.
