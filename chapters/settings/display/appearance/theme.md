{#! fingerprint: 8c1c781e34e23b1e !#}
{#! sources: docs/THEMES.md; src:src/application/instruments/theme_keys.cpp; src:src/settings/theme_catalog.cpp; src:src/settings/theme_catalog_text.cpp; src:src/settings/theme_parser.cpp; src:src/settings/theme_store.cpp; src:src/application/pending_saves.cpp; src:include/openosc/ui/editors/theme_list.hpp; src:include/openosc/settings/theme_colors.hpp; src:locales/en.json !#}
{#! open: We have not tried this on an instrument. The pictures come from the firmware's screen test, which draws the list with made-up example themes. !#}
Theme chooses the colours of the instrument's screens. A **theme** is a set of twelve colours: the background, the text,
the grid, the two channels and so on. One is built into the firmware; you can copy others from a computer or save your
own. We have not tried this on an instrument.

**What it changes.** Only those colours. The places and icons of what is on the screen, and the oscilloscope's own
settings, stay as they are. {{ says("Built-in") }} is the exception: it is the firmware's whole look, places and icons
included. An element to which your theme file gives a colour of its own keeps it. A scheme or a colour you have set in
{{ ref("settings/display/appearance/scope-colors", "Scope colors") }} still lies on top of the theme on the oscilloscope
screen.

**When to use it.** When the screen is hard to read in a bright or a dark room, or you would like other colours.

### Choose a theme

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Display", "Appearance", "Theme") }} (Appearance is on the {{ row_page("settings/display/appearance") }}
   page of the Display list) and press {{ key("MENU") }}. While the themes are read, the screen shows
   {{ says("Loading themes") }} and a count, such as 12/34.
3. The list {{ says("THEME") }} opens. The one in use says {{ says("Active") }}. None does when the colours in use
   are those of no theme in the list, as on an instrument whose theme was never changed.
4. Press {{ key("↑") }} or {{ key("↓") }}. The screen is drawn at once in the colours of the theme you stand on.
5. Press {{ key("F4") }} ({{ says("Keep") }}) to keep the colours you see and go back. {{ key("MENU") }} on a theme or on
   {{ says("Built-in") }} keeps that one. If anything changed, the screen says {{ says("Theme applied") }}.

To give up, press {{ key("F3") }} ({{ says("Cancel") }}): the screen goes back to the colours you had.
{{ key("←") }} does the same, unless {{ says("Left key in menus") }} is set to {{ says("Step") }}. So does leaving with
{{ key("MODE") }}, with a hold of {{ key("MENU") }} or by switching off.

{{ shot("themes-1", "The list THEME, page 1 of 2: Built-in, framed, then the themes Solarized dark, Nord (Active), Tokyo Night and Broken (Not a theme). The names are examples.") }}

The list has {{ says("Built-in") }}, then your themes by name, and at the end {{ says("Reload theme JSON") }}. A kept
choice is written to the instrument when you switch it off, restart it or go to Recovery, as
{{ ref("tour/power", "What is saved when you switch off") }} says. If you pull the battery before that, the earlier
colours come back.

### Add a theme from a computer

1. Start Recovery, as {{ ref("settings/files-and-usb/recovery-usb-files", "Recovery / USB files") }} says, and connect the
   cable. The instrument's storage appears on the computer as a drive.
2. Open the folder `openosc/UI` on the drive. If there is no `UI` folder, make one inside `openosc`.
3. Copy the theme into it. A theme is either a folder that holds a file named `theme.json`, for example
   `openosc/UI/07_Solarized_dark/theme.json`, or one file whose name ends in `.json`, for example `openosc/UI/Nord.json`.
4. Wait for the copy to finish and eject the drive. Choose {{ says("START APPLICATION") }} and press {{ key("MENU") }}. If
   it asks {{ says("DISCONNECT USB DISK?") }}, press {{ key("F3") }}, then press {{ key("F3") }} at
   {{ says("START APPLICATION?") }}.

The list shows the folder's or file's name, without `.json`, with `_` as a space, and without a number and `_` at the
start: `07_Solarized_dark` appears as *Solarized dark*. The themes are sorted by the whole name, so the numbers set your
order; write `07`, not `7`. The whole name may have up to 39 characters; a longer one is left out. Up to 100 themes are
listed, the first ones by name; with more, a notice says how many it shows, as in *Showing 100 of 120 themes*.

The file `theme.json` directly inside `openosc/UI` is the instrument's own, and it is not listed. Keeping a theme from the
list writes its colours into this file, over the ones there. If you made the file yourself, first copy it into a folder, for
example `openosc/UI/Mine/theme.json`, and it is in the list too.

A theme file holds `"schema": 1` and, under `"colors"`, colours written as `#RRGGBB`, such as
`#2E3440`. The names are `background`, `foreground`, `accent`, `grid`, `channel1`, `channel2`, `panel`, `muted`,
`generator`, `math`, `reference` and `cursor`. The firmware fills in a colour you leave out. The easiest start is to save
your colours as a theme and edit the copy.

### Save the Scope's colours as a theme

1. Set the colours as you want them in
   {{ ref("settings/display/appearance/scope-colors", "Scope colors") }}.
2. In the same panel, go down to {{ says("Save colors as new theme") }}, below {{ says("Reset all") }}, and press
   {{ key("MENU") }}.
3. The screen says which theme it made, as in *Saved as My theme 1*. The next one is My theme 2, and so on up to 99.

The new theme holds the colours the oscilloscope screen shows: the theme in use with your changes on top. It is the folder
`openosc/UI/My_theme_1` with its `theme.json`; rename the folder on the computer if you like. Saving does not switch to it:
choose it in the theme list.

### Delete a theme

1. In the theme list, move to the theme. The screen changes to its colours.
2. Press {{ key("F1") }} ({{ says("Delete") }}). {{ says("Delete theme") }} asks with the theme's name, with
   {{ says("Cancel") }} framed.
3. Press {{ key("↓") }} to {{ says("Delete") }} and press {{ key("MENU") }}. The screen says {{ says("Theme deleted") }}
   and shows the next theme.

{{ key("MENU") }} on {{ says("Cancel") }}, or {{ key("F4") }}, keeps the theme. A theme folder goes with all the files in
it, and there is no undo: copy it to a computer first if you may want it. If it holds another folder, only that one stays
on the drive. To stay with the colours you had, leave with {{ key("F3") }}; {{ key("F4") }} would keep the theme now shown.

### Reload theme JSON

Go down to the last row of the list and press {{ key("MENU") }}. The instrument reads `openosc/UI/theme.json` again, its
colours and layout, and uses it at once. {{ key("F3") }} does not undo that. At each start the instrument reads the file by
itself, unless {{ says("Built-in") }} is in use. So use this row to go from {{ says("Built-in") }} back to your file, or
when the file changed while the instrument ran.

The screen says {{ says("Theme loaded") }}, or {{ says("Theme loaded; plot changes discarded") }}: changes not yet written
were dropped, of the oscilloscope's picture or of a theme kept since you switched on.

{{ shot("themes-2", "Page 2 of the list THEME: the theme My theme 1, framed, and below a line the row Reload theme JSON.") }}

### What can go wrong {.checks}

- {{ says("Not a theme") }}: the file is not a valid theme file. The colours stay, and {{ key("F4") }} keeps those you see.
  Check that it has `"schema": 1`, that each colour is written as `#RRGGBB`, and that it is no larger than 10 KiB.
- A theme is missing: the folder has no `theme.json`, the name is too long or begins with a full stop, a single file's name
  begins with `theme.`, or it is not in `openosc/UI`.
- {{ says("Not enough memory for the file list") }}: switch the instrument off and on, and open Theme first.
- {{ says("STORAGE NOT AVAILABLE") }}: the instrument cannot read its storage.
  {{ ref("install/empty-drive", "If the drive looks empty") }} says what to try.
- {{ says("A file is open over USB") }} when you delete: wait until the computer has finished with the file, then delete
  again. {{ says("Cannot delete the theme") }} means the drive did not allow it; see
  {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}.
- {{ says("Cannot save the theme") }}: the colours could not be written, for example because the storage is full or
  read-only, or because 99 saved themes are already there.
- A damaged `theme.json`, at start or at Reload: the instrument renames it, for example `theme.bad.0001.json`, and says
  {{ says("Bad theme archived; previous copy restored") }} or {{ says("Bad theme archived; defaults restored") }}. Fix the
  copy, save it as `theme.json` and reload. {{ says("Theme restored from previous copy") }} means only the earlier copy was
  left and is in use.
- {{ says("CANNOT READ THEME JSON") }}, {{ says("CANNOT READ THEME RESOURCES") }},
  {{ says("CANNOT PRESERVE INVALID THEME") }}, {{ says("CANNOT CREATE DEFAULT THEME JSON") }} or
  {{ says("THEME RESTORED; CANNOT WRITE THEME JSON") }}: the storage could not be read or written. Switch off and on, and
  if it stays, see {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}.
