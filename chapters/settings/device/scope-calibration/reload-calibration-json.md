{#! fingerprint: b74ee34173ca788c !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/instrument/zero_calibration.cpp; src:src/calibration/interleave_match_file.cpp; src:locales/en.json; wiki:Calibration !#}
Reload calibration JSON reads the scope calibration files again. Use it after you have edited one of those files on
a computer, so the instrument uses the new values without a restart.

**What it does.** It reads the zero, PWM, gain and interleave offset files again and applies them to new captures.
It does not change any value by itself.
{% if board.id == "zt703s" %}
The interleave gain & timing profile file is read only at start-up, so a changed profile needs a restart.
{% endif +%}

**When to use it.** Only after you have changed a calibration file on a computer. It does not undo a calibration
run. Each kind of calibration is undone in its own way: see
{{ ref("calibration/how#effect", "When a result takes effect") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Reload calibration JSON") }}, on the {{ row_page("settings/device/scope-calibration/reload-calibration-json") }} page of its list, and press {{ key("MENU") }}.
3. The screen asks {{ says("RELOAD CALIBRATION JSON?") }} and {{ says("Apply to subsequent captures?") }}, with
   {{ says("Cancel") }} selected. Press {{ key("↓") }} to select {{ says("Reload") }}, then press {{ key("MENU") }}.
4. Read the message on the screen.

The message says {{ says("Calibration loaded for new captures") }} when all went well.

**What can go wrong.** The screen can say {{ says("Cannot load calibration JSON") }}. The file could not
be used. If a file was damaged, the screen says {{ says("Calibration JSON repaired") }}. The damaged file
is set aside under a new name that contains `.bad`, and the previous version of the file is used if it is
valid.
