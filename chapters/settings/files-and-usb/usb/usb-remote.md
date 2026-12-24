{#! fingerprint: ada74ff1a31978d3 !#}
{#! sources: wiki:USB-and-Remote-Mode; src:src/application/settings/actions.cpp; src:src/application/controller.cpp; src:locales/en.json !#}
Lets a computer control the instrument over USB, by sending it commands in SCPI, a standard command language for
test instruments. While USB Remote runs, the keys do nothing, with two exceptions: holding {{ key("MENU") }} leaves it, and
holding {{ key("POWER") }} still switches the instrument off. That hold of {{ key("MENU") }} only leaves Remote: for
Settings, release the key and hold it again.

USB Remote does not start in three cases, and the notice says why. The USB controller is {{ says("Disabled") }}, and
the notice is {{ says("Enable USB controller first") }}. The controller is on Auto and no computer is found, and the
notice is {{ says("USB Auto: no computer found") }}. Another operation is still running, and the notice is
{{ says("Finish active operations first") }}.

The connection and the commands are taught in {{ ref("computer/remote", "Remote control") }}.
