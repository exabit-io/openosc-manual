{#! fingerprint: b7f7ec1d477f4d9d !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/zero_calibration.cpp; src:src/calibration/zero_selection.cpp; src:locales/en.json; wiki:Calibration !#}
Use factory zero switches off both zero corrections: the hardware zero and the software zero. The
oscilloscope goes back to the zero the factory set, for new captures. Use it to undo a zero calibration
that made things worse.

**What it changes.** It turns both zero corrections off. The measured values stay saved in the
calibration files, so nothing is lost. A new hardware zero or software zero run turns its correction on
again. It does not touch the gain corrections; those are under {{ menu("Device", "Scope calibration", "Gain") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Use factory zero") }}, on the {{ row_page("settings/device/scope-calibration/use-factory-zero") }} page of its list, and press {{ key("MENU") }}.
3. The screen asks {{ says("USE FACTORY ZERO?") }} and shows {{ says("Disable hardware + software") }}
   and {{ says("Saved zero values are kept") }}. The first choice is {{ says("Cancel") }}. Press
   {{ key("↓") }} to select the action, then press {{ key("MENU") }}.
4. Read the message. It says {{ says("Factory zero applies to new captures") }} when it worked.

**What can go wrong.** If the hardware zero cannot be switched off, the software zero is still switched
off, and the message says {{ says("Software zero off; hardware zero kept") }}. Run this again. If the
zero file has not been read yet, the message says {{ says("Zero JSON unread: Reload zero JSON first") }}.
Choose {{ menu("Device", "Scope calibration", "Reload calibration JSON") }} first, then try again.
