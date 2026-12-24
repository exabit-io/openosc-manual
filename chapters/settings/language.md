{#! fingerprint: cd5b644af4b1f058 !#}
{#! sources: wiki:Settings-Menu; README.md (OpenOSC firmware, Step 2 and localized files); src:src/ui/settings/properties.cpp; src:src/application/settings_actions.cpp; src:src/application/controller.cpp; src:scripts/i18n.py; src:locales/languages.json; src:locales/en.json; docs/TRANSLATING.md; release:v0.23.8; release:v0.23.10 !#}
{% set others = languages | rejectattr("code", "equalto", "en") | list %}
The language of the menus and the messages. Which languages you can choose depends on the firmware file you
installed. The standard firmware file holds English only. A localised firmware file holds English and one
other language: {% for language in others %}{{ language.english }}{% if loop.revindex > 2 %}, {% elif loop.revindex == 2 %} or {% endif %}{% endfor %}.
The list shows each one in its own language and in English, such as {{ others[0].name }} / {{ others[0].english }}, and only the
languages in your file.

**When to change it.** When your firmware file holds a language you read better than English. The screens
are drawn again in the new language when you choose it.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Language") }}, on the {{ row_page("settings/language") }} page of the Settings list, and press {{ key("MENU") }}. The
   list of languages opens.
3. Press {{ key("↑") }} or {{ key("↓") }} to choose a language.
4. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to close the list without a change.

A localised firmware file carries the font pack for its language, and {{ ref("install/recovery", "Recovery") }} installs it. If the font pack
is missing, the instrument stays in the language it had and shows
{{ says("Language fonts not found; install the firmware .OSC in Recovery") }}. Install the firmware file
again in Recovery to restore the pack. {{ ref("install/updating", "Updating later") }} gives the steps. Before
you put the file on the drive, copy your files off it, as in {{ ref("install/empty-drive#save", "Save your files first") }}: if a
file you cannot replace will not copy, stop there.
