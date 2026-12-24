{#! fingerprint: 61f9c76dcff06e54 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/captures.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Deletes every waveform file in `/openosc/CAPTURES`. Before it asks, the row counts the files. The confirmation
{{ says("CLEAR WAVEFORMS?") }} then says how many there are and where, for example 4 CSV/RAW waveforms in
`/openosc/CAPTURES`; other files are kept. It opens on Cancel. If there are none, the row says {{ says("No waveforms") }}
and asks nothing.

While the clearing runs, the label above {{ key("F4") }} reads {{ says("Stop") }} in place of Back. Pressing it stops
the clearing, and the waveforms deleted so far stay deleted. The row does nothing while a waveform is being saved.

Copy the ones you want to keep to a computer first. The waveform files are described in
{{ ref("files/captures", "Saving waveforms") }}.
