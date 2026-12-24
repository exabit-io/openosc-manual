{#! sources: wiki:Controls (Panels and menus); wiki:Settings-Menu; wiki:Troubleshooting; src:src/application/settings_actions.cpp; src:src/ui/settings/properties.cpp; src:src/ui/editors/property_navigator.cpp; release:v0.24.3 !#}
Most of what you change on the {{ board.label }} is changed in a menu. Settings and the menus of each
screen work the same way, so you only learn it once. This page explains it. Other pages say which
rows to pick and what to set them to.

::: {.callout .jargon}
A **panel** is the menu that opens with a short press of {{ key("MENU") }} on a screen, such as the oscilloscope or the
multimeter. **Settings** is the menu for the whole instrument. You open it by holding
{{ key("MENU") }}.
:::

### The kinds of row

A menu is a list of **rows**. Most rows show their name and their current value. A row is one of the
kinds below. A few rows only show information, such as {{ menu("Settings", "Device", "About") }}.

**Choice**
:   A list of named options, such as {{ says("Back") }} or {{ says("Step") }} for the left key.

**Switch**
:   A row that is on or off.

**Number**
:   A value you step up or down, such as a brightness in percent.

**Action**
:   A row that does something when you press {{ key("MENU") }}, such as {{ says("Restart device") }}.
    Some actions ask you to confirm first, with a question on the screen.

**Sub-page**
:   A row that opens another list of rows. Press {{ key("F4") }} to come back.

### Moving around

1. Press {{ key("↑") }} or {{ key("↓") }} to select a row.
2. Press {{ key("MENU") }} to act on the row. A choice opens its list, a switch flips, a number starts
   to change, an action runs and a sub-page opens.
3. For a choice, press {{ key("↑") }} or {{ key("↓") }} to pick an option, then press
   {{ key("MENU") }} to keep it. Press {{ key("F4") }} to close the list without a change. A small
   {{ says("<") }} beside an option marks the value in force.
4. For a number, press {{ key("←") }} or {{ key("→") }} to step the value by one. {{ key("↑") }} and {{ key("↓") }} step it
   by more. Press {{ key("MENU") }} to keep it. Press {{ key("F4") }} to put back the value it had before you started.
5. Press {{ key("F4") }} to go back one level. At the top level of Settings, {{ key("F4") }} closes
   Settings.

### The labels under the screen in a menu

The four labels above {{ key("F1") }} to {{ key("F4") }} change with the menu. On the first page of each menu they read:

| Menu | F1 | F2 | F3 | F4 |
| --- | --- | --- | --- | --- |
| Channel | Measure | Probe | Settings | Back |
| Trigger | Measure | Level 50% | Settings | Back |
| Analyze | Measure | Cursors | Settings | Back |
| Measurement (the multimeter) | Log | Digits | Settings | Back |
| Settings, first level | Previous page | Next page | Language | Back |

{{ key("F3") }} Settings opens that menu's settings page. {{ key("F4") }} Back then returns to the menu, on the row it came from.

{{ key("→") }} also opens a sub-page, selects the next choice or flips a switch. Choices and switches take
one step per press. If a
menu has more rows than fit on the screen, **{{ says("More ↓") }}** appears under the last row.

Settings has one row that changes what the arrow keys do in menus:
{{ ref("settings/keys-and-tips/left-key-in-menus", "Left key in menus") }}.

### When a change takes effect

When a change takes effect depends on the menu you are in:

- **Oscilloscope and generator panels:** each field changes as you choose it. A choice or a switch
  applies at once. A number applies when you press {{ key("MENU") }}.
- **Multimeter panel:** every change applies at once.
- **Settings:** a choice applies when you select it. A number is kept when you press
  {{ key("MENU") }}. Brightness is the exception: it changes as you step it, so you can judge it
  directly. {{ key("F4") }} puts back the original value.

If the instrument refuses a change, the row shows the value it is really using, and a message explains
why. For example, the oscilloscope will not let you switch off the last channel that is on.

### When a change is saved

Settings and the theme are written to the storage when you switch the instrument off, restart it or
enter {{ ref("install/recovery", "Recovery") }}. While changes wait to be written, the status line shows
{{ says("Saved at power-off") }}, or it explains a storage problem.

A battery pull, a crash or a reset loses every change made since the last save. So switch the
instrument off with {{ key("POWER") }} before you remove the battery or reset the instrument.

If you press {{ key("MODE") }} while a number is being edited, the unfinished edit is dropped. It
works like {{ key("F4") }}.

### A worked example: brightness

Brightness is a number in Settings, so it shows most of the rules above.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Settings", "Display") }} and press {{ key("MENU") }} (a short press) to open it.
3. Choose Brightness and press {{ key("MENU") }} (a short press) to start changing it.
4. Press {{ key("←") }} or {{ key("→") }} to step the value. The screen gets darker or brighter as you
   step.
5. Press {{ key("MENU") }} to keep the value. Or press {{ key("F4") }}, and the screen goes back to
   the old brightness.

The row has its own page: {{ ref("settings/display/brightness", "Brightness") }}.

### What can go wrong

- **The instrument refuses a change.** The row shows the value it is still using, and a message gives the
  reason. Fix the reason, then make the change again.
- **You changed a value, then pulled the battery.** The change was not saved. Set it again, then switch
  off with {{ key("POWER") }}.

::: {.callout .try}
Hold {{ key("MENU") }} to open Settings. Choose {{ menu("Settings", "Display") }} and press
{{ key("MENU") }}. Press
{{ key("F4") }} to go back to the Settings list, and {{ key("F4") }} again to close Settings. You changed
nothing, so nothing needs saving.
:::
