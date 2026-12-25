{#! sources: wiki:Multimeter; src:src/measurement/dmm/function.cpp; src:src/ui/components/function_symbols.cpp; src:include/openosc/ui/format/meter.hpp; zoyi:continuity; zoyi:diode; screenshots dmm-continuity, dmm-continuity-open, dmm-diode; src:include/openosc/measurement/dmm/diode_tones.hpp; src:include/openosc/board/capabilities.hpp; src:src/application/instruments/meter_diode_tones.cpp; release:v0.23.19 !#}
**Continuity** and the **diode test** share one key, {{ key("F2") }}, and both are for small, low-voltage checks of
parts. Continuity is the quick test of a connection, with a beeper. The diode test tells you which way a diode
conducts and how much voltage it needs to do so. Both are used with the power off.

**You need:** the {{ board.label }}, the red and the black test lead, and the part to test: a cable, a fuse, a
diode or an LED.

::: {.callout .safety}
Before you use continuity or the diode test, do the steps in {{ ref("bench/safe", "Stay safe while you build") }}: unclip the
generator's signal lead first, because switching its output off is not enough, and disconnect the power source of the
circuit, the generator included. Then discharge any capacitor, and last check with DC volts that the points you will touch
read close to 0 V. It is strictly prohibited to apply voltage in the continuity and diode modes.
:::

### Continuity

Continuity answers one question: is the resistance between the two probes below the meter's threshold? When it is, the buzzer
sounds. A beep means exactly that: a resistance below the threshold. It is not proof of a short, and it is not proof that a
cable is good. The
section {{ ref("dmm-first/continuity", "Find a broken wire") }} walks through it step by step, and the picture below
shows the screen with the continuity symbol.

{{ shot("dmm-continuity", "Continuity: the speaker symbol at the top left, and a reading in ohms.") }}

The buzzer is a yes or no. The manufacturer does not give the resistance at which it sounds, so do not use
the number to judge a cable more finely than the beep does. Above the beeper's threshold the meter stays silent. Use the
resistance function if you need the value. An open path shows {{ says("OL") }}: with the probes touching nothing, the display
shows OL, as in the next picture. That has not been checked on an instrument yet.

{{ shot("dmm-continuity-open", "Continuity with OL and the OVERLOAD badge: there is no path between the probes.") }}

### The diode test

A diode is a part that lets current pass in one direction only. An LED is a diode that also gives light. The diode test
measures the voltage across the diode when it lets current through. That voltage is called the **forward voltage**.

1. Switch on, and make sure the leads are in COM and the voltage and resistance jack, as in
   {{ ref("dmm-first/which-jack", "Which jack, which function") }}.
2. Press {{ key("F2") }} until the top left shows the diode symbol, a triangle with a bar, the bar at the bottom of the screen
   reads 0 V to 3.3 V, and the hint at the top reads {{ says("COM+V") }}. From continuity, one more press of {{ key("F2") }} goes to diode.
3. Connect the **black** probe to the diode's negative lead (the cathode) first, then touch the **red** probe to its positive lead
   (the anode).
4. Read the number. It is the forward voltage, in volts, at the small test current the meter uses. The forward voltage depends
   on the diode and on that current, so do not treat one reading as the value of the diode: compare it with a known part of the
   same kind. Then lift both probes off the diode.

{{ shot("dmm-diode", "Diode test: a reading of 0.6121 V, with the bar scaled from 0 to 3.3 V. The diode symbol is at the top left.") }}

Then lift both probes, turn the diode around, so the red probe goes on the negative lead and the black probe on the positive lead, and
connect the black probe first.

The screen should show a number with the red probe on the positive lead. With the probes reversed, the manufacturer's
manual says the display shows {{ says("OL") }}, and the same happens when the diode is faulty. A number both ways round is
not the pattern of a working diode. Write down what you see both ways for each part. An OL both ways round does not prove the LED is bad: the meter's test voltage
may be too low to light it, or a contact may be poor. Check the contacts first: the probe tips, the jacks and the LED's leads.
Only then treat the part with suspicion.

::: {.callout .jargon}
**Anode** and **cathode** are the two leads of a diode. The anode is the positive one; the diode lets current flow from
the anode to the cathode. On an LED, the longer lead is usually the anode, but check the part, as it varies.
:::

### Diode with a beeper

Some diode readings carry a beeper mark. The screen then shows the diode symbol with a small speaker, and the function
name reads **Diode + Beep**. The beeper is controlled by the meter's own chip, and the manufacturer does not say when it sounds.
Do not rely on the beep alone for a diode: read the number too.

{% if board.id == "zt703s" %}
### Diode tones

The Measurement list has one more diode option on this model: {{ menu("Measurement", "Alerts", "Diode tones") }}. Press {{ key("MENU") }} briefly
to open the Alerts page, and go to the {{ row_number("panel/meter/measurement/meter-diode-tones") }} row of that page. If you turn the row on without the Wireless Module on, the screen says {{ says("Diode tones need the Wireless Module on") }}, the row reads {{ says("No module") }}, and no tone sounds. When it is on, a connected Wireless Module plays a sound for each diode reading through its buzzer. The module has to be wired to the buzzer first, by a fifth wire through a small circuit that the project describes: a change to the instrument's own circuit. {{ ref("mods/wireless-wires", "The four connections, and what you need") }} says what the project says of it. We have not opened a ZT-703S, and we give no step for it.

With a diode reading, the sounds are these. The bands are approximate.

- A continuous tone while the probes are shorted, for a reading up to 100 mV.
- Two beeps for a reading above 100 mV and below 450 mV, which suggests a Schottky diode.
- One beep for a reading from 450 mV to 900 mV, which suggests a silicon junction.
- An overload (OL) gets the next sound ready. A reading above 900 mV plays nothing.
{% endif %}

**Wake on measurement.** When the display has dimmed or switched off, the Wake on measurement setting wakes it as soon as the probes make contact in this function, if that setting is on. A brief overload flicker in the same range does not wake it. The setting is {{ menu("Settings", "Device", "Power", "Wake on measurement") }}.

### What can go wrong

- **{{ says("OL") }} with the probes the right way round.** The diode may be faulty, or open. A poor contact also gives OL, and the
  meter's test voltage may be too low to light an LED. Check the probe tips, the jacks and the leads before you call the part broken.
- **A number both ways round.** The pattern does not match a working diode. A good diode gives a number one way only.
- **A reading that jumps.** The probes are on a poor contact, or the part is still connected to a circuit. Switch off or
  disconnect the circuit's supply first, then take the part out.
- **OL on continuity.** An open path shows {{ says("OL") }}, and no beep sounds. A resistance above the threshold stays silent: use the
  resistance function for its value. Check that both probes touch the part.

::: {.callout .try}
Test an LED both ways round. Note which way gives a forward voltage, and which way gives {{ says("OL") }}. That tells you
which lead is the anode, even when the LED has no visible marking. If it shows OL both ways, check the contacts before you
call it broken.
:::

For the other functions, including capacitance, which is the next press of {{ key("F2") }} after diode, see
{{ ref("dmm-functions/capacitance", "Capacitance") }}.
