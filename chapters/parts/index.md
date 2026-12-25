{#! sources: .team/METHOD.md (M3) !#}
This chapter takes the parts that do not amplify, one kind at a time: wire, fuse, switch, relay, resistor, capacitor,
coil, transformer, crystal, cell, and the parts that make or hear sound. Every section answers the same six
questions in the same order, so that you know where to look:

1. **What it does**, in a sentence.
2. **What it looks like**, and how it is marked.
3. **Its symbol**, the way a circuit drawing shows it, beside its picture.
4. **How it is specified**, and what may replace it.
5. **How it fails**, and how the instrument shows that.
6. **Where it sits in the instrument.**

Then each section gives you something to measure, and a way to tell that your reading is right.
{% if board.inside is defined %}

Where the part is on the instrument's own board, the section shows our photograph of it. Those photographs are of one
{{ board.label }} with a board marked {{ board.inside.board.revision }}. A part in them is named by what is printed on
it; what the part is, and how we know, is in {{ ref("inside/parts", "What is on the board") }}.
{% endif %}
