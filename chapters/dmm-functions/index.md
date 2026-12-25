{#! sources: wiki:Multimeter; src:src/application/instruments/meter_keys.cpp; src:src/measurement/dmm/function.cpp; zoyi:measurement !#}
The multimeter measures several kinds of quantity. The four keys under the screen, {{ key("F1") }} to
{{ key("F4") }}, each open a group of related functions: voltage, resistance and the small checks that go with
it, current, and millivolts with temperature. Each further press of the same key moves to the next function in
its group. On a current function, {{ key("F4") }} selects milliamps instead of millivolts. Keep each press short, because holding the key of the function on the screen for a second starts a {{ ref("dmm-tools/qc-check", "pass/fail check") }} instead. The top left of the screen shows the function in use, and the bottom row shows which group it belongs to.

Each section below follows one function from start to finish: what it is for, when you would use it, how to
set the meter and connect the leads, what the screen shows, and what can go wrong. You do not need to read them
in order, but read {{ ref("dmm-first/which-jack", "Which jack, which function") }} first if you are not sure
where the red lead goes. The safety limits of every input are in {{ ref("safety/limits", "What the inputs can take") }}.
