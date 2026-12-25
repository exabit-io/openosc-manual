{#! sources: circuits/circuits.yml; this manual: safety/limits, safety/usb-not-isolated !#}
You learn an instrument by measuring things whose answers you already know. This chapter gives you
{{ circuit_count }} small circuits to build. Each one is made of a few cheap, standard parts, and
each one makes the multimeter, the oscilloscope or the generator do something specific. The numbers you
should read are printed beside the steps, so you can tell at once whether the circuit, the
instrument or your wiring is at fault.

Take the circuits in order. The first ones use only the multimeter, with a battery and a few
parts. The later ones add the oscilloscope and the generator, and build on what the earlier ones taught.

::: {.callout .safety}
Every circuit here runs from a 9 V battery, from the instrument's own generator, or, for the small computer
board, from a USB power bank. None of them is connected to mains, and none may be. Read {{ ref("safety/limits", "What the inputs can take") }} and
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first. Before you change a part or a wire in any of
them, follow the steps in {{ ref("bench/safe", "Stay safe while you build") }}.
:::

Most circuits end with a note on where *{{ the_book.title }}*, {{ the_book.edition }}, by
{{ the_book.authors }} ({{ the_book.publisher }}, {{ the_book.year }}) teaches it. That book explains why the circuit behaves as it
does. This manual only shows you how to see it.
