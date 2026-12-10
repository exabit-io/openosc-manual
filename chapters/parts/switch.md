{#! sources: circuits/parts.yml (the push button of the kit: six millimetres, with pins; the note that its four pins straddle the centre gap); practice/slow-rc and practice/bounce (the kit's four pins are joined in pairs; the bounce of contacts); opening/board ("Where the loose parts sit": the rubber keypad and its domes); board:inside.parts (no switch identified by a marking on our board); dmm-first/continuity ("Testing a fuse" and the leads' test); physics: a switch opens and closes a path by hand !#}
### What it does

A switch opens and closes a path for current by hand. Its contacts are two pieces of metal that touch when the switch is closed and part when it is open.

A switch has poles and throws. A pole is one separate circuit that the switch opens and closes. A throw is one position that a pole can connect to. A single-pole single-throw switch joins one circuit when it is closed. A two-way switch, a changeover, connects one pole to either of two outputs. A momentary switch returns to its open position when you let go. A slide or toggle switch stays in the position you set.

### What it looks like

The kit's push button is a small square tactile switch with four pins. The four pins are joined in pairs, one pair on each side: the two pins on one side are one wire inside the switch, and the two on the other side are another. Pressing the button joins the two sides. The pins straddle the centre gap of a breadboard, so each pin goes into a different row.

{{ figure("button-pins", "The four-pin push button from above, with its pins joined in pairs, one pair on each side.") }}

{% if board.inside is defined %}
Our instrument has a rubber keypad, with its key legends on one face and its domes on the other. We have not identified the switch under any key.
{% else %}
We have not examined the keys of the ZT-703S.
{% endif %}

### Its symbol

{{ figure("switch-pair", "A slide switch and a push button beside their symbols, one way and two way.") }}

A switch is drawn as a pair of contacts with a gap between them, and the symbol shows the position the switch is drawn in. The symbol of a push button shows two contacts with a button above them, drawn as at rest, so open. A push button is momentary by its nature: it returns to rest when it is released.

### How it is specified, and what may replace it

- **Current and voltage of the contacts.** The largest current and voltage the contacts may switch. A replacement must switch at least as much.
- **Poles and throws.** The same number of separate circuits, and the same number of positions for each, as the old switch.
- **Momentary or latched.** A momentary replacement stays open when released; a latched one stays in the position set. Do not swap one for the other if the circuit needs the position to stay.
- **Pins and mounting.** The pins must fit the holes they go into. A push button for a breadboard has pins that straddle the centre gap.

A switch with contacts rated for less current or voltage than the circuit gives is not a replacement, even if it fits its holes.

### How it fails, and how the instrument shows it

- **Dirty contacts** make a high resistance where they touch. The continuity test may stay silent when the switch is closed.
- **Worn or bent contacts** touch unevenly. The reading is not steady when the switch is closed: it moves as the switch is pressed or as the leads are moved.
- **Contacts that bounce** open and close several times when they are pressed or released. A circuit that counts presses sees each bounce as a press. {{ ref("practice/bounce", "A push button and its bounce") }} shows the bounce on the oscilloscope.

### Where it sits in the instrument

{% if board.inside is defined %}
We have not identified which switch belongs to which key, or where it sits on the board. The rubber keypad comes out with the board, and {{ ref("opening/board-back#where-the-loose-parts-sit", "Where the loose parts sit") }} says how it goes back.
{% else %}
We have not examined the switches of the ZT-703S.
{% endif %}

### Measure it

Test the kit's push button with the continuity function, on the two kinds of pin pair. The button must be in a breadboard, so that both hands are free. This follows {{ ref("dmm-first/continuity", "Find a broken wire") }}.

1. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, then select continuity, and check the three things: the speaker symbol, the unit {{ says("Ω") }}, and the hint {{ says("COM+V") }}.
2. Touch the two tips together, and hear the beep. The button is not tested until the beep comes, as {{ ref("dmm-first/continuity", "Find a broken wire") }} step 4 says.
3. With the button released, touch the black lead to one pin on one side first, then the red lead to the other pin on that side. Then touch the black lead to one pin, and the red lead to the pin diagonally opposite on the other side.
4. Press the button, and test both pairs again, the black lead first.

The check: the pair on one side always beeps, because its two pins are joined inside. The diagonal pair beeps only while the button is pressed. A button turned a quarter turn in the breadboard is closed across the pair that should be open, so a diagonal pair that beeps when released is most often a button turned the wrong way, before it is a bad button. {{ ref("practice/slow-rc", "A capacitor slow enough to watch") }} says which pins are joined. Turn the button so that its pins go into the rows its drawing names, and test again.

**Read more.** {{ book() }}.
