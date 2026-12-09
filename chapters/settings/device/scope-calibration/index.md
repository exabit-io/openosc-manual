{#! sources: wiki:Calibration; src:src/ui/settings/catalog.cpp; src:src/application/settings/actions.cpp !#}
Scope calibration adds your own corrections on top of the built-in calibration data of the oscilloscope. The
built-in data is only read. Your corrections are stored as files on the instrument. The multimeter has its own
calibration and is not affected. Scope calibration is the last row of Device, on its {{ row_page("settings/device/scope-calibration") }} page.

**The risk.** A calibration can make a good oscilloscope worse. When a result is saved depends on the row:

- A zero run and an interleave offset measurement save their result as soon as they succeed.
- A gain measurement and a channel match are saved only when you choose Save.
{% if board.id == "zt706s" %}
- An interleave offset that you type is in use at once, as a preview, and is saved only by Save.
{% else %}
- An interleave gain & timing profile is saved by Save profile, and used after a restart.
{% endif %}

A new value replaces the old one. A run that fails, or that you stop, saves nothing. Before you start a run,
know how to undo it, because that differs too:

- {{ menu("Device", "Scope calibration", "Use factory zero") }} switches off both zero corrections, and
  {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }} every gain correction. The values stay in
  the files.
{% if board.id == "zt706s" %}
- {{ menu("Device", "Scope calibration", "Interleave offset", "Reset to factory") }} replaces your saved
  interleave offset with the built-in one. Your value is not kept.
{% else %}
- The interleave offset and the gain & timing profile have no row that switches them off. Their pages say what
  can be done.
{% endif %}

For when a calibration is needed at all, see {{ ref("calibration/when", "When to calibrate") }}.
