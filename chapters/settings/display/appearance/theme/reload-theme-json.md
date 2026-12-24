{#! fingerprint: afffb37672d7344e !#}
{#! sources: src:src/application/settings/actions.cpp; src:src/application/pending_saves.cpp; src:include/openosc/storage/layout.hpp; src:locales/en.json; wiki:Settings-Menu !#}
Reload theme JSON reads the theme again, its colours and the layout of the screens, from the file
/openosc/UI/theme.json on the instrument. Use it after
you have edited that file on a computer, so the instrument uses your colours without a restart.

**When to use it.** After you have changed the theme file, or to go back to your own theme after
{{ menu("Display", "Appearance", "Theme", "Use built-in theme") }}. Edit the file on a computer first, so that the new
file is on the instrument's storage when you choose this row.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Theme", "Reload theme JSON") }} (Theme is a page of Appearance, and Appearance is on the {{ row_page("settings/display/appearance") }} page of the Display list) and press {{ key("MENU") }}.
3. Read the message on the screen.

When the theme loads, the screen says {{ says("Theme loaded") }}. If unsaved changes to the plot were dropped to
load it, the screen says {{ says("Theme loaded; plot changes discarded") }}.

**What can go wrong.** If the file was damaged, the instrument renames it, for example `theme.bad.0001.json`, and
`theme.json` then holds the previous copy or the built-in defaults. The screen says so, for example
{{ says("Bad theme archived; previous copy restored") }} or {{ says("Bad theme archived; defaults restored") }}.
Fix the file, save it as `theme.json` on the instrument's storage, and choose this row again.

To go back to the built-in look, see
{{ menu("Display", "Appearance", "Theme", "Use built-in theme") }}.
