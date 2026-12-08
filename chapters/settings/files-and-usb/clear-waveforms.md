{#! fingerprint: 99ee1e993d12a97f !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/captures.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Deletes every waveform file in `/openosc/CAPTURES`. The other files in that folder are kept, and the confirmation
{{ says("CLEAR WAVEFORMS?") }} says so. The confirmation opens on Cancel.

While the clearing runs, the label above {{ key("F4") }} reads {{ says("Stop") }} in place of Back. Pressing it stops
the clearing, and the waveforms deleted so far stay deleted. The row does nothing while a waveform is being saved.

Copy the ones you want to keep to a computer first. The waveform files are described in
{{ ref("files/captures", "Saving waveforms") }}.
