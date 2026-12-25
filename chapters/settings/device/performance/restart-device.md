{#! fingerprint: 289357446b542260 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/settings/actions.cpp; src:src/application/shutdown.cpp; src:include/openosc/ui/editors/confirmation.hpp; wiki:Settings-Menu !#}
Restart device resets the instrument's processor from the menu, so that the firmware starts again from the
beginning. It saves the settings first. The power is not switched off on the way. To cut the power, switch the
instrument off with the power key.

**When to use it.** Use it when a message tells you to restart. On the ZT-703S, for example, a saved interleave gain
and timing profile needs a restart before it is used. You do not need it for normal changes: most settings take effect
at once.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Performance", "Restart device") }} and press {{ key("MENU") }}.
3. The screen asks {{ says("RESTART DEVICE?") }}. The first choice is {{ says("Cancel") }}. Press
   {{ key("↓") }} to select {{ says("Save and restart") }}, then press {{ key("MENU") }}.
4. Wait while the instrument starts again.

To stop without a restart, choose Cancel.

**What can go wrong.** If the settings cannot be saved, the restart is refused. The screen says
{{ says("Restart refused: settings not saved; power off or Recovery") }}. Power the instrument off instead, or
open Recovery, which can repair the storage. A repair writes to the drive, so before you choose one, copy your
files as in {{ ref("install/empty-drive#save", "Save your files first") }}. Changes that could not be saved may be
lost. A restart is also refused while the storage is still busy, with a message that says so.
