{#! sources: wiki:Calibration; src:src/ui/settings/catalog.cpp; src:src/application/settings/actions.cpp !#}
Scope calibration adds your own corrections on top of the built-in calibration data of the oscilloscope. The
built-in data is only read. Your corrections are stored as files on the instrument, and you can switch them off
at any time. The multimeter has its own calibration and is not affected.

**The risk.** A calibration can make a good oscilloscope worse. A zero run and an interleave offset measurement
save their result as soon as they succeed. A gain and a channel match are saved only when you choose Save. A new
value replaces the old one, and switching a correction off does not bring the old value back. A run that fails, or
that you stop, saves nothing. Before you start a run, know how to undo it: {{ menu("Device", "Scope calibration", "Use factory zero") }} and
{{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }} switch the corrections off, and keep the
values in the files. For when a calibration is needed at all, see
{{ ref("calibration/when", "When to calibrate") }}.
