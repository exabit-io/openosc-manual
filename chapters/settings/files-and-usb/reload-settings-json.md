{#! fingerprint: 9b1b5bdd0f468ec6 !#}
{#! sources: wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:include/openosc/storage/layout.hpp; src:locales/en.json !#}
Reads the settings again from the settings file on the drive, `/openosc/SETTINGS/settings.json`. Use it
after you have edited that file on a computer and copied it back.

**When to change it.** Only after you have edited the settings file on a computer.

Changes you made on the instrument and have not yet saved are lost when you do this. The row runs at
once. It does not ask first.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Files & USB", "Reload settings JSON") }} and press {{ key("MENU") }}.

If the file cannot be read, the instrument keeps the settings it has and shows an error message. If the
file is damaged, the instrument sets it aside and restores a backup copy: {{ says("Bad settings archived; backup copy restored") }}.
