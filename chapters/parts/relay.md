{#! sources: board:inside.parts (the relay: marking, place, photograph 4028; one ZT-706S, board V2.7); board:observed.com_to_scope_ground (our continuity test and what we heard, 2026-12-08; one ZT-706S); datasheet:Omron, G6K Surface Mounting Relay, Cat. No. K106-E1-11, print 0118(0207)(O) (p10), copy on Omron's own site, omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf, p1 (model legend: U, the single-winding latching model; 2, DPDT, 2c; the impulse withstand voltage between coil and contacts), p3 (the coil table headed Single-winding Latching Models, which names G6KU-2F-Y; the contact table; the characteristics: contact resistance, set and reset times), p9 (precautions); physics: a coil that carries current pulls an iron armature !#}
### What it does

A relay is a switch that an electromagnet works: a small current in a coil pulls an armature, and the armature closes or opens separate contacts. The coil and the contacts share no wire, so a small current can switch a larger one.

A spring returns the armature when the coil current stops, unless the relay is latching, as described below. The catalogue gives the withstand voltage between coil and contacts (p1), so the two sides are built to stay apart at high voltage.

### What it looks like

{% if board.inside is defined %}
On our instrument one relay sits on the battery side of the board, between the VΩHz jack and the cell holder. Its print reads {{ onboard("relay").marking }}: the maker, the type and the coil voltage, as printed.

{{ photo("part-relay", "The part printed " ~ onboard("relay").marking ~ ", on one ZT-706S, board " ~ board.inside.board.revision ~ ". A part is named by what is printed on it.") }}

The catalogue for this type lists its coils at other voltages, and none at the voltage printed on our part (p3). So the catalogue does not tell us how the coil of our relay is rated, and we give no coil figure for it.
{% else %}
We have not examined the board of the ZT-703S. Look for a relay printed with its maker and type, and read its coil voltage from the print.
{% endif %}

### Its symbol

{{ figure("relay-pair", "A relay's coil and contacts drawn inside its case, beside its symbol.") }}

In a circuit drawing the coil is a box, and the contacts are drawn as switch contacts. A dashed line joins the coil to the contacts to show that one moves the other. A normally open contact is open when the coil is off; a normally closed contact is closed. The drawing shows which is which.

### How it is specified, and what may replace it

The coil voltage must equal the voltage printed on the old relay. A coil given too little voltage does not pull the armature in; one given too much heats up. The contacts are rated separately, and the replacement must switch at least the load the old relay did.

{% if board.inside is defined %}
The catalogue's contact table, on page 3, is printed beside the coil table of the series, and it gives 1 A at 30 VDC and 0.3 A at 125 VAC for the rated load. It does not say that our part's contacts match it. The contact resistance is 100 mΩ at most when new (p3). No document we have read gives the coil rating of our part, so the coil voltage of a replacement is taken from the print on the relay. The contacts, their rating and the latching kind must match as well, as below.
{% endif %}

The poles and throws are written 2c in the catalogue: two changeover contacts, so each pole connects to either of two outputs (p1).

A latching relay keeps its position with no current in the coil. Some have one winding: a pulse of one polarity sets it, and a pulse of the opposite polarity resets it. Some have two windings, one to set and one to reset. A non-latching relay would drop out when its coil current stops, so it is not a replacement for a latching one.
{% if board.inside is defined %}
Our part is a latching relay: the coil table on page 3 is headed as the single-winding latching models and names the type printed on our part, and the model legend (p1) gives U for the same kind. The catalogue gives a set or reset time of 3 ms at most and a minimum signal width of 10 ms (p3).
{% endif %}

To replace the relay, the new one must match in coil voltage, in the number and kind of contacts, in the latching kind, and in a contact rating at least that of the old relay. Where the printed coil voltage cannot be read, find the type from the other markings of the part in the maker's catalogue, and match its coil voltage.

### How it fails, and how the instrument shows it

- **Contacts stop closing.** Dirt or wear raise the contact resistance above its rating.
- **Contacts stay stuck.** A latching relay can change position after vibration or shock. The catalogue says that the relay is reset before shipping, that vibration may set or reset it, and that a reset signal must be applied before use (p9). Contacts can also weld together when they switch more current than their rating.
- **The coil opens.** The coil is broken, so the armature does not move and there is no click.

{% if board.inside is defined %}
We heard relays click while the instrument's modes changed, and when it switched on and off. We heard this once, on one ZT-706S, with a continuity tester on it, on 2026-12-08, and we did not record which changes clicked. We do not know which relay on the board clicks.
{% endif %}

### Where it sits in the instrument

{% if board.inside is defined %}
On the battery side of the board, between the VΩHz jack and the cell holder. We have not established what it switches. We searched the firmware we read for it and found no statement of its function, so {{ ref("inside/parts", "What is on the board") }} gives its marking and its place and nothing more.
{% else %}
We have not examined the board of the ZT-703S, so we cannot say where its relay sits.
{% endif %}

### Measure it

The kit has no relay, so the reader cannot measure one with the parts of this course.

{% if board.inside is defined %}
A relay can be checked with the instrument alone, by listening.

1. Switch the instrument on and press {{ key("MODE") }} for the meter, if the oscilloscope is showing.
2. Change the function with {{ key("F1") }}, from DC volts to AC volts, and listen at each change.
3. Hold {{ key("POWER") }} to switch the instrument off, as in {{ ref("tour/power", "Switching off") }}, and listen for the click.

Listen for the click. A change with no click shows nothing by itself; we have not established which changes click. A reader with a second instrument can measure more than listening allows, and the part on finding a fault in the instrument says how.
{% endif %}

**Read more.** {{ book() }}.
