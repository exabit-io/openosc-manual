{#! fingerprint: ea9f770a7f539966 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/calibration_rows.cpp; src:include/openosc/ui/settings/calibration_rows.hpp; wiki:Calibration !#}
Reference step sets how far one press of an arrow key changes Reference at tip. It is only for editing
that value; it changes no calibration.

The choices are 1 mV, 10 mV, 100 mV, 1 V and 10 V. The default is 100 mV.

**When to change it.** Choose a small step to fine-tune a reference close to the value you need. Choose a
large step to move quickly from one reference to another, for example from 3.3 V to 5 V.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Reference step") }} and press {{ key("MENU") }}.
   The choices open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the step you want.
4. Press {{ key("MENU") }} to choose it.

To go back, choose 100 mV.
