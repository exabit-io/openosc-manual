{#! fingerprint: ba72f698da9698e4 !#}
{#! sources: src:src/application/instruments/meter_keys.cpp; src:src/ui/settings/catalog.cpp; src:include/openosc/settings/instrument_preferences.hpp; wiki:Settings-Menu; wiki:Multimeter !#}
DMM function keys opens the Function keys page of the multimeter's menu. The page holds {{ says("Remember function") }},
{{ says("F2 priority") }}, and the F4 switches for temperature and the 4-20 mA loop. The keys themselves are taught in
{{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}.

**Remember function.** Each of the multimeter's F1 to F4 keys opens a group of functions. With {{ says("Remember function") }}
On, the multimeter returns to the function you last used in a group when you come back to that group. Without it,
returning to a group brings you back to that group's first function. The remembered functions last only until the
instrument is switched off. The choices are {{ says("Off") }} (the default) and {{ says("On") }}.

**When to change it.** Turn it on when you switch between groups and want each group to return to where you left it.
For example, with both leads lifted, press F2 until the diode function shows, then F1 for voltage; pressing F2 again then
returns to the diode function, not to that group's first function.

**F2 priority.** The function that F2 starts on when it is pressed from another key's group. Its choices are Default,
then Resistance, Continuity, Diode and Capacitance.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Keys & tips", "DMM function keys") }} (DMM function keys is on the {{ row_page("settings/keys-and-tips") }} page of Keys & tips) and press {{ key("MENU") }}. The multimeter's Function keys page opens.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach {{ says("Remember function") }}, then press {{ key("MENU") }}. The row flips to the other choice at once.

To go back, press {{ key("MENU") }} on the row again.
