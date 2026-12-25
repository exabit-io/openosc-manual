{#! sources: wiki:Controls; this repository (tools/shots.py) !#}
A few conventions are used on every page.

**Keys** look like the keys on the case. {{ key("MENU") }} means the key marked MENU, pressed and let go at once: a short press. "Hold
{{ key("MENU") }}" means keep it down for about a second. {{ key("F1") }} to {{ key("F4") }} are the
four keys under the screen. What they do changes from screen to screen, and the label above each one
always says what it does right now.

**Menu paths** are written {{ menu("Settings", "Display", "Brightness") }}: open Settings, choose
Display, then Brightness.

**Text on the screen** is quoted the way the screen shows it, like {{ says("HOLD") }}.

**Pictures of the screen** were drawn by the screen code of OpenOSC {{ version }} itself, built for the
{{ board.label }} and run on a computer.{% if board.inside is defined %} Four of them are the exception: the instrument saved those four screenshots itself, and their captions say so.{% endif %} None of them is a photograph of an instrument. The readings and
waveforms in the drawn pictures are test values: yours will differ.

Coloured boxes mark things worth stopping for:

::: {.callout .safety}
Something that can hurt you or damage the instrument. Read every one of these.
:::

::: {.callout .try}
A small exercise. The fastest way to learn an instrument is to use it on something harmless.
:::

::: {.callout .jargon}
A word you will meet in other books and videos, explained once.
:::

::: {.callout .tip}
A shortcut, once you know the long way.
:::
