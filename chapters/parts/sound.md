{#! sources: board:inside.parts (the buzzer: round and black, a plus printed on the board beside it, letters round its rim not read whole; photograph 4044; identified by its shape only; one ZT-706S, board V2.7); dmm-first/continuity (the continuity beep); dmm-functions/continuity-diode (the beeper of the meter); physics: a coil in a magnet's field moves a cone; a piezoelectric element bends when a voltage is applied; an electret microphone needs a supply !#}
### What it does

A buzzer makes a tone from an electrical signal. A speaker turns a signal into sound by moving a cone. A microphone does the reverse: it turns sound into a small voltage.

A buzzer makes its tone in one of two ways. An active buzzer has its own oscillator, so a steady voltage is enough. A passive buzzer makes no tone by itself: it needs a signal that pulses or oscillates. Buzzers are of the piezo kind, which bends a slice of ceramic, or the magnetic kind, which moves a metal armature with a coil.

### What it looks like

A piezo buzzer is usually a flat disc with two leads. A magnetic buzzer is a round can with leads, and its coil is inside. A speaker is a paper or plastic cone on a coil, in the field of a magnet. A microphone is a small capsule with two leads.

{% if board.inside is defined %}
On our instrument the buzzer is {{ onboard("buzzer").where }}. It carries {{ onboard("buzzer").also }}, so we do not know its kind. We identify it as {{ onboard("buzzer").what }}, from {{ onboard("buzzer").known_from }}. {{ photo("part-buzzer", "The buzzer of one ZT-706S, board " ~ board.inside.board.revision ~ ": " ~ onboard("buzzer").where ~ ".") }}
{% else %}
We have not examined the sound parts of the ZT-703S.
{% endif %}

### Its symbol

{{ figure("sound-pair", "A buzzer, a speaker and a microphone, beside their symbols.") }}

The meter's continuity function shows a speaker symbol at the top left, as {{ ref("dmm-first/continuity", "Find a broken wire") }} says. That symbol is the meter's own beeper, not a part of this section.

### How it is specified, and what may replace it

- **Kind.** A buzzer replacement is of the same kind: active or passive, piezo or magnetic. A passive buzzer on a steady voltage stays silent.
- **Voltage or signal.** An active buzzer is rated for a supply voltage; the replacement must be rated for the same voltage.
- **Impedance of a speaker.** A speaker's impedance, in ohms, is the opposition it gives to a signal. A replacement has the same impedance, or the amplifier that drives it may be overloaded.
- **Electret microphone.** The electret kind needs a small supply through its own resistor. A replacement of that kind needs the same supply.
- **Polarity.** Where the part is marked with a plus sign, the replacement is fitted the same way round.

### How it fails, and how the instrument shows it

- **A buzzer that is silent** has a broken coil or a broken piezo element, or it is driven by a signal it does not take.
- **A speaker with an open coil** gives no sound, and its resistance reads very high or open on the meter.
- **A microphone without its supply** gives no voltage.

We have not tried a failed part of any of these kinds on our instrument.

### Where it sits in the instrument

{% if board.inside is defined %}
The buzzer is {{ onboard("buzzer").where }}. We have not traced what drives it, and we have not tied the continuity beep to this part.
{% else %}
We have not examined the ZT-703S, so we cannot say where its buzzer sits.
{% endif %}

### Measure it

The kit has no buzzer, speaker or microphone. The one sound a reader can check with the kit is the continuity beep of the meter.

1. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, then select continuity, and check the three things: the speaker symbol, the unit {{ says("Ω") }}, and the hint {{ says("COM+V") }}.
2. Touch the two tips together. A beep sounds. If none sounds, a lead is not fully in its jack: push it in and test again, as {{ ref("dmm-first/continuity-tests#testing-the-leads-themselves", "Testing the leads themselves") }} says.
3. Lift the tips. The beep stops.

The check: the tips together give the beep, so the meter's beeper works. A speaker or a microphone is not in the kit. If you have a speaker, its coil reads a small resistance on ohms; the value is not given here, because we have not measured one.

**Read more.** {{ book() }}.
