{#! sources: course/examples.yml (q-*), worked by tools/course.py; circuits/circuits.yml (tank); this manual: the sections of the chapter Parts one kind at a time !#}
{% set q1 = ex("q-bands-47k") %}{% set q2 = ex("q-code-103") %}{% set q3 = ex("q-code-472") %}{% set q4 = ex("q-pot") %}
{% set q5 = ex("q-power-1k") %}{% set q6 = ex("q-tau") %}{% set q7 = ex("q-cells") %}{% set q8 = ex("q-ppm") %}
{% set tank = circuits["tank"].facts %}
The questions are in {{ ref("parts/try", "Things to try and to work out") }}.

### Work it out

1. **{{ q1.ohms }}.** The first three bands are the digits: {{ q1.first }}, {{ q1.second }} and {{ q1.third }}. The
   fourth, {{ q1.multiplier }}, says how many zeros follow. The fifth, {{ q1.tolerance_band }}, is a tolerance of 1 %.
   So it is within its tolerance anywhere from {{ q1.low }} to {{ q1.high }}. The meter's own accuracy widens the
   band of readings a little more.
2. **{{ q2.raw }}, which is {{ q2.value }}.** The first two digits are {{ q2.digits }}, and the third says how many
   zeros follow: {{ q2.zeros }}. A ceramic capacitor's code counts in picofarads.
3. **{{ q3.value }}.** The digits {{ q3.digits }}, then {{ q3.zeros }} zeros: {{ q3.raw }}. A printed code on a
   resistor counts in ohms.
4. **{{ q4.other }}.** The two parts of the track, from the wiper to each end, add up to the whole track:
   {{ q4.one }} and {{ q4.other }} make {{ q4.ohms }}.
5. **{{ q5.current }}, {{ q5.power }}, {{ q5.share }} of its rating.** The current is the voltage divided by the
   resistance. The power is the voltage times the current. A resistor kept well inside its rating stays only warm.
6. **{{ q6.tau }}, and {{ q6.five_tau }}.** The time constant is the resistance times the capacitance. After five time
   constants {{ q6.left_five }} of the voltage is left, which is less than one hundredth.
7. **{{ q7.total }}.** Cells in series add their voltages: {{ q7.count }} times {{ q7.each }}.
8. **{{ q8.off }}, either way.** A ppm is one millionth: {{ q8.ppm }} millionths of {{ q8.frequency }}.
9. **Its speed and its breaking capacity.** For the instrument's own fuses,
   {% if board.inside is defined %}{{ ref("opening/fuse-choice", "Choose a fuse") }}{% else %}{{ ref("safety/current-jacks", "If a fuse has blown") }}{% endif %}
   says what to choose and why.
10. **The coil and the contacts.** The coil works the contacts by its magnet. Nothing joins the two electrically, so a
    small current in the coil can switch a separate circuit.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

11. Each resistor should read inside the band of its tolerance, a hundredth either side of its marking, widened by the
    meter's own accuracy for its range ({{ ref("reference/specifications", "Reading an accuracy figure") }}). If one does
    not, read its bands again from the other end: the tolerance band is the one set a little apart from the others.
12. One pair of pins should beep whether the button is pressed or not: they are joined inside. Across the diagonal,
    there should be a beep only while the button is pressed.
13. Close to zero: a coil is a length of wire, and its resistance is only that of the wire. Coils like the kit's have a
    wire resistance of a few tens of ohms at most (the practice data takes {{ tank.coil_resistance }}). {{ says("OL") }}
    would mean the wire inside is broken.
14. On capacitance, about its marked value, within its tolerance. On resistance, a reading that should climb towards
    {{ says("OL") }}, because the meter's own current charges it. On DC volts afterwards, a small voltage should remain:
    the charge the resistance function left in it. Through a resistor, that voltage should fall to close to 0 V.
