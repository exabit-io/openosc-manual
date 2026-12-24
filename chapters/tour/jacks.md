{#! sources: zoyi:Main Interface (ZT-706S manual, PDF p. 7); zoyi:Main Interface (ZT-703S manual, PDF p. 7); zoyi:Safety Instructions (ZT-706S manual, PDF pp. 5-6); zoyi:Safety Instructions (ZT-703S manual, PDF pp. 5-6); zoyi:Oscilloscope Mode Main Interface (ZT-706S manual, PDF pp. 8-10); zoyi:Signal Generator Operation Guide (ZT-706S manual, PDF pp. 24-25); zoyi:Multimeter Input Terminal (ZT-706S manual, PDF p. 28); zoyi:Multimeter Input Terminal (ZT-703S manual, PDF p. 28); zoyi:Measuring AC and DC Current (ZT-706S manual, PDF p. 29); zoyi:battery charging, storage and replacement (PDF pp. 33-34); src:include/openosc/measurement/dmm/terminals.hpp; wiki:Multimeter; wiki:USB-and-Remote-Mode; wiki:Home (caution); board:markings, board:generator_terminals (the cover and the two terminals of the generator output) !#}
A **jack** is a socket in the case. A lead or a probe plugs into it. Which jack you use depends on what
you are measuring. A lead in the wrong jack gives a wrong reading. With the current jacks it can also
damage the instrument and endanger you. Read {{ ref("safety/current-jacks", "The current jacks") }}
before you put a lead in one. Read {{ ref("safety", "Stay safe") }} before you connect anything to a
circuit.

The manufacturer's drawing of the {{ board.label }} puts the two oscilloscope jacks at the top of the case:
CH2 at the top left and CH1 at the top right. The USB port and the signal generator output port are on the right
side, and the multimeter jacks are along the bottom, from left to right: 10A, mA, COM and VΩHz. The drawing may
not match the case of your instrument, so check the labels on yours.

### The oscilloscope inputs: CH1 and CH2

**CH1** and **CH2** are the two oscilloscope inputs. Each one takes a probe. Each shows its signal as a
trace on the screen: CH1 in yellow, CH2 in blue.

The two channels share one ground line, so the ground clips of both probes must go to the same point of
the circuit.

::: {.callout .safety}
When connecting the USB cable for charging, it is prohibited for the ground wire of the probe to touch
high voltage, as this may result in damage to the product or pose a risk of injury.
:::

### The multimeter jacks

The multimeter has its own jacks. The black lead always goes in **COM**. The red lead goes in one of
the others, depending on what you measure.

| Jack | Lead | Used for |
| --- | --- | --- |
| **COM** | Black | Every measurement. It is the return path for the current. |
| **VΩHz** | Red | Voltage, resistance, capacitance, frequency, continuity and diode. A thermocouple also goes here, with COM. |
| **mA** | Red | Small currents, and the 4-20 mA current loop. |
| **10A** | Red | Large currents. |

::: {.callout .safety}
Never apply a voltage while a lead is in a current jack. The manufacturer strictly prohibits it. Use the
current jacks only for current, and only within the ratings in
{{ ref("safety/limits", "What the inputs can take") }}.
:::

The rule for moving the red lead back to V is in {{ ref("safety/current-jacks", "The current jacks") }}.

The manufacturer's manual says: "Do not touch unused input ports when the product is connected to the
circuit under test. Disconnect the test probes and the circuit before changing the test range."

### The signal generator output

The generator sends its signal out of the **Signal Generator Output Port**. It is not a socket, and
nothing plugs into it. It is two bare metal terminals under the rubber cover on the right side, beside
the USB port: the signal is on {{ board.generator_terminals.signal }}, and the ground is
{{ board.generator_terminals.ground }}.
{% if board.markings.generator is defined %}
The cover is marked **{{ board.markings.generator }}** and **USB**.
{% endif %}
{% if not board.generator_terminals_checked %}

This is how the terminals are on the ZT-706S. By all appearances the {{ board.label }} has the same
ones, but nobody on this project has checked that on a {{ board.label }}. Compare the drawing with your
instrument before you rely on it.
{% endif +%}

![The signal generator's two terminals{% if board.generator_terminals_checked %} on the {{ board.label }}{% else %}, as they are on the ZT-706S{% endif %}, with the cover open.](assets/generator-terminals-zt706s.svg){alt="A long opening in the side of the case with three things in a row. A round terminal with a hole, named Ground. A flat terminal with an opening, named Signal. The USB socket."}

To look at the signal, hook the oscilloscope probe onto the signal terminal. The same terminal gives the
1 kHz square wave for checking a probe, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off: see
{{ ref("scope-first/first-signal", "Put a signal on the screen") }}.
To feed the signal into a circuit, put a lead with a small hook clip on each terminal, one for the signal
and one for the ground. Put the ground clip on the circuit's one identified common point. If you do not know which point that
is, or do not know that the circuit is separated from mains, do not connect; see
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. With the output OFF, the 1 kHz reference can still be on the signal terminal. Connect the signal lead last, after the wiring is checked against the drawing. Disconnect the
signal lead before you change the wiring or connect another circuit: switching the output off is not enough.

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port.
:::

{% if board.manual.generator_caution %}
The manufacturer's manual for the ZT-706S gives this caution. It also says that the oscilloscope inputs and the
signal generator output port share a common ground, so pay attention to polarity when you use both at once. The
caution is in {{ ref("safety/limits", "What the inputs can take") }}.
{% else %}
The ZT-703S manual does not give this caution for the generator output. Its note on the serial output (manufacturer's manual, page 28), which is the signal generator
output port, says that the ground of that port is the same as the ground of the oscilloscope probe, and that
the probe must not be used to measure circuit waveforms while a computer is connected. Readings sent to a computer
are covered in {{ ref("dmm-tools/logging", "Logging to a file") }}.
{% endif %}

### The USB port

The **USB port** takes a TYPE-C data cable. It charges the battery from a 5 V USB adapter or from a computer's USB
port, and it connects the instrument to a computer.

::: {.callout .safety}
The USB port is {{ ref("safety/usb-not-isolated", "not isolated") }} from the measurement inputs. While the instrument is connected to a computer,
the ground clips of both probes are joined to the computer's USB ground. Measuring a circuit with another
ground potential, such as mains-powered equipment, a car or anything not floating, can short that
potential through the instrument and the computer: it can damage both and is dangerous. Unplugging the USB cable, running on battery or using a USB isolator only takes the computer out of that path:
the ground clips of both probes and the generator's ground stay joined to each other. None of them shows that a
circuit is separated from mains. If you do not know which point is the circuit's common, or do not know that it is
separated from mains, do not connect. See {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Never
measure mains voltages with the USB cable connected.
:::
