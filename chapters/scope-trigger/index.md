{#! sources: wiki:Oscilloscope; docs/SCOPE_TRIGGERS.md; figure assets/trigger-idea.svg !#}
Sooner or later your waveform will not stand still. It slides sideways, flickers, or looks like
several copies drawn on top of each other. Nothing is broken. The oscilloscope draws a new picture
many times a second, and nothing is telling it where in your signal each picture should begin.

The **trigger** tells it. You pick one point on the signal: a voltage, and whether the signal is
going up or down through it. Each time that happens, the oscilloscope lines its picture up on that
point. A signal that repeats then lands on the same pixels every time, and the screen stands still.

![The trigger picks the same point on every repeat of the signal.](assets/trigger-idea.svg){alt="Two drawings. In the first, a repeating wave crosses a dashed trigger level line, and every upward crossing is marked with a dot. In the second, the pictures taken from those dots lie exactly on top of each other, giving one still wave."}

::: {.callout .jargon}
**Trigger**: the rule that picks the moment each picture on the screen is lined up on. The pretrigger sets where that moment sits in the picture. The **trigger
level** is the voltage in that rule. A small triangle at the right edge of the grid shows it.
:::
