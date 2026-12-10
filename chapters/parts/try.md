{#! sources: course/examples.yml (q-*), worked by tools/course.py; circuits/parts.yml; circuits/circuits.yml (tank: the coil's wire resistance); this manual: the sections of this chapter !#}
{% set q1 = ex("q-bands-47k") %}{% set q2 = ex("q-code-103") %}{% set q3 = ex("q-code-472") %}{% set q4 = ex("q-pot") %}
{% set q5 = ex("q-power-1k") %}{% set q6 = ex("q-tau") %}{% set q7 = ex("q-cells") %}{% set q8 = ex("q-ppm") %}
Work these out on paper first, then try the ones that need the instrument. Write down your answer and how you got it
before you look at {{ ref("answers/parts", "Answers: Parts one kind at a time") }}. Every question uses only what this
chapter has explained, and the section to read again is named beside it.

### Work it out

1. A resistor's five bands read, from the end away from the gap: {{ q1.bands }}. What is its value, and between which
   two readings is it within its tolerance? ({{ ref("parts/resistor-codes", "Reading a resistor's value") }})
2. A ceramic capacitor is printed {{ q2.code }}. What is its value, in picofarads and in nanofarads?
   ({{ ref("parts/capacitor-codes", "Reading a capacitor's value") }})
3. A chip resistor is printed {{ q3.code }}. What is its value?
   ({{ ref("parts/resistor-codes", "Reading a resistor's value") }})
4. A potentiometer of {{ q4.ohms }} has its wiper part of the way along. From the wiper to one end the meter reads
   {{ q4.one }}. What does it read from the wiper to the other end? ({{ ref("parts/potentiometer", "The potentiometer") }})
5. A resistor of {{ q5.ohms }} is joined straight across the {{ q5.volts }} battery. What current flows, how much power
   does the resistor turn into heat, and what share of its rating of {{ q5.rating }} is that?
   ({{ ref("electricity/resistance", "Resistance and Ohm's law") }}, {{ ref("parts/resistor", "The resistor") }})
6. A capacitor of {{ q6.farads }} is emptied through a resistor of {{ q6.ohms }}. What is the time constant, and after how
   long is less than one hundredth of its voltage left? ({{ ref("parts/capacitor-time", "A capacitor and time") }})
7. Suppose a battery is made of {{ q7.count }} cells in series, each of a nominal {{ q7.each }}. What is its nominal
   voltage? ({{ ref("parts/cell", "Cells and batteries") }})
8. Suppose a crystal of {{ q8.frequency }} is specified to within {{ q8.ppm }} ppm. By how many hertz may its frequency
   be off? ({{ ref("parts/crystal", "The crystal") }})
9. A fuse is printed with its current and its voltage, and nothing else. Which two of its five ratings can you not read
   from it, and where does this manual say what to choose for the instrument? ({{ ref("parts/fuse", "The fuse") }})
10. A relay has two circuits inside its case that are not joined to each other. What are they?
    ({{ ref("parts/relay", "The relay") }})

### Try it

11. Take three resistors from the pack. For each, read the bands and write down the value, then measure it on
    resistance. Is each inside its tolerance band? ({{ ref("parts/resistor-codes", "Reading a resistor's value") }})
12. Find out which pins of a push button from the kit are joined, with the continuity test, first released and then
    pressed. ({{ ref("parts/switch", "Switches and push buttons") }})
13. Measure the kit's coil on resistance, after taking the leads' own resistance away with {{ key("REL") }}. Is the
    reading closer to zero or to {{ says("OL") }}, and why? ({{ ref("parts/coil", "The coil") }})
14. Take a capacitor of the kit and check that it is empty, as {{ ref("parts/capacitor", "The capacitor") }} says before its
    first reading. Then measure it on capacitance, on resistance and on DC volts, the black lead on an electrolytic's
    minus leg, and empty it through a resistor.
    What does each function show, and why? ({{ ref("parts/capacitor", "The capacitor") }})

Before you change a part on a circuit that has been powered, follow
{{ ref("bench/safe", "Stay safe while you build") }}. Every question here uses loose parts and no supply.
