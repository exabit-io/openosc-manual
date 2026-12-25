{#! sources: .team/METHOD.md (M0, M1, M6, M10); circuits/circuits.yml; this manual: practice/building, safety/limits, safety/usb-not-isolated !#}
This part teaches the electronics behind the instrument, from the first idea. It starts with what a voltage and a
current are and goes on, one kind of part at a time, to the circuits that the instrument itself is made of. Each
idea comes with something to measure, with the instrument you have learned to use in the parts before, so that you
see the idea at work and not only read about it. By the end you can read the instrument's own circuits, find a fault
in them, and change them.

Nothing is taken for granted except that you read English. If a section explains something you already know, the
explanation is short and you lose little. Take the chapters in order: each one uses only what the chapters before it
have explained, and says where an idea is explained in full when it is used early.

Every chapter from {{ ref("electricity", "Electricity") }} to {{ ref("building", "Building for real") }} ends with things to try and to work out. The answers are in {{ ref("answers", "Answers") }}, at the end
of this part, so that you can check your own work without seeing an answer by accident.
{% if board.inside is not defined %}

Where a section shows a part on the instrument's own board, the photographs are of one ZT-706S. Nobody on this
manual has photographed the inside of a {{ board.label }}.
{% endif %}

This first chapter comes before any circuit: what to buy, how a breadboard joins its holes, how a circuit gets its
power, and the steps that every circuit in this manual refers back to before a part is changed.

::: {.callout .safety}
Every circuit in this part runs from a 9 V battery, from the instrument's own generator, or, for the small computer
board, from a USB power bank. None of them is connected to mains, and none may be. Read
{{ ref("safety/limits", "What the inputs can take") }} and
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} first.
:::
