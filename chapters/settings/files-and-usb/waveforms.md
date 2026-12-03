{#! fingerprint: c8d4266df7cd3304 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/captures.cpp; src:src/application/controller.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Lists the waveforms saved from the oscilloscope, with their names and sizes, from `/openosc/CAPTURES`. Their names
begin with `CAP` and a number, and end in `.CSV` or `.RAW`, with `.GZ` for the compressed versions.

{{ key("F3") }} deletes the chosen waveform after the confirmation {{ says("DELETE THIS WAVEFORM?") }}, which opens on
Cancel. Deleting is refused while a waveform is being saved: the notice {{ says("Finish waveform save first") }}
appears.

Saving waveforms, and the files they make, are taught in {{ ref("files/captures", "Saving waveforms") }}.
